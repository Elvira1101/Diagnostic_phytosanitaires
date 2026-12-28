"""Base de faits : acquisition et gestion des faits.

Un phénomène observé ajoute un fait (sol_sec).
Un phénomène non observé ajoute son contraire (non_sol_sec).
Une information inconnue n'ajoute rien : elle n'est jamais considérée comme fausse.
"""

from base_connaissances import COMBINAISONS_INHABITUELLES, GROUPES_INCOMPATIBLES, QUESTIONS

NEGATION = "non_"

# Exemple : une rouille observée suppose que des taches sont observées.
FAITS_REQUIS = {
    question["fait"]: question["depend_de"]
    for question in QUESTIONS
    if question["depend_de"]
}


# ==================================================
# 1. ACQUISITION DES FAITS
# ==================================================

def questions_a_poser(faits):
    """Fournit une à une les questions utiles, selon la culture et les réponses déjà données."""

    for question in QUESTIONS:

        culture_concernee = question["cultures"] & faits
        detail_utile = question["depend_de"] is None or question["depend_de"] in faits

        if culture_concernee and detail_utile:
            yield question


def convertir_reponse(fait, reponse):
    """Traduit une réponse (oui, non, inconnu) en fait. Renvoie None si inconnu."""

    if reponse == "oui":
        return fait

    if reponse == "non":
        return contraire(fait)

    return None


# ==================================================
# 2. COHERENCE DES FAITS
# ==================================================

def contraire(fait):
    """Renvoie la négation d'un fait : sol_sec <-> non_sol_sec."""

    if fait.startswith(NEGATION):
        return fait.removeprefix(NEGATION)

    return NEGATION + fait


def faits_requis(fait):
    """Renvoie les phénomènes supposés par un détail : pustules_rouille -> taches_feuilles."""

    requis = set()

    while fait in FAITS_REQUIS:
        fait = FAITS_REQUIS[fait]
        requis.add(fait)

    return requis


def sont_incompatibles(fait_a, fait_b):
    """Indique si deux faits ne peuvent pas être vrais en même temps."""

    if fait_a == fait_b:
        return False

    meme_groupe = any({fait_a, fait_b} <= groupe for groupe in GROUPES_INCOMPATIBLES)

    # Un détail observé est incompatible avec l'absence du phénomène dont il dépend
    return (
        meme_groupe
        or contraire(fait_a) in {fait_b} | faits_requis(fait_b)
        or contraire(fait_b) in faits_requis(fait_a)
    )


def trouver_conflits(fait, faits):
    """Renvoie les faits déjà connus qui contredisent le nouveau fait."""

    return {connu for connu in faits if sont_incompatibles(fait, connu)}


def ajouter_fait(faits, fait):
    """Ajoute le fait s'il est cohérent. Renvoie les conflits (ensemble vide si ajouté)."""

    conflits = trouver_conflits(fait, faits)

    if not conflits:
        faits.add(fait)

    return conflits


def trouver_alerte(fait, faits):
    """Renvoie un message si le nouveau fait crée une combinaison rare, sinon None."""

    for combinaison in COMBINAISONS_INHABITUELLES:
        if fait in combinaison["faits"] and combinaison["faits"] <= faits | {fait}:
            return combinaison["message"]

    return None
