"""Scénarios de test du système expert. Lancement : python tests.py

T1 à T8 suivent la section 10 du sujet. Les autres tests contrôlent la base de
connaissances et le programme complet.
"""

import contextlib
import io
import unittest
from unittest.mock import patch

import main
from base_connaissances import CULTURES, DIAGNOSTICS, QUESTIONS, RECOMMANDATIONS, REGLES, SOURCES, ZONES
from base_faits import ajouter_fait, contraire, convertir_reponse, questions_a_poser, trouver_alerte
from module_explication import chaine_raisonnement, libelle, pistes_confirmation
from moteur_inference import chainage_avant, choisir_regle, regles_applicables


def identifiants(regles):
    return [regle["id"] for regle in regles]


def executer_programme(reponses):
    """Lance le programme avec des réponses {texte de question: réponse} et renvoie l'affichage."""

    messages = []

    def repondre(message):
        messages.append(message)

        # Une réponse invalide serait redemandée sans fin
        if messages.count(message) > 3:
            raise AssertionError("Question répétée : " + message)

        return next((rep for texte, rep in reponses.items() if texte in message), "i")

    affichage = io.StringIO()

    with patch("builtins.input", repondre), contextlib.redirect_stdout(affichage):
        main.main()

    return affichage.getvalue()


# ==================================================
# 1. SCENARIOS DU SUJET
# ==================================================

class TestScenarios(unittest.TestCase):

    def verifier(self, titre, faits, attendues, regles_attendues, regles=REGLES):
        """Exécute un scénario, affiche son compte rendu et contrôle les résultats.

        attendues : conclusions à obtenir. Tout diagnostic absent de cette liste est un écart.
        """

        faits_finaux, historique = chainage_avant(regles, faits)

        obtenues = faits_finaux - faits
        diagnostics = {fait for fait in obtenues if fait in DIAGNOSTICS}
        ecarts = (attendues - obtenues) | (diagnostics - attendues)

        print(f"\n\n{titre}")
        print("  Faits initiaux         :", ", ".join(sorted(faits)))
        print("  Conclusions attendues  :", ", ".join(sorted(attendues)) or "aucune")
        print("  Règles activées        :", ", ".join(identifiants(historique)) or "aucune")
        print("  Conclusions obtenues   :", ", ".join(sorted(obtenues)) or "aucune")
        print("  Analyse des écarts     :", ", ".join(sorted(ecarts)) or "aucun écart")

        self.assertEqual(ecarts, set())
        self.assertEqual(identifiants(historique), regles_attendues)

    def test_t1_diagnostic_simple(self):
        self.verifier(
            "T1 - Application d'une règle simple",
            {"culture_mais", "sol_sec", "fletrissement_plante"},
            {"stress_hydrique_possible"},
            ["RI32"]
        )

    def test_t2_chainage_avant(self):
        self.verifier(
            "T2 - Plusieurs déductions successives",
            {"culture_mais", "absence_fertilisation", "jaunissement_feuilles_anciennes",
             "jaunissement_en_v_pointe"},
            {"risque_carence_nutritive", "hyp_mais_carence_azote", "diag_mais_carence_azote",
             "reco_mais_carence_azote"},
            ["RI25", "RI10", "RI12", "RH09", "RD13", "RC07", "RZ18", "RR07", "RG07", "RG06", "RZ20"]
        )

    def test_t3_resolution_des_conflits(self):
        faits = {"culture_tomate", "pourriture_apicale_fruit", "arrosage_irregulier", "saison_seche",
                 "sol_sec", "fletrissement_plante", "non_fletrissement_reprise_soir"}

        applicables = regles_applicables(REGLES, faits)
        self.assertTrue({"RI06", "RI20", "RH29"} <= set(identifiants(applicables)))
        self.assertEqual(choisir_regle(applicables)["id"], "RI06")

        self.verifier(
            "T3 - Conflit : RI06 (priorité 95) passe avant RI20 (90) et RH29 (85)",
            faits,
            {"diag_tomate_pourriture_apicale", "diag_tomate_stress_hydrique"},
            ["RI06", "RI09", "RI20", "RI22", "RH29", "RI32", "RD55", "RD60", "RC28", "RC30",
             "RZ18", "RR28", "RR30", "RG20", "RG08", "RG06", "RZ20"]
        )

    def test_t4_specificite(self):
        self.verifier(
            "T4 - Même priorité (75) : RD28 (3 conditions) passe avant RD22 (2 conditions)",
            {"culture_manioc", "mosaique_jaune_vert", "feuilles_deformees", "aleurodes_presents",
             "amas_blancs_cotonneux", "saison_seche"},
            {"diag_manioc_cochenille", "diag_manioc_mosaique"},
            ["RI30", "RI14", "RH13", "RH16", "RD28", "RD22", "RC12", "RC14", "RZ16", "RP04",
             "RR12", "RR14", "RG16", "RG02", "RG01", "RG10", "RZ20"]
        )

    def test_t5_plusieurs_problemes(self):
        self.verifier(
            "T5 - Plusieurs problèmes sur une même culture",
            {"culture_manioc", "zone_foret_bimodale", "mosaique_jaune_vert", "feuilles_deformees",
             "aleurodes_presents", "amas_blancs_cotonneux", "apex_touffu", "boutures_origine_inconnue"},
            {"diag_manioc_cochenille", "diag_manioc_mosaique"},
            ["RI30", "RI14", "RZ09", "RH13", "RH15", "RD27", "RD22", "RC12", "RC14", "RZ16",
             "RR12", "RR14", "RG02", "RG03", "RG01", "RG10", "RZ20"]
        )

    def test_t6_informations_contradictoires(self):
        faits = {"culture_mais", "sol_sec"}

        conflits = ajouter_fait(faits, "sol_engorge")
        self.assertEqual(conflits, {"sol_sec"})

        self.verifier(
            "T6 - Sol sec puis gorgé d'eau : le second fait est refusé", faits, set(), []
        )

    def test_t7_informations_insuffisantes(self):
        self.verifier(
            "T7 - Une hypothèse, mais aucun diagnostic injustifié",
            {"culture_mais", "taches_feuilles", "lesions_allongees_cigare"},
            {"hyp_mais_helminthosporiose"},
            ["RH05"]
        )

    def test_t8_ajout_d_une_regle(self):
        faits = {"culture_tomate", "taches_feuilles", "feutrage_blanc_revers", "humidite_elevee"}
        regles_sans_rh36 = [regle for regle in REGLES if regle["id"] != "RH36"]

        self.verifier("T8a - Sans la règle RH36", faits, {"contexte_humide"}, ["RI02"], regles_sans_rh36)

        self.verifier(
            "T8b - Après ajout de RH36, sans modifier le moteur",
            faits,
            {"hyp_tomate_mildiou", "diag_tomate_mildiou"},
            ["RI02", "RH36", "RD79", "RC22", "RZ15", "RR22", "RG04", "RG13", "RZ20"]
        )


# ==================================================
# 2. BASE DE CONNAISSANCES
# ==================================================

class TestBaseConnaissances(unittest.TestCase):

    def test_exigences_du_sujet(self):
        self.assertGreaterEqual(len(REGLES), 30)
        self.assertGreaterEqual(len(QUESTIONS), 20)
        self.assertGreaterEqual(len(DIAGNOSTICS), 10)

    def test_regles_distinctes(self):
        self.assertEqual(len(set(identifiants(REGLES))), len(REGLES))
        contenus = {(frozenset(regle["conditions"]), regle["conclusion"]) for regle in REGLES}
        self.assertEqual(len(contenus), len(REGLES))

    def test_conditions_connues(self):
        """Une faute de frappe dans une condition rendrait la règle inutilisable."""

        observables = {question["fait"] for question in QUESTIONS}
        connus = observables | {contraire(fait) for fait in observables} | set(CULTURES) | set(ZONES)
        connus |= {regle["conclusion"] for regle in REGLES}

        for regle in REGLES:
            self.assertEqual(regle["conditions"] - connus, set(), regle["id"])

    def test_conclusions_et_sources_documentees(self):
        for regle in REGLES:
            if regle["conclusion"].startswith("reco_"):
                self.assertIn(regle["conclusion"], RECOMMANDATIONS)
            if regle["conclusion"].startswith("diag_"):
                self.assertIn(regle["conclusion"], DIAGNOSTICS)
            for code in filter(None, regle["source"].split(", ")):
                self.assertIn(code, SOURCES)


# ==================================================
# 3. BASE DE FAITS ET EXPLICATIONS
# ==================================================

class TestFaitsEtExplications(unittest.TestCase):

    def test_information_inconnue(self):
        self.assertEqual(convertir_reponse("sol_sec", "oui"), "sol_sec")
        self.assertEqual(convertir_reponse("sol_sec", "non"), "non_sol_sec")
        self.assertIsNone(convertir_reponse("sol_sec", "inconnu"))

    def test_fait_et_contraire(self):
        self.assertEqual(ajouter_fait({"sol_sec"}, "non_sol_sec"), {"sol_sec"})

    def test_detail_sans_phenomene(self):
        self.assertEqual(ajouter_fait({"non_taches_feuilles"}, "poudre_orange_sur_doigts"), {"non_taches_feuilles"})
        self.assertEqual(ajouter_fait({"pustules_rouille"}, "non_taches_feuilles"), {"pustules_rouille"})

    def test_combinaison_inhabituelle(self):
        self.assertIsNotNone(trouver_alerte("saison_seche", {"pluies_frequentes"}))
        self.assertIsNone(trouver_alerte("saison_seche", {"sol_sec"}))

    def test_deduction_contradictoire_refusee(self):
        """Le sol est déclaré sec : la zone humide ne doit pas faire conclure à un excès d'eau."""

        faits = {"culture_mais", "zone_foret_monomodale", "saison_pluies", "drainage_insuffisant",
                 "sol_sec", "temps_sec_prolonge"}
        faits_finaux, _ = chainage_avant(REGLES, faits)

        self.assertIn("deficit_hydrique", faits_finaux)
        self.assertNotIn("exces_eau_sol", faits_finaux)

    def test_sol_sec_bloque_exces_eau_sans_temps_sec(self):
        """Même sans temps sec prolongé, un sol sec exclut l'excès d'eau."""

        faits = {"culture_mais", "zone_foret_monomodale", "saison_pluies", "drainage_insuffisant",
                 "sol_sec", "fletrissement_plante"}
        faits_finaux, _ = chainage_avant(REGLES, faits)

        self.assertNotIn("exces_eau_sol", faits_finaux)
        self.assertNotIn("diag_mais_exces_eau", faits_finaux)

    def test_zone_seche_sans_contradiction_hydrique(self):
        """Un sol non sec ou engorgé en zone sèche ne doit pas diagnostiquer un déficit d'eau."""

        faits = {"culture_tomate", "zone_soudano_sahelienne", "saison_seche", "sol_engorge",
                 "drainage_insuffisant", "non_sol_sec", "fletrissement_plante",
                 "non_fletrissement_reprise_soir"}
        faits_finaux, _ = chainage_avant(REGLES, faits)

        self.assertIn("diag_tomate_exces_eau", faits_finaux)
        self.assertNotIn("diag_tomate_stress_hydrique", faits_finaux)

    def test_fertilisation_contradictoire_refusee(self):
        self.assertEqual(ajouter_fait({"absence_fertilisation"}, "forte_fumure_phosphatee"), {"absence_fertilisation"})
        self.assertEqual(ajouter_fait({"absence_fertilisation"}, "fumure_azotee_excessive"), {"absence_fertilisation"})

    def test_fletrissement_thermique_bloque_si_sol_engorge(self):
        faits = {"culture_tomate", "non_sol_sec", "sol_engorge", "drainage_insuffisant",
                 "fletrissement_plante", "fletrissement_reprise_soir", "temperature_elevee"}
        faits_finaux, _ = chainage_avant(REGLES, faits)

        self.assertIn("diag_tomate_exces_eau", faits_finaux)
        self.assertNotIn("fletrissement_thermique_passager", faits_finaux)

    def test_questions_adaptees(self):
        faits_demandes = {question["fait"] for question in questions_a_poser({"culture_mais"})}

        self.assertIn("coeur_mort", faits_demandes)
        self.assertNotIn("galles_racines", faits_demandes)
        self.assertNotIn("pustules_rouille", faits_demandes)
        self.assertNotIn("fumagine", faits_demandes)
        self.assertNotIn("arrosage_irregulier", faits_demandes)

    def test_chaine_de_raisonnement(self):
        faits = {"culture_manioc", "sol_engorge", "drainage_insuffisant", "racines_pourries",
                 "fletrissement_plante"}
        _, historique = chainage_avant(REGLES, faits)
        chaine = chaine_raisonnement("diag_manioc_pourriture_racines", historique)

        self.assertEqual(identifiants(chaine), ["RI07", "RH20", "RD35"])

    def test_pistes_de_confirmation(self):
        pistes = pistes_confirmation("hyp_mais_helminthosporiose", REGLES, {"hyp_mais_helminthosporiose"})
        self.assertEqual(pistes, [["contexte_humide"], ["inoculum_present_parcelle"]])

    def test_pistes_excluent_faits_intermediaires_impossibles(self):
        # Pas de chenilles -> degats_chenilles_foliaires est impossible
        faits_chenille = {"culture_mais", "feuilles_dechiquetees_cornet", "sciure_excrements_cornet",
                          "non_chenilles_presentes", "hyp_mais_chenille_legionnaire"}
        self.assertEqual(pistes_confirmation("hyp_mais_chenille_legionnaire", REGLES, faits_chenille), [])

        # Zone I -> zone_aire_zonocerus (Zones II, IV, V) est impossible
        faits_criquet = {"culture_manioc", "zone_soudano_sahelienne", "criquets_presents", "hyp_manioc_criquet_puant"}
        self.assertEqual(
            pistes_confirmation("hyp_manioc_criquet_puant", REGLES, faits_criquet),
            [["defoliation", "saison_seche"], ["tiges_ecorcees"]]
        )

        # Forte chaleur (> 30 °C) -> climat_frais_humide est impossible
        faits_mildiou = {"culture_tomate", "taches_feuilles", "feutrage_blanc_revers",
                         "temperature_elevee", "hyp_tomate_mildiou"}
        self.assertEqual(
            pistes_confirmation("hyp_tomate_mildiou", REGLES, faits_mildiou),
            [["lesions_brunes_tiges"], ["contexte_humide"]]
        )

    def test_libelle_cultures_zones_et_negations(self):
        self.assertEqual(libelle("culture_mais"), "Maïs")
        self.assertIn("Soudano-sahélienne", libelle("zone_soudano_sahelienne"))
        self.assertEqual(libelle("non_contexte_humide"), "NON Contexte humide")


# ==================================================
# 4. PROGRAMME COMPLET
# ==================================================

class TestProgramme(unittest.TestCase):

    def test_diagnostic_complet(self):
        affichage = executer_programme({
            "Votre choix": "1",
            "cœur mort": "o",
            "galeries remplies": "o",
            "justification": "o",
            "nouveau diagnostic": "n"
        })
        self.assertIn("Foreur des tiges du maïs", affichage)
        self.assertIn("JUSTIFICATION", affichage)

    def test_informations_insuffisantes(self):
        affichage = executer_programme({"Votre choix": "2", "justification": "n", "nouveau diagnostic": "n"})
        self.assertIn("insuffisantes", affichage)


if __name__ == "__main__":
    unittest.main()
