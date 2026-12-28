"""Moteur d'inférence : raisonnement par chaînage avant.

Le moteur ne contient aucune connaissance agricole : il reçoit les règles en paramètre.
"""

from base_faits import ajouter_fait, trouver_conflits


# ==================================================
# 1. IDENTIFICATION DES REGLES APPLICABLES
# ==================================================

def regles_applicables(regles, faits):
    """Renvoie les règles dont les conditions sont vraies et la conclusion nouvelle et cohérente."""

    return [
        regle for regle in regles
        if regle["conditions"].issubset(faits)
        and regle["conclusion"] not in faits
        and not trouver_conflits(regle["conclusion"], faits)
    ]


# ==================================================
# 2. RESOLUTION DES CONFLITS ENTRE REGLES
# ==================================================

def choisir_regle(applicables):
    """Choisit la règle la plus prioritaire, puis la plus spécifique (le plus de conditions).

    S'il reste une égalité, max() garde la première règle dans l'ordre de la base.
    """

    return max(
        applicables,
        key=lambda regle: (regle["priorite"], len(regle["conditions"]))
    )


# ==================================================
# 3. CHAINAGE AVANT
# ==================================================

def chainage_avant(regles, faits_initiaux):
    """Active les règles une à une jusqu'à ce qu'aucune ne soit applicable.

    Renvoie la base de faits finale et l'historique des règles activées, dans l'ordre.
    """

    faits = faits_initiaux.copy()
    historique = []

    while applicables := regles_applicables(regles, faits):

        regle = choisir_regle(applicables)

        ajouter_fait(faits, regle["conclusion"])
        historique.append(regle)

    return faits, historique
