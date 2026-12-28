"""Système expert agricole : coordination des différents composants."""

from base_connaissances import REGLES
from interface import afficher_resultats, afficher_titre, collecter_faits, confirmer
from moteur_inference import chainage_avant


def effectuer_diagnostic():
    """Enchaîne les étapes d'un diagnostic : faits, raisonnement, résultats."""

    faits_initiaux = collecter_faits()
    faits_finaux, historique = chainage_avant(REGLES, faits_initiaux)
    afficher_resultats(faits_initiaux, faits_finaux, historique)


def main():
    afficher_titre("SYSTEME EXPERT D'AIDE AU DIAGNOSTIC AGRICOLE")

    effectuer_diagnostic()

    while confirmer("\nEffectuer un nouveau diagnostic ?"):
        effectuer_diagnostic()

    print("Au revoir.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nProgramme interrompu.")
