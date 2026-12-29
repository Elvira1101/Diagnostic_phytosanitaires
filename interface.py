"""Interface en ligne de commande : questions posées à l'utilisateur et affichage des résultats."""

from base_connaissances import CATEGORIES, CULTURES, DIAGNOSTICS, RECOMMANDATIONS, REGLES, ZONES
from base_faits import ajouter_fait, convertir_reponse, questions_a_poser, trouver_alerte
from module_explication import (
    chaine_raisonnement, decrire_regle, libelle, pistes_confirmation, references
)

REPONSES = {
    "o": "oui", "oui": "oui",
    "n": "non", "non": "non",
    "i": "inconnu", "inconnu": "inconnu", "": "inconnu"
}


# ==================================================
# 1. OUTILS D'AFFICHAGE ET DE SAISIE
# ==================================================

def afficher_titre(titre):
    print("\n" + titre)
    print("=" * len(titre))


def afficher_liste(elements, message_si_vide):
    for element in elements:
        print("-", element)

    if not elements:
        print(message_si_vide)


def saisir(message, valeurs):
    """Repose la question jusqu'à obtenir une réponse valide, puis renvoie sa valeur."""

    while True:

        reponse = input(message).lower().strip()

        if reponse in valeurs:
            return valeurs[reponse]

        print("Réponse invalide. Choix possibles :", ", ".join(cle for cle in valeurs if cle))


def confirmer(message):
    return saisir(message + " (o/n) : ", {"o": True, "oui": True, "n": False, "non": False})


def choisir_option(titre, options):
    """Affiche un menu numéroté et renvoie le fait choisi."""

    afficher_titre(titre)

    for numero, texte in enumerate(options.values(), start=1):
        print(f"{numero}. {texte}")

    faits_par_numero = {str(numero): fait for numero, fait in enumerate(options, start=1)}

    return saisir("Votre choix : ", faits_par_numero)


# ==================================================
# 2. COLLECTE DES FAITS
# ==================================================

def collecter_faits():
    """Pose les questions et renvoie la base de faits initiale."""

    faits = {choisir_option("CULTURE CONCERNEE", CULTURES)}

    zone = choisir_option("ZONE AGRO-ECOLOGIQUE", ZONES | {None: "Je ne sais pas"})
    if zone:
        faits.add(zone)

    afficher_titre("OBSERVATIONS")
    print("Répondez o (oui), n (non) ou i (je ne sais pas). La touche Entrée équivaut à i.")

    theme = None

    for question in questions_a_poser(faits):

        if question["theme"] != theme:
            theme = question["theme"]
            print(f"\n--- {theme} ---")

        poser_question(question, faits)

    return faits


def poser_question(question, faits):
    """Pose une question et enregistre la réponse si elle est cohérente."""

    while True:

        reponse = saisir(question["texte"] + " (o/n/i) : ", REPONSES)
        fait = convertir_reponse(question["fait"], reponse)

        if fait is None:
            return

        alerte = trouver_alerte(fait, faits)

        if alerte and not confirmer("ATTENTION : " + alerte + " Confirmez-vous ?"):
            continue

        conflits = ajouter_fait(faits, fait)

        if not conflits:
            return

        print("CONTRADICTION : cette réponse est refusée, car vous avez déjà déclaré :")
        afficher_liste([libelle(conflit) for conflit in sorted(conflits)], "")

        if confirmer("Remplacer l'ancienne réponse par la nouvelle ?"):
            faits -= conflits
            faits.add(fait)
            return


# ==================================================
# 3. AFFICHAGE DES RESULTATS
# ==================================================

def afficher_resultats(faits_initiaux, faits_finaux, historique):
    """Affiche le raisonnement, les diagnostics, les recommandations et les justifications."""

    # Les conclusions sont présentées dans l'ordre où elles ont été déduites
    deductions = [regle["conclusion"] for regle in historique]
    diagnostics = [fait for fait in deductions if fait in DIAGNOSTICS]

    afficher_titre("BASE DE FAITS INITIALE")
    afficher_liste(sorted(faits_initiaux), "Aucun fait.")

    afficher_titre("REGLES ACTIVEES (CHAINAGE AVANT)")
    afficher_liste(
        [f"{regle['id']} (priorité {regle['priorite']}) : {regle['conclusion']}" for regle in historique],
        "Aucune règle activée."
    )

    afficher_diagnostics(diagnostics)

    if not diagnostics:
        afficher_informations_insuffisantes(deductions, faits_finaux)

    afficher_recommandations(deductions)

    if historique and confirmer("\nAfficher la justification détaillée ?"):
        afficher_justifications(diagnostics, historique)


def afficher_diagnostics(diagnostics):
    afficher_titre("DIAGNOSTICS (CAUSES PROBABLES)")

    for diagnostic in diagnostics:
        fiche = DIAGNOSTICS[diagnostic]
        print("-", fiche["nom"])
        print("  Catégorie :", CATEGORIES[fiche["categorie"]])
        print("  Cause :", fiche["cause"])

    if not diagnostics:
        print("Aucun diagnostic confirmé.")


def afficher_informations_insuffisantes(deductions, faits):
    """Explique ce qui a été compris et ce qu'il faudrait observer pour conclure."""

    print("Les informations disponibles sont insuffisantes pour conclure.")

    hypotheses = [fait for fait in deductions if fait.startswith("hyp_")]
    constats = [fait for fait in deductions if not fait.startswith(("hyp_", "reco_"))]

    if constats:
        print("\nConstats établis :")
        afficher_liste([libelle(constat) for constat in constats], "")

    for hypothese in hypotheses:
        print("\nProblème suspecté :", libelle(hypothese))
        print("Il serait confirmé par l'un de ces éléments :")
        pistes = pistes_confirmation(hypothese, REGLES, faits)
        afficher_liste(
            [" ET ".join(libelle(fait) for fait in piste) for piste in pistes],
            "Aucun : les observations fournies écartent les confirmations connues."
        )


def afficher_recommandations(deductions):
    afficher_titre("RECOMMANDATIONS")

    conseils = [
        texte
        for fait in deductions if fait in RECOMMANDATIONS
        for texte in RECOMMANDATIONS[fait]
    ]

    afficher_liste(conseils, "Aucune recommandation sans élément supplémentaire.")


def afficher_justifications(diagnostics, historique):
    """Justifie chaque diagnostic ou, à défaut, toutes les déductions."""

    chaines = {
        DIAGNOSTICS[diagnostic]["nom"]: chaine_raisonnement(diagnostic, historique)
        for diagnostic in diagnostics
    }
    conclusions = {regle["conclusion"] for regle in historique}
    if chaines and "suspicion_bacterienne" in conclusions:
        chaines[libelle("suspicion_bacterienne")] = chaine_raisonnement(
            "suspicion_bacterienne", historique
        )
    if not chaines:
        chaines = {"déductions obtenues": historique}

    for nom, chaine in chaines.items():

        afficher_titre("JUSTIFICATION : " + nom)

        for etape, regle in enumerate(chaine, start=1):
            print(f"{etape}. {decrire_regle(regle)}")

        print("\nSources :")
        afficher_liste(references(chaine), "Aucune source.")
