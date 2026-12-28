"""Module d'explication : historique et justification des déductions.

Les fonctions renvoient du texte ou des listes. L'affichage est fait par interface.py.
"""

from base_connaissances import DIAGNOSTICS, LIBELLES, QUESTIONS, SOURCES
from base_faits import NEGATION, contraire, trouver_conflits

TEXTES_QUESTIONS = {question["fait"]: question["texte"] for question in QUESTIONS}


# ==================================================
# 1. TRADUCTION DES FAITS
# ==================================================

def libelle(fait):
    """Traduit un fait symbolique en texte lisible."""

    if fait.startswith(NEGATION):
        return TEXTES_QUESTIONS[contraire(fait)] + " NON"

    if fait in TEXTES_QUESTIONS:
        return TEXTES_QUESTIONS[fait] + " OUI"

    if fait.startswith("hyp_"):
        return DIAGNOSTICS[fait.replace("hyp_", "diag_")]["nom"]

    return LIBELLES.get(fait, fait)


# ==================================================
# 2. JUSTIFICATION DES CONCLUSIONS
# ==================================================

def decrire_regle(regle):
    """Présente une règle sous la forme SI ... ALORS ..., avec sa justification."""

    return (
        f"{regle['id']} (priorité {regle['priorite']})\n"
        f"   SI {' ET '.join(sorted(regle['conditions']))}\n"
        f"   ALORS {regle['conclusion']}\n"
        f"   Car : {regle['description']}"
        + (f" [{regle['source']}]" if regle["source"] else "")
    )


def chaine_raisonnement(conclusion, historique):
    """Renvoie les seules règles de l'historique qui ont mené à la conclusion."""

    faits_a_justifier = {conclusion}
    chaine = []

    # On remonte de la conclusion vers les faits initiaux
    for regle in reversed(historique):
        if regle["conclusion"] in faits_a_justifier:
            faits_a_justifier |= regle["conditions"]
            chaine.insert(0, regle)

    return chaine


def references(regles):
    """Renvoie les références documentaires complètes des règles données."""

    codes = {code for regle in regles for code in regle["source"].split(", ") if code}

    return [f"[{code}] {SOURCES[code]}" for code in sorted(codes)]


# ==================================================
# 3. OBSERVATIONS MANQUANTES
# ==================================================

def pistes_confirmation(hypothese, regles, faits):
    """Renvoie, pour chaque règle qui confirmerait l'hypothèse, les faits encore inconnus."""

    pistes = []

    for regle in regles:

        manquants = regle["conditions"] - faits
        deja_exclu = any(trouver_conflits(fait, faits) for fait in manquants)

        if hypothese in regle["conditions"] and not deja_exclu:
            pistes.append(sorted(manquants))

    return pistes
