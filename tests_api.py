"""Tests de l'API web. Lancement : python tests_api.py   (nécessite Flask)

Les scénarios reprennent ceux de tests.py (T5, T6, T7) mais passent par l'API,
comme le fera le frontend.
"""

import unittest

from api import app
from base_connaissances import QUESTIONS, REGLES
from module_explication import chaine_raisonnement
from moteur_inference import chainage_avant

ORDRE = [question["fait"] for question in QUESTIONS]


def reponses_oui(*faits):
    """Réponses « oui » dans l'ordre du questionnaire (les détails après leur question parente)."""

    return [{"fait": fait, "reponse": "oui"} for fait in sorted(faits, key=ORDRE.index)]


class TestApi(unittest.TestCase):

    def setUp(self):
        self.client = app.test_client()

    def post(self, adresse, **donnees):
        return self.client.post(adresse, json=donnees)

    # ---------------------------------------------- lecture
    def test_sante_et_config(self):
        self.assertEqual(self.client.get("/api/sante").get_json()["statut"], "ok")
        config = self.client.get("/api/config").get_json()
        self.assertEqual(len(config["cultures"]), 3)
        self.assertEqual(len(config["zones"]), 5)
        self.assertEqual(len(config["categories"]), 5)

    def test_cors(self):
        reponse = self.client.get("/api/config")
        self.assertEqual(reponse.headers["Access-Control-Allow-Origin"], "*")

    # ---------------------------------------------- questionnaire
    def test_premiere_question(self):
        donnees = self.post("/api/questionnaire", culture="culture_tomate", zone=None, reponses=[]).get_json()
        self.assertFalse(donnees["termine"])
        self.assertEqual(donnees["question"]["fait"], QUESTIONS[0]["fait"])
        self.assertEqual(donnees["numero"], 1)

    def test_question_de_detail_apres_oui(self):
        detail = next(q for q in QUESTIONS if q["depend_de"] and "culture_mais" in q["cultures"])
        parent = detail["depend_de"]

        sans = self.post("/api/questionnaire", culture="culture_mais",
                         reponses=[{"fait": parent, "reponse": "non"}]).get_json()
        avec = self.post("/api/questionnaire", culture="culture_mais",
                         reponses=[{"fait": parent, "reponse": "oui"}]).get_json()
        self.assertLess(sans["total_estime"], avec["total_estime"])

    def test_questionnaire_jusqu_au_bout(self):
        """Répondre « inconnu » à tout termine le questionnaire sans boucle."""

        reponses = []
        for _ in range(200):
            donnees = self.post("/api/questionnaire", culture="culture_mais", reponses=reponses).get_json()
            if donnees["termine"]:
                break
            reponses.append({"fait": donnees["question"]["fait"], "reponse": "inconnu"})
        self.assertTrue(donnees["termine"])
        self.assertEqual(len(reponses), len({r["fait"] for r in reponses}))

    # ---------------------------------------------- cohérence (T6 et alertes)
    def test_t6_contradiction(self):
        reponses = reponses_oui("sol_sec", "sol_engorge")
        reponse = self.post("/api/questionnaire", culture="culture_mais", reponses=reponses)
        self.assertEqual(reponse.status_code, 409)
        donnees = reponse.get_json()
        self.assertEqual(donnees["type"], "contradiction")
        self.assertEqual([c["fait"] for c in donnees["conflits"]], ["sol_sec"])

        reponses[-1]["remplacer"] = True
        self.assertEqual(self.post("/api/questionnaire", culture="culture_mais", reponses=reponses).status_code, 200)

    def test_alerte_combinaison_inhabituelle(self):
        reponses = reponses_oui("pluies_frequentes", "saison_seche")
        reponse = self.post("/api/questionnaire", culture="culture_mais", reponses=reponses)
        self.assertEqual(reponse.status_code, 409)
        self.assertEqual(reponse.get_json()["type"], "alerte")

        reponses[-1]["confirme"] = True
        self.assertEqual(self.post("/api/questionnaire", culture="culture_mais", reponses=reponses).status_code, 200)

    # ---------------------------------------------- diagnostic
    def test_t5_plusieurs_problemes(self):
        observes = {"mosaique_jaune_vert", "feuilles_deformees", "aleurodes_presents",
                    "amas_blancs_cotonneux", "apex_touffu", "boutures_origine_inconnue"}
        donnees = self.post("/api/diagnostic", culture="culture_manioc", zone="zone_foret_bimodale",
                            reponses=reponses_oui(*observes)).get_json()

        ids = {d["id"] for d in donnees["diagnostics"]}
        self.assertEqual(ids, {"diag_manioc_cochenille", "diag_manioc_mosaique"})
        self.assertTrue(donnees["informations_suffisantes"])
        self.assertTrue(donnees["recommandations"])

        # Même résultat que le moteur appelé directement
        faits = {"culture_manioc", "zone_foret_bimodale"} | observes
        _, historique = chainage_avant(REGLES, faits)
        self.assertEqual([r["id"] for r in donnees["regles_activees"]], [r["id"] for r in historique])

    def test_t7_hypothese_et_pistes(self):
        donnees = self.post("/api/diagnostic", culture="culture_mais",
                            reponses=reponses_oui("taches_feuilles", "lesions_allongees_cigare")).get_json()
        self.assertEqual(donnees["diagnostics"], [])
        self.assertFalse(donnees["informations_suffisantes"])
        self.assertEqual([h["id"] for h in donnees["hypotheses"]], ["hyp_mais_helminthosporiose"])
        self.assertTrue(donnees["hypotheses"][0]["pistes"])

        # Un fait déduit (contexte humide) est accompagné des questions qui l'établissent
        faits = {f["fait"]: f for piste in donnees["hypotheses"][0]["pistes"] for f in piste}
        questions = [q["fait"] for q in faits["contexte_humide"]["questions"]]
        self.assertIn("pluies_frequentes", questions)

    # ---------------------------------------------- explication
    def test_explication_d_un_diagnostic(self):
        corps = dict(culture="culture_mais", reponses=reponses_oui("coeur_mort", "trous_tiges_galeries"))
        diag = self.post("/api/diagnostic", **corps).get_json()["diagnostics"][0]["id"]
        donnees = self.post("/api/explication", cible=diag, **corps).get_json()

        _, historique = chainage_avant(REGLES, {"culture_mais", "coeur_mort", "trous_tiges_galeries"})
        attendu = [r["id"] for r in chaine_raisonnement(diag, historique)]
        self.assertEqual([r["id"] for r in donnees["regles"]], attendu)
        self.assertTrue(donnees["observations"])
        self.assertTrue(donnees["conclusion"])
        self.assertTrue(donnees["references"])

    def test_explication_cible_absente(self):
        reponse = self.post("/api/explication", culture="culture_mais", reponses=[], cible="diag_mais_rouille")
        self.assertEqual(reponse.status_code, 404)

    # ---------------------------------------------- entrées invalides
    def test_entrees_invalides(self):
        self.assertEqual(self.post("/api/diagnostic", culture="culture_riz").status_code, 400)
        self.assertEqual(self.post("/api/diagnostic", culture="culture_mais", zone="zone_x").status_code, 400)
        self.assertEqual(self.post("/api/diagnostic", culture="culture_mais",
                                   reponses=[{"fait": "inexistant", "reponse": "oui"}]).status_code, 400)
        self.assertEqual(self.post("/api/diagnostic", culture="culture_mais",
                                   reponses=[{"fait": QUESTIONS[0]["fait"], "reponse": "peut-etre"}]).status_code, 400)
        self.assertEqual(self.client.post("/api/diagnostic", data="pas du json").status_code, 400)


if __name__ == "__main__":
    unittest.main(verbosity=2)
