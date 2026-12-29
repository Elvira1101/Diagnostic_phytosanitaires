"""API web (Flask) du système expert d'aide au diagnostic phytosanitaire.

Cette API expose le système existant à un frontend (React, Angular...). Elle ne
contient aucune connaissance agricole et ne recopie aucune logique : elle appelle
les modules du projet (base_faits, moteur_inference, module_explication) et met
leurs résultats en forme JSON.

L'API est sans état : à chaque appel, le frontend renvoie la culture, la zone et
la liste complète des réponses. Le serveur reconstruit la base de faits avec les
mêmes règles que l'interface console (contradictions, alertes, dépendances).

Lancement :   pip install flask      puis      python api.py
Adresse   :   http://127.0.0.1:5000/api/...   (documentation : API.md)
"""

import os

from flask import Flask, jsonify, request, send_from_directory

from base_connaissances import (
    CATEGORIES, CULTURES, DIAGNOSTICS, QUESTIONS, RECOMMANDATIONS, REGLES, SOURCES, ZONES
)
from base_faits import (
    NEGATION, ajouter_fait, contraire, convertir_reponse, questions_a_poser, trouver_alerte
)
from module_explication import chaine_raisonnement, est_exclu, libelle, pistes_confirmation, references
from moteur_inference import chainage_avant

app = Flask(__name__)
app.json.ensure_ascii = False          # accents lisibles dans les réponses JSON
app.json.sort_keys = False

QUESTIONS_PAR_FAIT = {question["fait"]: question for question in QUESTIONS}
REPONSES_VALIDES = {"oui", "non", "inconnu"}
DOSSIER_FRONTEND = os.path.join(os.path.dirname(os.path.abspath(__file__)), "frontend", "dist")


# ==================================================
# 1. ERREURS ET CORS
# ==================================================

class ErreurRequete(Exception):
    """Requête invalide : renvoyée au frontend avec un code HTTP et un message."""

    def __init__(self, erreur, statut=400, **details):
        super().__init__(erreur)
        self.statut = statut
        self.contenu = {"erreur": erreur, **details}


@app.errorhandler(ErreurRequete)
def gerer_erreur(erreur):
    return jsonify(erreur.contenu), erreur.statut


@app.after_request
def autoriser_frontend(reponse):
    """Autorise le frontend de développement (Vite sur le port 5173, par exemple)."""

    reponse.headers["Access-Control-Allow-Origin"] = os.environ.get("PHYTODIAG_ORIGINE", "*")
    reponse.headers["Access-Control-Allow-Headers"] = "Content-Type"
    reponse.headers["Access-Control-Allow-Methods"] = "GET, POST, OPTIONS"
    return reponse


# ==================================================
# 2. CONVERSIONS VERS JSON
# ==================================================

def question_json(question):
    return {
        "fait": question["fait"],
        "theme": question["theme"],
        "texte": question["texte"],
        "depend_de": question["depend_de"],
    }


def fait_json(fait):
    """Un fait avec son texte lisible ; pour une observation, la question et la réponse."""

    base = contraire(fait) if fait.startswith(NEGATION) else fait
    contenu = {"fait": fait, "libelle": libelle(fait)}
    if base in QUESTIONS_PAR_FAIT:
        contenu["question"] = QUESTIONS_PAR_FAIT[base]["texte"]
        contenu["reponse"] = "non" if fait.startswith(NEGATION) else "oui"
    return contenu


def questions_utiles(fait, culture, faits, vus=frozenset()):
    """Questions sans réponse qui peuvent établir un fait, directement ou par les règles."""

    if fait in faits or fait in vus or est_exclu(fait, REGLES, faits):
        return []

    base = contraire(fait) if fait.startswith(NEGATION) else fait
    if base in QUESTIONS_PAR_FAIT:
        return [fait] if culture in QUESTIONS_PAR_FAIT[base]["cultures"] else []

    trouvees = []
    for regle in REGLES:
        if regle["conclusion"] != fait or any(est_exclu(c, REGLES, faits) for c in regle["conditions"]):
            continue
        for condition in sorted(regle["conditions"]):
            trouvees += questions_utiles(condition, culture, faits, vus | {fait})
    return list(dict.fromkeys(trouvees))


def piste_json(fait, culture, faits):
    """Un fait manquant ; s'il est déduit, les questions qui permettraient de l'établir."""

    contenu = fait_json(fait)
    if "question" not in contenu:
        contenu["questions"] = [fait_json(f) for f in questions_utiles(fait, culture, faits)]
    return contenu


def type_regle(regle):
    """Type d'une règle d'après le préfixe de son identifiant."""

    prefixes = {
        "RB": "alerte", "RI": "intermediaire", "RH": "hypothese", "RD": "diagnostic",
        "RZ": "zone", "RP": "risque", "RC": "categorie", "RR": "recommandation", "RG": "recommandation",
    }
    return prefixes.get(regle["id"][:2], "autre")


def regle_json(regle):
    return {
        "id": regle["id"],
        "type": type_regle(regle),
        "priorite": regle["priorite"],
        "conditions": sorted(regle["conditions"]),
        "conclusion": regle["conclusion"],
        "conclusion_libelle": libelle(regle["conclusion"]),
        "description": regle["description"],
        "sources": [code for code in regle["source"].split(", ") if code],
    }


def diagnostic_json(diagnostic, historique):
    fiche = DIAGNOSTICS[diagnostic]
    chaine = chaine_raisonnement(diagnostic, historique)
    return {
        "id": diagnostic,
        "numero": fiche.get("numero"),
        "nom": fiche["nom"],
        "categorie": fiche["categorie"],
        "categorie_nom": CATEGORIES[fiche["categorie"]],
        "cause": fiche["cause"],
        "recommandations": fiche["recommandations"],
        "chaine": [regle["id"] for regle in chaine],
        "references": references(chaine),
    }


# ==================================================
# 3. RECONSTRUCTION DE LA BASE DE FAITS
# ==================================================

def lire_contexte(donnees):
    """Vérifie la culture et la zone envoyées par le frontend."""

    if not isinstance(donnees, dict):
        raise ErreurRequete("Le corps de la requête doit être un objet JSON.")

    culture = donnees.get("culture")
    if culture not in CULTURES:
        raise ErreurRequete("Culture inconnue.", cultures_possibles=list(CULTURES))

    zone = donnees.get("zone")
    if zone is not None and zone not in ZONES:
        raise ErreurRequete("Zone inconnue.", zones_possibles=list(ZONES))

    reponses = donnees.get("reponses", [])
    if not isinstance(reponses, list):
        raise ErreurRequete("« reponses » doit être une liste.")

    return culture, zone, reponses


def construire_faits(culture, zone, reponses):
    """
    Rejoue les réponses dans l'ordre, avec les mêmes contrôles que la console.

    Chaque réponse : {"fait": ..., "reponse": "oui"|"non"|"inconnu",
                      "confirme": true (alerte acceptée), "remplacer": true (contradiction tranchée)}
    Lève ErreurRequete (409) sur la première réponse qui crée une alerte non confirmée
    ou une contradiction non tranchée : le frontend affiche alors le message.
    Renvoie les faits et l'ensemble des questions déjà répondues (inconnu compris).
    """

    faits = {culture} | ({zone} if zone else set())
    repondues = set()

    for position, element in enumerate(reponses):

        if not isinstance(element, dict):
            raise ErreurRequete("Chaque réponse doit être un objet JSON.", position=position)

        fait, reponse = element.get("fait"), element.get("reponse")

        if fait not in QUESTIONS_PAR_FAIT:
            raise ErreurRequete("Question inconnue.", position=position, fait=fait)
        if reponse not in REPONSES_VALIDES:
            raise ErreurRequete("Réponse invalide : oui, non ou inconnu.", position=position, fait=fait)
        if culture not in QUESTIONS_PAR_FAIT[fait]["cultures"]:
            raise ErreurRequete("Cette question ne concerne pas la culture choisie.", position=position, fait=fait)

        repondues.add(fait)
        nouveau = convertir_reponse(fait, reponse)
        if nouveau is None:
            continue

        alerte = trouver_alerte(nouveau, faits)
        if alerte and not element.get("confirme"):
            raise ErreurRequete(
                "Combinaison inhabituelle : confirmation demandée.", 409,
                type="alerte", position=position, fait=fait, message=alerte,
            )

        conflits = ajouter_fait(faits, nouveau)
        if conflits:
            if not element.get("remplacer"):
                raise ErreurRequete(
                    "Cette réponse contredit une réponse précédente.", 409,
                    type="contradiction", position=position, fait=fait,
                    conflits=[fait_json(conflit) for conflit in sorted(conflits)],
                )
            faits -= conflits
            faits.add(nouveau)

    return faits, repondues


def questions_restantes(faits, repondues):
    """Questions encore utiles, dans l'ordre du questionnaire."""

    return [question for question in questions_a_poser(faits) if question["fait"] not in repondues]


# ==================================================
# 4. ENDPOINTS
# ==================================================

@app.get("/api/sante")
def sante():
    return jsonify({"statut": "ok", "regles": len(REGLES), "diagnostics": len(DIAGNOSTICS),
                    "questions": len(QUESTIONS)})


@app.get("/api/config")
def config():
    """Listes nécessaires aux premiers écrans : cultures, zones, catégories."""

    return jsonify({
        "cultures": [{"id": cle, "nom": nom} for cle, nom in CULTURES.items()],
        "zones": [{"id": cle, "nom": nom} for cle, nom in ZONES.items()],
        "categories": [{"id": cle, "nom": nom} for cle, nom in CATEGORIES.items()],
    })


@app.post("/api/questionnaire")
def questionnaire():
    """
    Renvoie la question suivante à poser, compte tenu des réponses déjà données.
    Une réponse incohérente renvoie 409 avec le détail (contradiction ou alerte).
    """

    culture, zone, reponses = lire_contexte(request.get_json(silent=True))
    faits, repondues = construire_faits(culture, zone, reponses)
    restantes = questions_restantes(faits, repondues)
    nb_repondues = len(repondues)

    return jsonify({
        "termine": not restantes,
        "question": question_json(restantes[0]) if restantes else None,
        "numero": nb_repondues + 1 if restantes else nb_repondues,
        "total_estime": nb_repondues + len(restantes),
        "reponses": [
            {"fait": r["fait"], "reponse": r["reponse"], "question": QUESTIONS_PAR_FAIT[r["fait"]]["texte"]}
            for r in reponses
        ],
    })


@app.post("/api/diagnostic")
def diagnostic():
    """Lance le chaînage avant et renvoie diagnostics, hypothèses, recommandations et trace."""

    culture, zone, reponses = lire_contexte(request.get_json(silent=True))
    faits_initiaux, _ = construire_faits(culture, zone, reponses)
    faits_finaux, historique = chainage_avant(REGLES, faits_initiaux)

    deductions = [regle["conclusion"] for regle in historique]
    diagnostics = [fait for fait in deductions if fait in DIAGNOSTICS]
    hypotheses = [fait for fait in deductions
                  if fait.startswith("hyp_") and fait.replace("hyp_", "diag_") not in diagnostics]
    constats = [fait for fait in deductions
                if not fait.startswith(("hyp_", "reco_", "diag_", "categorie_"))]

    recommandations = []
    for fait in deductions:
        for texte in RECOMMANDATIONS.get(fait, []):
            recommandations.append({
                "id": fait, "texte": texte,
                "urgent": texte.upper().startswith("URGENT"),
            })

    return jsonify({
        "culture": {"id": culture, "nom": CULTURES[culture]},
        "zone": {"id": zone, "nom": ZONES[zone]} if zone else None,
        "faits_initiaux": [fait_json(fait) for fait in sorted(faits_initiaux)],
        "diagnostics": [diagnostic_json(d, historique) for d in diagnostics],
        "hypotheses": [
            {
                "id": hypothese,
                "nom": libelle(hypothese),
                "pistes": [[piste_json(f, culture, faits_finaux) for f in piste]
                           for piste in pistes_confirmation(hypothese, REGLES, faits_finaux)],
            }
            for hypothese in hypotheses
        ],
        "constats": [fait_json(fait) for fait in constats],
        "suspicion_bacterienne": "suspicion_bacterienne" in faits_finaux,
        "recommandations": recommandations,
        "informations_suffisantes": bool(diagnostics),
        "regles_activees": [regle_json(regle) for regle in historique],
    })


@app.post("/api/explication")
def explication():
    """
    Justifie une conclusion (corps : culture, zone, reponses, cible).
    Sans cible : toutes les déductions (« comment le système a raisonné »).
    """

    donnees = request.get_json(silent=True)
    culture, zone, reponses = lire_contexte(donnees)
    faits_initiaux, _ = construire_faits(culture, zone, reponses)
    faits_finaux, historique = chainage_avant(REGLES, faits_initiaux)

    cible = donnees.get("cible")
    if cible is not None and cible not in faits_finaux:
        raise ErreurRequete("Cette conclusion n'a pas été déduite.", 404, cible=cible)

    chaine = chaine_raisonnement(cible, historique) if cible else historique
    utilises = {condition for regle in chaine for condition in regle["conditions"]}
    observes = [fait for fait in sorted(faits_initiaux) if fait in utilises or cible is None]

    return jsonify({
        "cible": fait_json(cible) if cible else None,
        "observations": [fait_json(fait) for fait in observes],
        "deductions": [regle_json(r) for r in chaine if type_regle(r) not in ("diagnostic",)],
        "conclusion": [regle_json(r) for r in chaine if type_regle(r) == "diagnostic"],
        "regles": [regle_json(regle) for regle in chaine],
        "references": references(chaine),
    })


@app.get("/api/sources/<code>")
def source(code):
    if code not in SOURCES:
        raise ErreurRequete("Source inconnue.", 404, code=code)
    return jsonify({"code": code, "reference": SOURCES[code]})


# ==================================================
# 5. FRONTEND COMPILÉ (facultatif)
# ==================================================

@app.get("/")
@app.get("/<path:chemin>")
def frontend(chemin="index.html"):
    """Sert le frontend React compilé (frontend/dist) s'il existe."""

    if chemin.startswith("api/"):
        raise ErreurRequete("Adresse d'API inconnue.", 404)
    if not os.path.isdir(DOSSIER_FRONTEND):
        return jsonify({"message": "API PhytoDiag en marche. Documentation : API.md"})
    fichier = os.path.join(DOSSIER_FRONTEND, chemin)
    if os.path.isfile(fichier):
        return send_from_directory(DOSSIER_FRONTEND, chemin)
    return send_from_directory(DOSSIER_FRONTEND, "index.html")


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=int(os.environ.get("PORT", 5000)), debug=True)
