"""Base de connaissances : connaissances agronomiques et règles de production.

Ce fichier contient uniquement des données. Pour enrichir le système, on ajoute
une règle, une question ou un diagnostic ici, sans modifier les autres modules.
Contenu issu du document « Base de connaissances commune ».
"""


# ==================================================
# 1. CULTURES, ZONES ET CATEGORIES
# ==================================================

CULTURES = {
    "culture_mais": "Maïs",
    "culture_manioc": "Manioc",
    "culture_tomate": "Tomate",
}

ZONES = {
    "zone_soudano_sahelienne": "Zone I - Soudano-sahélienne (Extrême-Nord, Nord)",
    "zone_hautes_savanes": "Zone II - Hautes savanes guinéennes (Adamaoua ; Mbam, Lom-et-Djérem (Centre))",
    "zone_hauts_plateaux_ouest": "Zone III - Hauts plateaux de l’Ouest (Ouest, Nord-Ouest)",
    "zone_foret_monomodale": "Zone IV - Forêt humide à pluviométrie monomodale (Littoral, Sud-Ouest)",
    "zone_foret_bimodale": "Zone V - Forêt humide à pluviométrie bimodale (Centre, Sud, Est)",
}

CATEGORIES = {
    "categorie_maladie_fongique": "Maladie fongique",
    "categorie_maladie_virale": "Maladie virale",
    "categorie_ravageur": "Attaque de ravageurs",
    "categorie_carence": "Carence nutritionnelle",
    "categorie_stress_hydrique": "Stress hydrique",
}


# ==================================================
# 2. QUESTIONNAIRE
# ==================================================

# "depend_de" : la question n'est posée que si ce fait a été observé.

TOUTES = set(CULTURES)

QUESTIONS = [
    # --- Conditions environnementales ---
    {
        "fait": "humidite_elevee",
        "theme": "Conditions environnementales",
        "texte": "L’air est-il très humide ces derniers jours (brouillard, forte rosée le matin) ?",
        "cultures": TOUTES,
        "depend_de": None
    },
    {
        "fait": "pluies_frequentes",
        "theme": "Conditions environnementales",
        "texte": "A-t-il plu fréquemment au cours des deux dernières semaines ?",
        "cultures": TOUTES,
        "depend_de": None
    },
    {
        "fait": "temps_sec_prolonge",
        "theme": "Conditions environnementales",
        "texte": "Y a-t-il eu une longue période sans pluie (plus de deux semaines) ?",
        "cultures": TOUTES,
        "depend_de": None
    },
    {
        "fait": "saison_seche",
        "theme": "Conditions environnementales",
        "texte": "Sommes-nous actuellement en saison sèche ?",
        "cultures": TOUTES,
        "depend_de": None
    },
    {
        "fait": "saison_pluies",
        "theme": "Conditions environnementales",
        "texte": "Sommes-nous actuellement en saison des pluies ?",
        "cultures": TOUTES,
        "depend_de": None
    },
    {
        "fait": "temperature_elevee",
        "theme": "Conditions environnementales",
        "texte": "Fait-il très chaud en journée (plus de 30 °C) ?",
        "cultures": TOUTES,
        "depend_de": None
    },
    {
        "fait": "temperature_fraiche",
        "theme": "Conditions environnementales",
        "texte": "Les températures sont-elles fraîches à modérées (environ 15 à 27 °C en journée) ?",
        "cultures": TOUTES,
        "depend_de": None
    },
    # --- Sol et eau ---
    {
        "fait": "sol_sec",
        "theme": "Sol et eau",
        "texte": "Le sol est-il sec en profondeur (sec à plus de 5 cm sous la surface) ?",
        "cultures": TOUTES,
        "depend_de": None
    },
    {
        "fait": "sol_engorge",
        "theme": "Sol et eau",
        "texte": "Le sol est-il gorgé d’eau ou de l’eau stagne-t-elle au pied des plantes ?",
        "cultures": TOUTES,
        "depend_de": None
    },
    {
        "fait": "drainage_insuffisant",
        "theme": "Sol et eau",
        "texte": "L’eau s’évacue-t-elle mal après la pluie (bas-fond, sol argileux et compact) ?",
        "cultures": TOUTES,
        "depend_de": None
    },
    {
        "fait": "sol_sableux_pauvre",
        "theme": "Sol et eau",
        "texte": "Le sol est-il sableux et pauvre ?",
        "cultures": TOUTES,
        "depend_de": None
    },
    {
        "fait": "sol_acide",
        "theme": "Sol et eau",
        "texte": "Une analyse ou un test a-t-il montré que le sol est acide ?",
        "cultures": TOUTES,
        "depend_de": None
    },
    {
        "fait": "arrosage_irregulier",
        "theme": "Sol et eau",
        "texte": "L’arrosage est-il irrégulier (alternance de périodes sèches et d’arrosages abondants) ?",
        "cultures": {"culture_tomate"},
        "depend_de": None
    },
    {
        "fait": "sol_pauvre",
        "theme": "Sol et eau",
        "texte": "Le sol est-il réputé pauvre ou épuisé (rendements en baisse) ?",
        "cultures": TOUTES,
        "depend_de": None
    },
    # --- Pratiques culturales ---
    {
        "fait": "absence_fertilisation",
        "theme": "Pratiques culturales",
        "texte": "Aucun engrais ni fumure organique n’a-t-il été apporté cette saison ?",
        "cultures": TOUTES,
        "depend_de": None
    },
    {
        "fait": "forte_fumure_phosphatee",
        "theme": "Pratiques culturales",
        "texte": "Avez-vous apporté une forte dose d’engrais phosphaté ?",
        "cultures": {"culture_mais"},
        "depend_de": None
    },
    {
        "fait": "fumure_azotee_excessive",
        "theme": "Pratiques culturales",
        "texte": "Avez-vous apporté beaucoup d’engrais azoté (urée, NPK riche en azote) ?",
        "cultures": {"culture_tomate"},
        "depend_de": None
    },
    {
        "fait": "monoculture_repetee",
        "theme": "Pratiques culturales",
        "texte": "La même culture est-elle cultivée sur cette parcelle depuis plusieurs saisons ?",
        "cultures": TOUTES,
        "depend_de": None
    },
    {
        "fait": "residus_culture_laisses",
        "theme": "Pratiques culturales",
        "texte": "Les résidus de la culture précédente sont-ils restés sur la parcelle ?",
        "cultures": TOUTES,
        "depend_de": None
    },
    {
        "fait": "boutures_origine_inconnue",
        "theme": "Pratiques culturales",
        "texte": "Les boutures proviennent-elles d’un champ non contrôlé ou d’origine inconnue ?",
        "cultures": {"culture_manioc"},
        "depend_de": None
    },
    {
        "fait": "semis_tardif",
        "theme": "Pratiques culturales",
        "texte": "Le semis a-t-il été tardif ou échelonné ?",
        "cultures": {"culture_mais"},
        "depend_de": None
    },
    {
        "fait": "parcelle_ancienne_foret",
        "theme": "Pratiques culturales",
        "texte": "La parcelle a-t-elle été gagnée récemment sur une forêt ?",
        "cultures": {"culture_manioc"},
        "depend_de": None
    },
    # --- Aspect général de la plante ---
    {
        "fait": "plante_rabougrie",
        "theme": "Aspect général de la plante",
        "texte": "Les plantes ont-elles une croissance ralentie ou une taille réduite (rabougries) ?",
        "cultures": TOUTES,
        "depend_de": None
    },
    {
        "fait": "fletrissement_plante",
        "theme": "Aspect général de la plante",
        "texte": "Les plantes sont-elles flétries (feuilles et tiges qui pendent) ?",
        "cultures": TOUTES,
        "depend_de": None
    },
    {
        "fait": "fletrissement_reprise_soir",
        "theme": "Aspect général de la plante",
        "texte": "Les plantes flétries se redressent-elles le soir ou le lendemain matin ?",
        "cultures": TOUTES,
        "depend_de": "fletrissement_plante"
    },
    {
        "fait": "fletrissement_unilateral",
        "theme": "Aspect général de la plante",
        "texte": "Le flétrissement ou le jaunissement commence-t-il d’un seul côté de la plante ou sur une seule branche ?",
        "cultures": {"culture_tomate"},
        "depend_de": "fletrissement_plante"
    },
    {
        "fait": "brunissement_vaisseaux",
        "theme": "Aspect général de la plante",
        "texte": "En coupant la tige à la base, l’intérieur est-il brun-rouge au lieu d’être blanc-ivoire ?",
        "cultures": {"culture_tomate"},
        "depend_de": "fletrissement_plante"
    },
    {
        "fait": "defoliation",
        "theme": "Aspect général de la plante",
        "texte": "Les plantes perdent-elles beaucoup de feuilles (défoliation) ?",
        "cultures": TOUTES,
        "depend_de": None
    },
    {
        "fait": "verse_plantes",
        "theme": "Aspect général de la plante",
        "texte": "Les plants de maïs se couchent-ils (verse) ?",
        "cultures": {"culture_mais"},
        "depend_de": None
    },
    {
        "fait": "tiges_cassees",
        "theme": "Aspect général de la plante",
        "texte": "Des tiges de maïs se cassent-elles ?",
        "cultures": {"culture_mais"},
        "depend_de": None
    },
    {
        "fait": "chute_fleurs",
        "theme": "Aspect général de la plante",
        "texte": "Les fleurs tombent-elles avant de former des fruits ?",
        "cultures": {"culture_tomate"},
        "depend_de": None
    },
    {
        "fait": "plante_jeune",
        "theme": "Aspect général de la plante",
        "texte": "Les plants sont-ils encore jeunes ?",
        "cultures": {"culture_mais"},
        "depend_de": None
    },
    {
        "fait": "fletrissement_rapide_feuilles_vertes",
        "theme": "Aspect général de la plante",
        "texte": "La plante flétrit-elle brusquement en gardant ses feuilles vertes ?",
        "cultures": {"culture_tomate"},
        "depend_de": "fletrissement_plante"
    },
    # --- Feuilles ---
    {
        "fait": "jaunissement_feuilles_anciennes",
        "theme": "Feuilles",
        "texte": "Les feuilles les plus anciennes (du bas) jaunissent-elles ?",
        "cultures": TOUTES,
        "depend_de": None
    },
    {
        "fait": "jaunissement_feuilles_jeunes",
        "theme": "Feuilles",
        "texte": "Les jeunes feuilles (du haut) jaunissent-elles ?",
        "cultures": TOUTES,
        "depend_de": None
    },
    {
        "fait": "jaunissement_en_v_pointe",
        "theme": "Feuilles",
        "texte": "Le jaunissement forme-t-il un V qui part de la pointe et descend le long de la nervure centrale ?",
        "cultures": {"culture_mais"},
        "depend_de": "jaunissement_feuilles_anciennes"
    },
    {
        "fait": "chlorose_internervaire",
        "theme": "Feuilles",
        "texte": "Le jaunissement se situe-t-il entre les nervures, qui restent vertes ?",
        "cultures": TOUTES,
        "depend_de": None
    },
    {
        "fait": "bandes_blanches_jeunes_feuilles",
        "theme": "Feuilles",
        "texte": "Voit-on de larges bandes blanchâtres de part et d’autre de la nervure centrale des jeunes feuilles ?",
        "cultures": {"culture_mais"},
        "depend_de": None
    },
    {
        "fait": "feuilles_violacees",
        "theme": "Feuilles",
        "texte": "Les feuilles présentent-elles une coloration rouge-violacée (surtout sur jeunes plants) ?",
        "cultures": {"culture_mais"},
        "depend_de": None
    },
    {
        "fait": "bords_feuilles_brules_anciennes",
        "theme": "Feuilles",
        "texte": "Les bords des feuilles anciennes jaunissent-ils puis brunissent-ils comme brûlés ?",
        "cultures": {"culture_mais", "culture_manioc"},
        "depend_de": None
    },
    {
        "fait": "stries_chlorotiques_paralleles",
        "theme": "Feuilles",
        "texte": "Voit-on des stries fines jaunes ou blanches, parallèles aux nervures, sur les jeunes feuilles ?",
        "cultures": {"culture_mais"},
        "depend_de": None
    },
    {
        "fait": "mosaique_jaune_vert",
        "theme": "Feuilles",
        "texte": "Les feuilles présentent-elles une mosaïque de zones jaunes et vertes ?",
        "cultures": {"culture_manioc"},
        "depend_de": None
    },
    {
        "fait": "feuilles_deformees",
        "theme": "Feuilles",
        "texte": "Les feuilles sont-elles déformées, tordues ou gaufrées ?",
        "cultures": {"culture_manioc", "culture_tomate"},
        "depend_de": None
    },
    {
        "fait": "feuilles_enroulees_vers_haut",
        "theme": "Feuilles",
        "texte": "Les feuilles s’enroulent-elles vers le haut (en cuillère) ?",
        "cultures": {"culture_tomate"},
        "depend_de": None
    },
    {
        "fait": "bords_jaunes_jeunes_feuilles",
        "theme": "Feuilles",
        "texte": "Les bords des jeunes feuilles sont-ils jaunes ?",
        "cultures": {"culture_tomate"},
        "depend_de": None
    },
    {
        "fait": "feuilles_reduites",
        "theme": "Feuilles",
        "texte": "Les nouvelles feuilles sont-elles plus petites que la normale ?",
        "cultures": {"culture_tomate"},
        "depend_de": None
    },
    {
        "fait": "ponctuations_jaunes",
        "theme": "Feuilles",
        "texte": "Les jeunes feuilles portent-elles de très nombreux petits points jaunâtres (aspect moucheté) ?",
        "cultures": {"culture_manioc"},
        "depend_de": None
    },
    {
        "fait": "mines_galeries_feuilles",
        "theme": "Feuilles",
        "texte": "Voit-on des galeries ou des plages blanchâtres translucides à l’intérieur des feuilles (mines) ?",
        "cultures": {"culture_tomate"},
        "depend_de": None
    },
    {
        "fait": "excrements_noirs_mines",
        "theme": "Feuilles",
        "texte": "Les mines contiennent-elles de petits excréments noirs ?",
        "cultures": {"culture_tomate"},
        "depend_de": "mines_galeries_feuilles"
    },
    {
        "fait": "perforations_feuilles",
        "theme": "Feuilles",
        "texte": "Les feuilles sont-elles trouées ou rongées ?",
        "cultures": TOUTES,
        "depend_de": None
    },
    {
        "fait": "feuilles_dechiquetees_cornet",
        "theme": "Feuilles",
        "texte": "Les feuilles du cornet (cœur de la plante) sont-elles déchiquetées ?",
        "cultures": {"culture_mais"},
        "depend_de": None
    },
    {
        "fait": "sciure_excrements_cornet",
        "theme": "Feuilles",
        "texte": "Trouve-t-on dans le cornet des excréments ressemblant à de la sciure ?",
        "cultures": {"culture_mais"},
        "depend_de": None
    },
    {
        "fait": "coeur_mort",
        "theme": "Feuilles",
        "texte": "Les feuilles centrales sont-elles sèches et mortes alors que les autres sont vertes (cœur mort) ?",
        "cultures": {"culture_mais"},
        "depend_de": None
    },
    {
        "fait": "fumagine",
        "theme": "Feuilles",
        "texte": "Les feuilles sont-elles couvertes d’un dépôt noir comme de la suie (fumagine) ?",
        "cultures": {"culture_manioc", "culture_tomate"},
        "depend_de": None
    },
    {
        "fait": "fenetres_translucides_feuilles",
        "theme": "Feuilles",
        "texte": "Voit-on des plaques translucides (« fenêtres ») sur les feuilles ?",
        "cultures": {"culture_mais"},
        "depend_de": None
    },
    {
        "fait": "feuilles_enroulees_ternes",
        "theme": "Feuilles",
        "texte": "Les feuilles du haut s’enroulent-elles en paraissant ternes ?",
        "cultures": {"culture_mais"},
        "depend_de": None
    },
    # --- Taches et lésions sur les feuilles ---
    {
        "fait": "taches_feuilles",
        "theme": "Taches et lésions sur les feuilles",
        "texte": "Y a-t-il des taches ou des lésions sur les feuilles ?",
        "cultures": TOUTES,
        "depend_de": None
    },
    {
        "fait": "taches_sur_feuilles_anciennes",
        "theme": "Taches et lésions sur les feuilles",
        "texte": "Les taches apparaissent-elles d’abord sur les feuilles du bas (les plus anciennes) ?",
        "cultures": TOUTES,
        "depend_de": "taches_feuilles"
    },
    {
        "fait": "taches_halo_jaune",
        "theme": "Taches et lésions sur les feuilles",
        "texte": "Les taches sont-elles entourées d’un halo jaune ?",
        "cultures": {"culture_tomate", "culture_manioc"},
        "depend_de": "taches_feuilles"
    },
    {
        "fait": "taches_anneaux_concentriques",
        "theme": "Taches et lésions sur les feuilles",
        "texte": "Les taches brunes présentent-elles des anneaux concentriques (aspect de cible) ?",
        "cultures": {"culture_tomate"},
        "depend_de": "taches_feuilles"
    },
    {
        "fait": "taches_huileuses_vert_fonce",
        "theme": "Taches et lésions sur les feuilles",
        "texte": "Les taches sont-elles grandes, d’aspect huileux, vert foncé à brun ?",
        "cultures": {"culture_tomate"},
        "depend_de": "taches_feuilles"
    },
    {
        "fait": "feutrage_blanc_revers",
        "theme": "Taches et lésions sur les feuilles",
        "texte": "Par temps humide, voit-on un duvet blanc sous les feuilles, en bordure des taches ?",
        "cultures": {"culture_tomate"},
        "depend_de": "taches_feuilles"
    },
    {
        "fait": "taches_brunes_limitees_nervures",
        "theme": "Taches et lésions sur les feuilles",
        "texte": "Les taches sont-elles brunes, arrondies ou anguleuses, et limitées par les nervures ?",
        "cultures": {"culture_manioc"},
        "depend_de": "taches_feuilles"
    },
    {
        "fait": "lesions_allongees_cigare",
        "theme": "Taches et lésions sur les feuilles",
        "texte": "Les lésions sont-elles longues (2 à 15 cm), gris-vert à beige, en forme de cigare ?",
        "cultures": {"culture_mais"},
        "depend_de": "taches_feuilles"
    },
    {
        "fait": "lesions_rectangulaires_grises",
        "theme": "Taches et lésions sur les feuilles",
        "texte": "Les lésions sont-elles grises, étroites et rectangulaires, limitées par les nervures ?",
        "cultures": {"culture_mais"},
        "depend_de": "taches_feuilles"
    },
    {
        "fait": "pustules_rouille",
        "theme": "Taches et lésions sur les feuilles",
        "texte": "Voit-on de petites pustules brun-rouge (couleur rouille) sur les feuilles ?",
        "cultures": {"culture_mais"},
        "depend_de": "taches_feuilles"
    },
    {
        "fait": "poudre_orange_sur_doigts",
        "theme": "Taches et lésions sur les feuilles",
        "texte": "En frottant les pustules, une poudre orange-brun reste-t-elle sur les doigts ?",
        "cultures": {"culture_mais"},
        "depend_de": "pustules_rouille"
    },
    # --- Tiges et bourgeons ---
    {
        "fait": "trous_tiges_galeries",
        "theme": "Tiges et bourgeons",
        "texte": "Les tiges présentent-elles des trous ou, une fois fendues, des galeries remplies de déchets ?",
        "cultures": {"culture_mais"},
        "depend_de": None
    },
    {
        "fait": "lesions_brunes_tiges",
        "theme": "Tiges et bourgeons",
        "texte": "Les tiges présentent-elles de grandes lésions brunes ?",
        "cultures": {"culture_tomate"},
        "depend_de": None
    },
    {
        "fait": "chancres_tiges",
        "theme": "Tiges et bourgeons",
        "texte": "Les tiges vertes présentent-elles des chancres (plaies creusées, brunâtres) ?",
        "cultures": {"culture_manioc"},
        "depend_de": None
    },
    {
        "fait": "extremites_dessechees",
        "theme": "Tiges et bourgeons",
        "texte": "Les extrémités des tiges se dessèchent-elles (mort en descendant) ?",
        "cultures": {"culture_manioc"},
        "depend_de": None
    },
    {
        "fait": "tiges_ecorcees",
        "theme": "Tiges et bourgeons",
        "texte": "L’écorce des tiges est-elle rongée ?",
        "cultures": {"culture_manioc"},
        "depend_de": None
    },
    {
        "fait": "apex_reduit_chandelle",
        "theme": "Tiges et bourgeons",
        "texte": "Les bourgeons terminaux sont-ils réduits, avec très peu de feuilles (aspect de chandelle) ?",
        "cultures": {"culture_manioc"},
        "depend_de": None
    },
    {
        "fait": "apex_touffu",
        "theme": "Tiges et bourgeons",
        "texte": "Les extrémités des tiges sont-elles touffues, avec des entre-nœuds raccourcis (bouquet) ?",
        "cultures": {"culture_manioc"},
        "depend_de": None
    },
    {
        "fait": "entre_noeuds_courts",
        "theme": "Tiges et bourgeons",
        "texte": "La plante est-elle trapue, avec des entre-nœuds courts sur toute la tige ?",
        "cultures": {"culture_manioc"},
        "depend_de": None
    },
    {
        "fait": "exsudats_gomme",
        "theme": "Tiges et bourgeons",
        "texte": "De la gomme s’écoule-t-elle des pétioles ou des tiges ?",
        "cultures": {"culture_manioc"},
        "depend_de": None
    },
    # --- Racines ---
    {
        "fait": "galles_racines",
        "theme": "Racines",
        "texte": "En arrachant une plante, les racines portent-elles des renflements (galles, nodosités irrégulières) ?",
        "cultures": {"culture_tomate"},
        "depend_de": None
    },
    {
        "fait": "racines_pourries",
        "theme": "Racines",
        "texte": "Les racines ou tubercules sont-ils pourris ?",
        "cultures": {"culture_manioc"},
        "depend_de": None
    },
    {
        "fait": "odeur_nauseabonde_racines",
        "theme": "Racines",
        "texte": "Les racines pourries dégagent-elles une mauvaise odeur, avec un liquide qui suinte ?",
        "cultures": {"culture_manioc"},
        "depend_de": "racines_pourries"
    },
    {
        "fait": "mycelium_blanc_racines",
        "theme": "Racines",
        "texte": "Un feutrage blanc cotonneux couvre-t-il les racines ?",
        "cultures": {"culture_manioc"},
        "depend_de": None
    },
    {
        "fait": "tubercules_desseches",
        "theme": "Racines",
        "texte": "Les tubercules sont-ils desséchés, avec une odeur de pourriture ?",
        "cultures": {"culture_manioc"},
        "depend_de": None
    },
    # --- Fruits et épis ---
    {
        "fait": "epis_attaques",
        "theme": "Fruits et épis",
        "texte": "Les épis sont-ils rongés, avec des excréments visibles ?",
        "cultures": {"culture_mais"},
        "depend_de": None
    },
    {
        "fait": "pourriture_apicale_fruit",
        "theme": "Fruits et épis",
        "texte": "Les fruits présentent-ils une tache sombre, sèche et cuireuse à l’extrémité opposée au pédoncule ?",
        "cultures": {"culture_tomate"},
        "depend_de": None
    },
    {
        "fait": "fruits_perces_galeries",
        "theme": "Fruits et épis",
        "texte": "Les fruits sont-ils percés de trous ou de galeries ?",
        "cultures": {"culture_tomate"},
        "depend_de": None
    },
    {
        "fait": "fruits_taches_brunes_fermes",
        "theme": "Fruits et épis",
        "texte": "Les fruits portent-ils des taches brunes, fermes et marbrées ?",
        "cultures": {"culture_tomate"},
        "depend_de": None
    },
    {
        "fait": "fruits_eclates",
        "theme": "Fruits et épis",
        "texte": "Les fruits se fendent-ils ou éclatent-ils ?",
        "cultures": {"culture_tomate"},
        "depend_de": None
    },
    # --- Ravageurs observés ---
    {
        "fait": "aleurodes_presents",
        "theme": "Ravageurs observés",
        "texte": "Voit-on de petites mouches blanches qui s’envolent quand on secoue la plante (aleurodes) ?",
        "cultures": {"culture_manioc", "culture_tomate"},
        "depend_de": None
    },
    {
        "fait": "chenilles_presentes",
        "theme": "Ravageurs observés",
        "texte": "Voit-on des chenilles (larves) sur la plante ?",
        "cultures": TOUTES,
        "depend_de": None
    },
    {
        "fait": "criquets_presents",
        "theme": "Ravageurs observés",
        "texte": "Voit-on des criquets colorés (jaune, vert, noir) en groupes sur les plants ?",
        "cultures": {"culture_manioc"},
        "depend_de": None
    },
    {
        "fait": "cicadelles_presentes",
        "theme": "Ravageurs observés",
        "texte": "Voit-on de petits insectes sauteurs (cicadelles) sur les feuilles ?",
        "cultures": {"culture_mais"},
        "depend_de": None
    },
    {
        "fait": "amas_blancs_cotonneux",
        "theme": "Ravageurs observés",
        "texte": "Voit-on des amas blancs cotonneux (cochenilles) sur les bourgeons ou sous les feuilles ?",
        "cultures": {"culture_manioc"},
        "depend_de": None
    },
    {
        "fait": "chenille_y_inverse",
        "theme": "Ravageurs observés",
        "texte": "Les chenilles portent-elles un Y inversé clair sur la tête ?",
        "cultures": {"culture_mais"},
        "depend_de": "chenilles_presentes"
    },
]


# ==================================================
# 3. COHERENCE DES FAITS
# ==================================================

# Dans chaque groupe, un seul fait peut être vrai.
GROUPES_INCOMPATIBLES = [
    {"sol_engorge", "sol_sec"},
    {"sol_sec", "exces_eau_sol"},
    {"sol_engorge", "deficit_hydrique"},
    {"temperature_elevee", "temperature_fraiche"},
    {"pluies_frequentes", "temps_sec_prolonge"},
    {"saison_pluies", "saison_seche"},
    set(ZONES),
    {"fletrissement_persistant", "fletrissement_reprise_soir"},
    {"deficit_hydrique", "exces_eau_sol"},
    {"climat_chaud_humide", "climat_frais_humide"},
    {"sol_engorge", "fletrissement_thermique_passager"},
    {"exces_eau_sol", "fletrissement_thermique_passager"},
    {"non_sol_sec", "diag_mais_stress_hydrique"},
    {"non_sol_sec", "diag_tomate_stress_hydrique"},
    {"exces_eau_sol", "diag_mais_stress_hydrique"},
    {"exces_eau_sol", "diag_tomate_stress_hydrique"},
    {"absence_fertilisation", "forte_fumure_phosphatee"},
    {"absence_fertilisation", "fumure_azotee_excessive"},
    set(CULTURES),
]

# Combinaisons possibles mais rares : le système demande confirmation.
COMBINAISONS_INHABITUELLES = [
    {
        "faits": {"pluies_frequentes", "saison_seche"},
        "message": "Des pluies fréquentes en saison sèche sont inhabituelles."
    },
    {
        "faits": {"humidite_elevee", "temps_sec_prolonge", "temperature_elevee"},
        "message": "Un air très humide pendant une longue période chaude sans pluie est inhabituel."
    },
]


# ==================================================
# 4. SIGNIFICATION DES FAITS INTERMEDIAIRES
# ==================================================

LIBELLES = {
    "contexte_humide": "Contexte humide",
    "climat_frais_humide": "Climat frais et humide",
    "climat_chaud_humide": "Climat chaud et humide",
    "deficit_hydrique": "Déficit hydrique du sol",
    "exces_eau_sol": "Excès d’eau dans le sol",
    "alimentation_eau_irreguliere": "Alimentation en eau irrégulière",
    "fertilisation_insuffisante": "Fertilisation insuffisante",
    "fertilite_sol_faible": "Fertilité du sol faible",
    "risque_carence_nutritive": "Risque de carence nutritive",
    "vecteur_aleurode_present": "Vecteur aleurode présent",
    "forte_population_aleurodes": "Forte population d’aleurodes",
    "inoculum_present_parcelle": "Inoculum de champignons présent sur la parcelle",
    "degats_chenilles_foliaires": "Dégâts de chenilles sur le feuillage",
    "attaque_cornet": "Attaque du cornet du maïs",
    "attaque_foreur_tige": "Attaque d’un foreur dans la tige",
    "fletrissement_persistant": "Flétrissement persistant",
    "fletrissement_sol_humide": "Flétrissement non expliqué par la sécheresse",
    "stress_hydrique_deficit_probable": "Stress hydrique par déficit probable",
    "fletrissement_thermique_passager": "Flétrissement passager dû à la chaleur",
    "chlorose_type_azote": "Chlorose de type azote (en V)",
    "chlorose_type_magnesium": "Chlorose internervaire des feuilles anciennes",
    "lesion_type_alternaria": "Lésions en cible avec halo jaune",
    "lesion_type_mildiou": "Lésions huileuses avec duvet blanc",
    "syndrome_enroulement_jaune": "Syndrome d’enroulement jaune des feuilles",
    "syndrome_mosaique": "Syndrome de mosaïque",
    "lesion_type_cercospora_manioc": "Taches brunes à halo jaune limitées par les nervures",
    "contexte_zone_seche": "Zone soudano-sahélienne en saison sèche",
    "zone_aire_zonocerus": "Zone de forêt humide ou de savane, aire du criquet puant",
    "probleme_identifie": "Au moins un problème a été identifié",
    "stress_hydrique_possible": "Stress hydrique possible, à confirmer",
    "climat_chaud_sec": "Climat chaud et sec",
    "suspicion_bacterienne": "Maladie bactérienne suspectée, hors des cinq catégories du sujet",
    "risque_propagation_eleve": "Conditions favorables à l’extension du problème",
}


# ==================================================
# 5. DIAGNOSTICS
# ==================================================

# Le numéro sert à construire les règles RCxx (catégorie) et RRxx (recommandation).

DIAGNOSTICS = {
    "diag_mais_chenille_legionnaire": {
        "numero": "01",
        "nom": "Chenille légionnaire d’automne",
        "categorie": "categorie_ravageur",
        "cause": "Larves du papillon Spodoptera frugiperda.",
        "recommandations": [
            "Inspecter le cornet d’au moins 50 plants en parcours en W, une fois par semaine dès la levée",
            "Écraser ou ramasser à la main les masses d’œufs et les jeunes chenilles",
            "Préserver les ennemis naturels (diversité végétale autour du champ)",
            "N’intervenir avec un biopesticide (Bt, neem) ou un insecticide homologué qu’au-delà du seuil d’attaque conseillé localement",
            "Associer d’autres cultures au maïs",
        ],
        "source": "D3, S01, S02, S47, S48"
    },
    "diag_mais_foreur_tiges": {
        "numero": "02",
        "nom": "Foreur des tiges du maïs",
        "categorie": "categorie_ravageur",
        "cause": "Larves de Busseola fusca dans la tige.",
        "recommandations": [
            "Détruire ou broyer les tiges et résidus après la récolte (les larves y survivent)",
            "Arracher et détruire les plants à cœur mort",
            "Envisager le système push-pull (desmodium entre les rangs, herbe à éléphant en bordure)",
        ],
        "source": "S03, S04"
    },
    "diag_mais_helminthosporiose": {
        "numero": "03",
        "nom": "Helminthosporiose du maïs (brûlure du nord)",
        "categorie": "categorie_maladie_fongique",
        "cause": "Champignon Exserohilum turcicum, conservé dans les résidus de maïs.",
        "recommandations": [
            "Semer des variétés tolérantes ou résistantes",
            "Pratiquer la rotation avec une culture non graminée et enfouir les résidus",
            "Un traitement fongicide ne se justifie que sur maïs de forte valeur, sur conseil technique",
        ],
        "source": "D3, S05, S07, S08, S50, S51, S52"
    },
    "diag_mais_cercosporiose": {
        "numero": "04",
        "nom": "Cercosporiose du maïs (taches grises)",
        "categorie": "categorie_maladie_fongique",
        "cause": "Champignon Cercospora zeae-maydis.",
        "recommandations": [
            "Rotation des cultures et gestion des résidus",
            "Utiliser des variétés tolérantes",
        ],
        "source": "S05, S06"
    },
    "diag_mais_rouille": {
        "numero": "05",
        "nom": "Rouille commune du maïs",
        "categorie": "categorie_maladie_fongique",
        "cause": "Champignon Puccinia sorghi.",
        "recommandations": [
            "Utiliser des variétés résistantes",
            "Surveiller l’évolution : un fongicide n’est utile que si l’attaque est précoce et sévère",
        ],
        "source": "S06, S07, S08"
    },
    "diag_mais_striure": {
        "numero": "06",
        "nom": "Striure du maïs",
        "categorie": "categorie_maladie_virale",
        "cause": "Maize streak virus, transmis par les cicadelles Cicadulina.",
        "recommandations": [
            "Semer des variétés résistantes à la striure",
            "Éviter les semis tardifs à proximité de champs déjà infectés",
            "Arracher les plants très atteints en début de cycle",
            "Semer tôt et garder une bande de sol nu autour de la parcelle",
        ],
        "source": "D3, S09, S49"
    },
    "diag_mais_carence_azote": {
        "numero": "07",
        "nom": "Carence en azote (maïs)",
        "categorie": "categorie_carence",
        "cause": "Azote insuffisant dans la zone racinaire.",
        "recommandations": [
            "Apporter de l’azote (urée ou NPK) en couverture, fractionné",
            "En correction rapide : pulvérisation foliaire d’urée à 1 % (10 g/L), deux fois à 15 jours d’intervalle",
            "Confirmer si possible par une analyse et éviter l’excès d’azote",
            "Enrichir la parcelle avec du compost mûr",
        ],
        "source": "D3, S10, S12, S13, S54, S55"
    },
    "diag_mais_carence_phosphore": {
        "numero": "08",
        "nom": "Carence en phosphore (maïs)",
        "categorie": "categorie_carence",
        "cause": "Phosphore insuffisant.",
        "recommandations": [
            "Apporter un engrais phosphaté au semis, localisé près de la ligne",
            "Confirmer par une analyse de sol",
        ],
        "source": "S10, S53, S54, S56"
    },
    "diag_mais_carence_potassium": {
        "numero": "09",
        "nom": "Carence en potassium (maïs)",
        "categorie": "categorie_carence",
        "cause": "Potassium insuffisant ou mal absorbé.",
        "recommandations": [
            "Apporter un engrais potassique (chlorure ou sulfate de potassium, NPK riche en K)",
            "Confirmer par une analyse de sol ou de feuilles",
        ],
        "source": "S10, S11, S53, S54, S56"
    },
    "diag_mais_carence_zinc": {
        "numero": "10",
        "nom": "Carence en zinc (maïs)",
        "categorie": "categorie_carence",
        "cause": "Zinc insuffisant, parfois bloqué par l’excès de phosphore.",
        "recommandations": [
            "Apporter du sulfate de zinc (sol ou pulvérisation foliaire)",
            "Éviter les apports excessifs de phosphore",
        ],
        "source": "S14"
    },
    "diag_mais_stress_hydrique": {
        "numero": "11",
        "nom": "Stress hydrique par déficit d’eau (maïs)",
        "categorie": "categorie_stress_hydrique",
        "cause": "Eau insuffisante dans le sol.",
        "recommandations": [
            "Irriguer profondément si possible",
            "Pailler pour limiter l’évaporation",
            "Adapter la date de semis au calendrier des pluies",
        ],
        "source": "S44, S45, S53, S62, S66"
    },
    "diag_manioc_mosaique": {
        "numero": "12",
        "nom": "Mosaïque africaine du manioc",
        "categorie": "categorie_maladie_virale",
        "cause": "Virus transmis par les boutures et par l’aleurode Bemisia tabaci.",
        "recommandations": [
            "Planter uniquement des boutures saines issues de plants sans symptômes",
            "Arracher et détruire les plants malades dès les premières semaines (épuration)",
            "Utiliser des variétés résistantes à la mosaïque",
            "Brûler les pieds fortement atteints et ne pas replanter près d’une parcelle atteinte",
        ],
        "source": "D3, S15, S16, S57"
    },
    "diag_manioc_acarien_vert": {
        "numero": "13",
        "nom": "Acarien vert du manioc",
        "categorie": "categorie_ravageur",
        "cause": "Acarien Mononychellus tanajoa, qui pique les jeunes feuilles.",
        "recommandations": [
            "Favoriser la lutte biologique (acariens prédateurs Typhlodromalus aripo)",
            "Utiliser des variétés tolérantes",
            "La lutte chimique n’est pas recommandée",
            "Ne pas prélever de boutures dans un champ infesté",
        ],
        "source": "S18, S19, S57"
    },
    "diag_manioc_cochenille": {
        "numero": "14",
        "nom": "Cochenille farineuse du manioc",
        "categorie": "categorie_ravageur",
        "cause": "Insecte piqueur-suceur Phenacoccus manihoti.",
        "recommandations": [
            "Préserver les ennemis naturels (coccinelles, parasitoïde Apoanagyrus lopezi) en évitant les insecticides",
            "Utiliser des boutures saines, sans cochenilles",
            "Planter en début de saison des pluies et traiter les boutures avant plantation (trempage à l’eau chaude)",
        ],
        "source": "D3, S20, S22, S57"
    },
    "diag_manioc_criquet_puant": {
        "numero": "15",
        "nom": "Criquet puant",
        "categorie": "categorie_ravageur",
        "cause": "Criquet Zonocerus variegatus.",
        "recommandations": [
            "Repérer et détruire les sites de ponte et les rassemblements de jeunes larves hors du champ",
            "Gérer l’habitat autour du champ plutôt que pulvériser : les insecticides tuent aussi l’ennemi naturel de la cochenille",
        ],
        "source": "S20, S22, S23"
    },
    "diag_manioc_anthracnose": {
        "numero": "16",
        "nom": "Anthracnose du manioc",
        "categorie": "categorie_maladie_fongique",
        "cause": "Champignon Colletotrichum gloeosporioides f. sp. manihotis (= Glomerella cingulata).",
        "recommandations": [
            "Ne pas prélever de boutures sur des tiges portant des chancres",
            "Couper et brûler les parties atteintes",
            "Utiliser des variétés tolérantes",
            "Espacer les plants et détruire ou enfouir les débris",
        ],
        "source": "S21, S57"
    },
    "diag_manioc_cercosporiose": {
        "numero": "17",
        "nom": "Cercosporiose brune du manioc",
        "categorie": "categorie_maladie_fongique",
        "cause": "Champignon Passalora henningsii.",
        "recommandations": [
            "Utiliser des variétés tolérantes",
            "Associer le manioc à d’autres cultures plutôt qu’en culture pure",
            "Ramasser et détruire les feuilles malades tombées",
        ],
        "source": "S24"
    },
    "diag_manioc_pourriture_racines": {
        "numero": "18",
        "nom": "Pourriture des racines du manioc",
        "categorie": "categorie_maladie_fongique",
        "cause": "Phytophthora, Fusarium et autres champignons du sol, favorisés par l’asphyxie des racines.",
        "recommandations": [
            "Éviter les parcelles mal drainées ou ayant déjà eu des pourritures ; planter sur billons",
            "Utiliser des boutures saines et détruire les débris de plants malades",
            "Récolter à temps et pratiquer la rotation avec céréales ou légumineuses",
        ],
        "source": "D3, S25, S26"
    },
    "diag_manioc_exces_eau": {
        "numero": "19",
        "nom": "Stress hydrique par excès d’eau (manioc)",
        "categorie": "categorie_stress_hydrique",
        "cause": "Racines privées d’oxygène.",
        "recommandations": [
            "Drainer la parcelle et planter sur billons ou buttes",
            "Éviter les bas-fonds inondables",
        ],
        "source": "S25, S45, S67"
    },
    "diag_manioc_aleurodes": {
        "numero": "20",
        "nom": "Pullulation d’aleurodes sur manioc",
        "categorie": "categorie_ravageur",
        "cause": "Aleurode Bemisia tabaci.",
        "recommandations": [
            "Surveiller les bordures de champ",
            "Arracher les plants porteurs de symptômes viraux",
            "Utiliser des variétés tolérantes",
        ],
        "source": "S17"
    },
    "diag_tomate_alternariose": {
        "numero": "21",
        "nom": "Alternariose de la tomate (brûlure précoce)",
        "categorie": "categorie_maladie_fongique",
        "cause": "Champignon Alternaria linariae (= A. solani).",
        "recommandations": [
            "Retirer et détruire les feuilles basses atteintes",
            "Pailler le sol et arroser au pied, sans mouiller le feuillage",
            "Rotation de 2 à 3 ans hors solanacées ; fongicide homologué si nécessaire",
            "Espacer les plants",
        ],
        "source": "S27, S28, S60"
    },
    "diag_tomate_mildiou": {
        "numero": "22",
        "nom": "Mildiou de la tomate",
        "categorie": "categorie_maladie_fongique",
        "cause": "Oomycète Phytophthora infestans, propagé par l’eau et le vent.",
        "recommandations": [
            "Arracher et détruire immédiatement les plants très atteints (ne pas composter)",
            "Protéger les plants sains avec un fongicide homologué contre le mildiou",
            "Aérer la culture et ne pas mouiller le feuillage",
            "Fongicide cuprique homologué (bouillie bordelaise) possible, sur conseil technique",
            "Arroser au pied et espacer les plants",
        ],
        "source": "D3, S29, S60, S61"
    },
    "diag_tomate_fusariose": {
        "numero": "23",
        "nom": "Fusariose vasculaire de la tomate",
        "categorie": "categorie_maladie_fongique",
        "cause": "Champignon du sol Fusarium oxysporum f. sp. lycopersici.",
        "recommandations": [
            "Arracher et détruire les plants atteints",
            "Utiliser des variétés résistantes (mention F ou VF)",
            "Ne pas replanter de tomate sur la parcelle ; faire confirmer par un laboratoire (le flétrissement bactérien donne aussi des vaisseaux bruns)",
            "Corriger le pH du sol entre 6,5 et 7",
            "Aucun traitement chimique n’est efficace",
        ],
        "source": "S30, S31, S60"
    },
    "diag_tomate_tylcv": {
        "numero": "24",
        "nom": "Maladie des feuilles jaunes en cuillère (TYLCV)",
        "categorie": "categorie_maladie_virale",
        "cause": "Tomato yellow leaf curl virus, transmis par Bemisia tabaci.",
        "recommandations": [
            "Utiliser des plants sains et des variétés résistantes au TYLCV",
            "Ne pas installer une nouvelle culture à côté d’un vieux champ de tomates",
            "Arracher les plants infectés et lutter contre les aleurodes",
            "Protéger les pépinières avec des filets anti-insectes",
            "Ensacher les plants arrachés et désherber",
        ],
        "source": "D3, S32, S33, S60, S63"
    },
    "diag_tomate_tuta": {
        "numero": "25",
        "nom": "Mineuse de la tomate (Tuta absoluta)",
        "categorie": "categorie_ravageur",
        "cause": "Larves du papillon Tuta absoluta.",
        "recommandations": [
            "Retirer et détruire les feuilles et fruits minés",
            "Piéger les papillons avec des pièges à phéromone",
            "Détruire les résidus de culture et éviter les plants contaminés",
            "Faire une rotation et alterner les modes d’action",
            "Bacillus thuringiensis possible, produit homologué",
        ],
        "source": "D3, S34, S35, S64"
    },
    "diag_tomate_nematodes": {
        "numero": "26",
        "nom": "Nématodes à galles",
        "categorie": "categorie_ravageur",
        "cause": "Vers microscopiques Meloidogyne spp.",
        "recommandations": [
            "Utiliser des plants indemnes de nématodes et des variétés résistantes (mention N)",
            "Solariser le sol et enfouir des engrais verts de crucifères",
            "Faire une rotation avec des cultures non hôtes",
        ],
        "source": "S36, S37, S38"
    },
    "diag_tomate_aleurodes": {
        "numero": "27",
        "nom": "Pullulation d’aleurodes sur tomate",
        "categorie": "categorie_ravageur",
        "cause": "Aleurode Bemisia tabaci.",
        "recommandations": [
            "Utiliser des paillages réfléchissants",
            "Éliminer les vieux plants et les adventices hôtes",
        ],
        "source": "S33"
    },
    "diag_tomate_pourriture_apicale": {
        "numero": "28",
        "nom": "Pourriture apicale (cul noir) de la tomate",
        "categorie": "categorie_carence",
        "cause": "Calcium insuffisant dans le fruit, souvent à cause d’une alimentation en eau irrégulière.",
        "recommandations": [
            "Arroser régulièrement et en profondeur ; pailler",
            "Faire analyser le sol et chauler si le pH est trop bas",
            "Éviter les excès d’engrais azoté",
            "Retirer les fruits atteints",
        ],
        "source": "D3, S31, S39, S60, S62, S65"
    },
    "diag_tomate_carence_magnesium": {
        "numero": "29",
        "nom": "Carence en magnésium (tomate)",
        "categorie": "categorie_carence",
        "cause": "Magnésium insuffisant.",
        "recommandations": [
            "Apporter un engrais contenant du magnésium ou du sulfate de magnésium (sel d’Epsom)",
            "Tester une pulvérisation de sulfate de magnésium et observer le reverdissement ; confirmer par une analyse foliaire",
        ],
        "source": "S40, S41, S62"
    },
    "diag_tomate_stress_hydrique": {
        "numero": "30",
        "nom": "Stress hydrique par déficit d’eau (tomate)",
        "categorie": "categorie_stress_hydrique",
        "cause": "Eau insuffisante dans le sol.",
        "recommandations": [
            "Arroser en profondeur au moins une fois par semaine par temps chaud et sec",
            "Pailler (5 à 8 cm) pour garder l’humidité du sol",
        ],
        "source": "S44, S45, S62, S66"
    },
    "diag_tomate_eclatement_fruits": {
        "numero": "31",
        "nom": "Éclatement des fruits de tomate",
        "categorie": "categorie_stress_hydrique",
        "cause": "Trouble physiologique dû à des variations brusques d’eau.",
        "recommandations": [
            "Régulariser l’arrosage",
            "Éviter les arrosages excessifs après une période sèche",
        ],
        "source": "S31, S62"
    },
    "diag_mais_exces_eau": {
        "numero": "32",
        "nom": "Stress hydrique par excès d’eau (maïs)",
        "categorie": "categorie_stress_hydrique",
        "cause": "Racines privées d’oxygène dans un sol saturé.",
        "recommandations": [
            "Évacuer l’eau stagnante",
            "Améliorer le drainage de la parcelle",
        ],
        "source": "S53, S62, S66, S67"
    },
    "diag_manioc_pourriture_seche": {
        "numero": "33",
        "nom": "Pourriture sèche des racines du manioc",
        "categorie": "categorie_maladie_fongique",
        "cause": "Champignon Rigidoporus lignosus, qui survit sur les racines d’arbres.",
        "recommandations": [
            "Délimiter le foyer, retirer et brûler les résidus infectés",
            "Faire une rotation avec des céréales",
        ],
        "source": "S57"
    },
    "diag_manioc_carence_potassium": {
        "numero": "34",
        "nom": "Carence en potassium (manioc)",
        "categorie": "categorie_carence",
        "cause": "Potassium insuffisant dans le sol.",
        "recommandations": [
            "Confirmer par une analyse de sol ou de feuilles",
            "Apporter du potassium à la dose conseillée localement",
        ],
        "source": "S58, S59"
    },
    "diag_manioc_carence_magnesium": {
        "numero": "35",
        "nom": "Carence en magnésium (manioc)",
        "categorie": "categorie_carence",
        "cause": "Magnésium insuffisant dans le sol.",
        "recommandations": [
            "Confirmer par une analyse de sol ou de feuilles",
            "Apporter du magnésium à la dose conseillée localement",
        ],
        "source": "S58"
    },
    "diag_manioc_stress_hydrique": {
        "numero": "36",
        "nom": "Stress hydrique par déficit d’eau (manioc)",
        "categorie": "categorie_stress_hydrique",
        "cause": "Eau insuffisante dans le sol. Le manioc y est très tolérant.",
        "recommandations": [
            "Pailler le sol autour des pieds",
            "Arroser en cas de sécheresse critique",
            "Choisir des variétés tolérantes",
            "Vérifier qu’une carence en potassium, d’aspect proche, n’est pas en cause",
        ],
        "source": "D3, S58, S59, S62"
    },
    "diag_tomate_exces_eau": {
        "numero": "37",
        "nom": "Stress hydrique par excès d’eau (tomate)",
        "categorie": "categorie_stress_hydrique",
        "cause": "Racines privées d’oxygène dans un sol saturé.",
        "recommandations": [
            "Suspendre l’arrosage",
            "Améliorer le drainage et préférer un sol bien drainé",
        ],
        "source": "S62, S66"
    },
}


# ==================================================
# 6. TEXTES DES RECOMMANDATIONS
# ==================================================

# Conseils généraux, puis conseils propres à chaque diagnostic.

RECOMMANDATIONS = {
    "reco_zone_seche": ["Zone soudano-sahélienne en saison sèche : prévoir une irrigation d’appoint, pailler, semer avec les premières pluies et choisir des variétés tolérantes à la sécheresse recommandées localement."],
    "reco_confirmation_locale": ["Faire confirmer le diagnostic par la délégation d’arrondissement de l’agriculture (MINADER) ou par le centre de recherche IRAD de votre zone, et n’utiliser que des produits homologués au Cameroun."],
    "reco_virus_general": ["Maladie virale : aucun traitement ne guérit une plante virosée. Arracher et détruire les plants atteints, utiliser du matériel de plantation sain et des variétés résistantes."],
    "reco_lutte_aleurodes": ["Réduire les aleurodes vecteurs : éliminer les plants malades et les vieux plants, surveiller les bordures, utiliser des variétés tolérantes."],
    "reco_materiel_sain": ["Ne plus prélever de boutures dans ce champ : se procurer des boutures certifiées ou issues de plants sans symptômes."],
    "reco_aerer_feuillage": ["Limiter l’humidité du feuillage : espacer les plants, arroser au pied, retirer les feuilles atteintes."],
    "reco_rotation_residus": ["Rompre le cycle du champignon : rotation avec une culture d’une autre famille et enfouissement ou destruction des résidus."],
    "reco_analyse_sol": ["Faire analyser le sol pour ajuster la fumure et le pH."],
    "reco_plan_fertilisation": ["Établir un plan de fertilisation (fumure organique et minérale) adapté à la culture."],
    "reco_irrigation_paillage": ["Apporter de l’eau en profondeur et pailler le sol pour limiter l’évaporation."],
    "reco_drainage_billons": ["Améliorer le drainage : rigoles, billons ou buttes ; éviter les bas-fonds inondables."],
    "reco_surveillance_ravageurs": ["Inspecter les plants au moins une fois par semaine et préserver les ennemis naturels (éviter les insecticides à large spectre)."],
    "reco_alerte_mildiou": ["URGENT : le temps frais et humide favorise une propagation très rapide du mildiou. Intervenir sans attendre sur toute la parcelle."],
    "reco_securite_pesticides": ["En cas de traitement : utiliser uniquement un produit homologué pour la culture, respecter la dose et le délai avant récolte, porter des protections."],
    "reco_fletrissement_passager": ["Flétrissement aux heures chaudes avec reprise le soir et sol humide : c’est une réaction normale à la chaleur. Ne pas arroser davantage ; surveiller et pailler."],
    "reco_surveillance_rapprochee": ["Inspecter les plants au moins une fois par semaine et isoler rapidement les nouveaux foyers."],
    "reco_semis_precoce": ["À la prochaine campagne, semer tôt et de façon groupée."],
    "reco_extirper_souches": ["Déterrer et brûler les racines d’arbres restées dans la parcelle."],
    "reco_regulariser_arrosage": ["Arroser à intervalles réguliers et pailler pour garder une humidité uniforme."],
    "reco_consulter_technicien": ["Faire examiner la plante par un technicien agricole : une maladie bactérienne est possible et sort du champ du système."],
}

for diagnostic, fiche in DIAGNOSTICS.items():
    RECOMMANDATIONS[diagnostic.replace("diag_", "reco_")] = fiche["recommandations"]


# ==================================================
# 7. REGLES DE PRODUCTION
# ==================================================

REGLES_ALERTES = [
    {
        "id": "RB01",
        "conditions": {"culture_manioc", "taches_brunes_limitees_nervures", "exsudats_gomme"},
        "conclusion": "suspicion_bacterienne",
        "priorite": 95,
        "description": "Taches anguleuses et gomme : signes de la bactériose du manioc.",
        "source": "S57"
    },
    {
        "id": "RB02",
        "conditions": {"culture_tomate", "fletrissement_rapide_feuilles_vertes"},
        "conclusion": "suspicion_bacterienne",
        "priorite": 95,
        "description": "Flétrissement brusque, feuilles vertes : signe du flétrissement bactérien.",
        "source": "S60"
    },
    {
        "id": "RB03",
        "conditions": {"suspicion_bacterienne"},
        "conclusion": "reco_consulter_technicien",
        "priorite": 95,
        "description": "Problème hors des cinq catégories : orienter vers un technicien.",
        "source": "S57, S60"
    },
]

REGLES_INTERMEDIAIRES = [
    {
        "id": "RI01",
        "conditions": {"pluies_frequentes"},
        "conclusion": "contexte_humide",
        "priorite": 95,
        "description": "Des pluies fréquentes créent un contexte humide.",
        "source": "S05, S28"
    },
    {
        "id": "RI02",
        "conditions": {"humidite_elevee"},
        "conclusion": "contexte_humide",
        "priorite": 95,
        "description": "Une forte humidité de l’air (brouillard, rosée) crée un contexte humide.",
        "source": "S06, S27"
    },
    {
        "id": "RI03",
        "conditions": {"contexte_humide", "temperature_fraiche"},
        "conclusion": "climat_frais_humide",
        "priorite": 90,
        "description": "Humidité et températures fraîches : climat frais et humide.",
        "source": "S29"
    },
    {
        "id": "RI04",
        "conditions": {"contexte_humide", "temperature_elevee"},
        "conclusion": "climat_chaud_humide",
        "priorite": 90,
        "description": "Humidité et fortes températures : climat chaud et humide.",
        "source": "S05"
    },
    {
        "id": "RI05",
        "conditions": {"sol_sec", "temps_sec_prolonge"},
        "conclusion": "deficit_hydrique",
        "priorite": 95,
        "description": "Longue période sans pluie et sol sec en profondeur : déficit hydrique.",
        "source": "S44"
    },
    {
        "id": "RI06",
        "conditions": {"saison_seche", "sol_sec"},
        "conclusion": "deficit_hydrique",
        "priorite": 95,
        "description": "Saison sèche et sol sec en profondeur : déficit hydrique.",
        "source": "S44"
    },
    {
        "id": "RI07",
        "conditions": {"drainage_insuffisant", "sol_engorge"},
        "conclusion": "exces_eau_sol",
        "priorite": 95,
        "description": "Sol gorgé d’eau sur une parcelle mal drainée : excès d’eau.",
        "source": "S25, S45"
    },
    {
        "id": "RI08",
        "conditions": {"pluies_frequentes", "sol_engorge"},
        "conclusion": "exces_eau_sol",
        "priorite": 95,
        "description": "Sol gorgé d’eau en période de pluies fréquentes : excès d’eau.",
        "source": "S45"
    },
    {
        "id": "RI09",
        "conditions": {"arrosage_irregulier"},
        "conclusion": "alimentation_eau_irreguliere",
        "priorite": 95,
        "description": "Un arrosage irrégulier entraîne une alimentation en eau irrégulière.",
        "source": "S39"
    },
    {
        "id": "RI10",
        "conditions": {"absence_fertilisation"},
        "conclusion": "fertilisation_insuffisante",
        "priorite": 90,
        "description": "Aucun apport d’engrais ni de fumure : fertilisation insuffisante.",
        "source": "S10"
    },
    {
        "id": "RI11",
        "conditions": {"monoculture_repetee", "sol_sableux_pauvre"},
        "conclusion": "fertilite_sol_faible",
        "priorite": 90,
        "description": "Sol sableux pauvre cultivé en continu : fertilité faible.",
        "source": "S11"
    },
    {
        "id": "RI12",
        "conditions": {"fertilisation_insuffisante"},
        "conclusion": "risque_carence_nutritive",
        "priorite": 85,
        "description": "Une fertilisation insuffisante expose à des carences.",
        "source": "S10"
    },
    {
        "id": "RI13",
        "conditions": {"fertilite_sol_faible"},
        "conclusion": "risque_carence_nutritive",
        "priorite": 85,
        "description": "Un sol peu fertile expose à des carences.",
        "source": "S11"
    },
    {
        "id": "RI14",
        "conditions": {"aleurodes_presents"},
        "conclusion": "vecteur_aleurode_present",
        "priorite": 90,
        "description": "Les aleurodes (Bemisia tabaci) sont vecteurs des virus du manioc et de la tomate.",
        "source": "S16, S33"
    },
    {
        "id": "RI15",
        "conditions": {"aleurodes_presents", "fumagine"},
        "conclusion": "forte_population_aleurodes",
        "priorite": 88,
        "description": "Aleurodes accompagnés de fumagine : population élevée.",
        "source": "S17"
    },
    {
        "id": "RI16",
        "conditions": {"monoculture_repetee", "residus_culture_laisses"},
        "conclusion": "inoculum_present_parcelle",
        "priorite": 88,
        "description": "Culture répétée avec résidus laissés : champignons conservés sur la parcelle.",
        "source": "S06, S08"
    },
    {
        "id": "RI17",
        "conditions": {"chenilles_presentes", "perforations_feuilles"},
        "conclusion": "degats_chenilles_foliaires",
        "priorite": 90,
        "description": "Feuilles trouées en présence de chenilles : dégâts de chenilles.",
        "source": "S02"
    },
    {
        "id": "RI18",
        "conditions": {"feuilles_dechiquetees_cornet", "sciure_excrements_cornet"},
        "conclusion": "attaque_cornet",
        "priorite": 90,
        "description": "Cornet déchiqueté avec excréments en sciure : attaque du cornet.",
        "source": "S01, S02"
    },
    {
        "id": "RI19",
        "conditions": {"trous_tiges_galeries"},
        "conclusion": "attaque_foreur_tige",
        "priorite": 90,
        "description": "Trous et galeries dans la tige : attaque d’un foreur.",
        "source": "S04"
    },
    {
        "id": "RI20",
        "conditions": {"fletrissement_plante", "non_fletrissement_reprise_soir"},
        "conclusion": "fletrissement_persistant",
        "priorite": 90,
        "description": "Un flétrissement qui ne se résorbe pas le soir est persistant.",
        "source": "S44"
    },
    {
        "id": "RI21",
        "conditions": {"fletrissement_persistant", "non_sol_sec"},
        "conclusion": "fletrissement_sol_humide",
        "priorite": 88,
        "description": "Flétrissement persistant alors que le sol n’est pas sec : cause autre que la sécheresse.",
        "source": "S30, S45"
    },
    {
        "id": "RI22",
        "conditions": {"deficit_hydrique", "fletrissement_persistant"},
        "conclusion": "stress_hydrique_deficit_probable",
        "priorite": 85,
        "description": "Déficit hydrique et flétrissement persistant : stress hydrique probable.",
        "source": "S44"
    },
    {
        "id": "RI23",
        "conditions": {"deficit_hydrique", "fletrissement_plante", "jaunissement_feuilles_anciennes"},
        "conclusion": "stress_hydrique_deficit_probable",
        "priorite": 83,
        "description": "Déficit hydrique, flétrissement et feuilles du bas qui jaunissent : stress hydrique probable.",
        "source": "S44"
    },
    {
        "id": "RI24",
        "conditions": {"fletrissement_reprise_soir", "non_sol_sec", "temperature_elevee"},
        "conclusion": "fletrissement_thermique_passager",
        "priorite": 85,
        "description": "Flétrissement aux heures chaudes, reprise le soir, sol humide : réaction passagère à la chaleur.",
        "source": "S44"
    },
    {
        "id": "RI25",
        "conditions": {"jaunissement_en_v_pointe", "jaunissement_feuilles_anciennes"},
        "conclusion": "chlorose_type_azote",
        "priorite": 90,
        "description": "Jaunissement en V des feuilles anciennes : chlorose typique de l’azote.",
        "source": "S10, S12"
    },
    {
        "id": "RI26",
        "conditions": {"chlorose_internervaire", "jaunissement_feuilles_anciennes"},
        "conclusion": "chlorose_type_magnesium",
        "priorite": 90,
        "description": "Jaunissement internervaire des feuilles anciennes : chlorose typique du magnésium.",
        "source": "S40, S46"
    },
    {
        "id": "RI27",
        "conditions": {"taches_anneaux_concentriques", "taches_halo_jaune"},
        "conclusion": "lesion_type_alternaria",
        "priorite": 90,
        "description": "Taches en cible entourées d’un halo jaune.",
        "source": "S27, S28"
    },
    {
        "id": "RI28",
        "conditions": {"feutrage_blanc_revers", "taches_huileuses_vert_fonce"},
        "conclusion": "lesion_type_mildiou",
        "priorite": 90,
        "description": "Taches huileuses avec duvet blanc au revers par temps humide.",
        "source": "S29"
    },
    {
        "id": "RI29",
        "conditions": {"bords_jaunes_jeunes_feuilles", "feuilles_enroulees_vers_haut"},
        "conclusion": "syndrome_enroulement_jaune",
        "priorite": 90,
        "description": "Feuilles enroulées vers le haut à bords jaunes.",
        "source": "S32, S33"
    },
    {
        "id": "RI30",
        "conditions": {"feuilles_deformees", "mosaique_jaune_vert"},
        "conclusion": "syndrome_mosaique",
        "priorite": 90,
        "description": "Mosaïque jaune-vert avec déformation des feuilles.",
        "source": "S15"
    },
    {
        "id": "RI31",
        "conditions": {"taches_brunes_limitees_nervures", "taches_halo_jaune"},
        "conclusion": "lesion_type_cercospora_manioc",
        "priorite": 90,
        "description": "Taches brunes limitées par les nervures, à halo jaune.",
        "source": "S24"
    },
    {
        "id": "RI32",
        "conditions": {"sol_sec", "fletrissement_plante"},
        "conclusion": "stress_hydrique_possible",
        "priorite": 84,
        "description": "Sol sec et plante flétrie : stress hydrique possible (exemple du sujet).",
        "source": "S62, S66"
    },
    {
        "id": "RI33",
        "conditions": {"perforations_feuilles", "sciure_excrements_cornet"},
        "conclusion": "attaque_cornet",
        "priorite": 88,
        "description": "Feuilles trouées et déjections en sciure : attaque du cornet.",
        "source": "S47"
    },
    {
        "id": "RI34",
        "conditions": {"sol_sec", "feuilles_enroulees_ternes"},
        "conclusion": "stress_hydrique_possible",
        "priorite": 84,
        "description": "Feuilles enroulées et ternes sur sol sec : stress hydrique possible.",
        "source": "S53"
    },
    {
        "id": "RI35",
        "conditions": {"temperature_elevee", "temps_sec_prolonge"},
        "conclusion": "climat_chaud_sec",
        "priorite": 90,
        "description": "Forte chaleur sans pluie : climat chaud et sec.",
        "source": "D3"
    },
    {
        "id": "RI36",
        "conditions": {"sol_pauvre"},
        "conclusion": "fertilite_sol_faible",
        "priorite": 90,
        "description": "Sol pauvre ou épuisé : fertilité faible.",
        "source": "D3, S56"
    },
]

REGLES_MAIS = [
    {
        "id": "RH01",
        "conditions": {"attaque_cornet", "culture_mais"},
        "conclusion": "hyp_mais_chenille_legionnaire",
        "priorite": 80,
        "description": "Maïs au cornet déchiqueté avec excréments : chenille légionnaire suspectée.",
        "source": "S01, S02"
    },
    {
        "id": "RH02",
        "conditions": {"chenilles_presentes", "culture_mais", "epis_attaques"},
        "conclusion": "hyp_mais_chenille_legionnaire",
        "priorite": 80,
        "description": "Épis rongés en présence de chenilles : chenille légionnaire suspectée.",
        "source": "S02"
    },
    {
        "id": "RH03",
        "conditions": {"coeur_mort", "culture_mais"},
        "conclusion": "hyp_mais_foreur_tiges",
        "priorite": 80,
        "description": "Maïs à cœur mort : foreur des tiges suspecté.",
        "source": "S03"
    },
    {
        "id": "RH04",
        "conditions": {"attaque_foreur_tige", "culture_mais"},
        "conclusion": "hyp_mais_foreur_tiges",
        "priorite": 80,
        "description": "Galeries dans la tige du maïs : foreur des tiges suspecté.",
        "source": "S04"
    },
    {
        "id": "RH05",
        "conditions": {"culture_mais", "lesions_allongees_cigare"},
        "conclusion": "hyp_mais_helminthosporiose",
        "priorite": 80,
        "description": "Lésions en forme de cigare : helminthosporiose suspectée.",
        "source": "S05, S07"
    },
    {
        "id": "RH06",
        "conditions": {"culture_mais", "lesions_rectangulaires_grises"},
        "conclusion": "hyp_mais_cercosporiose",
        "priorite": 80,
        "description": "Lésions grises rectangulaires : cercosporiose suspectée.",
        "source": "S05, S06"
    },
    {
        "id": "RH07",
        "conditions": {"culture_mais", "pustules_rouille"},
        "conclusion": "hyp_mais_rouille",
        "priorite": 80,
        "description": "Pustules brun-rouge : rouille suspectée.",
        "source": "S06, S08"
    },
    {
        "id": "RH08",
        "conditions": {"culture_mais", "stries_chlorotiques_paralleles"},
        "conclusion": "hyp_mais_striure",
        "priorite": 80,
        "description": "Stries chlorotiques parallèles : striure suspectée.",
        "source": "S09"
    },
    {
        "id": "RH09",
        "conditions": {"chlorose_type_azote", "culture_mais"},
        "conclusion": "hyp_mais_carence_azote",
        "priorite": 80,
        "description": "Jaunissement en V : carence en azote suspectée.",
        "source": "S10"
    },
    {
        "id": "RH10",
        "conditions": {"culture_mais", "feuilles_violacees"},
        "conclusion": "hyp_mais_carence_phosphore",
        "priorite": 80,
        "description": "Feuilles violacées : carence en phosphore suspectée.",
        "source": "S10"
    },
    {
        "id": "RH11",
        "conditions": {"bords_feuilles_brules_anciennes", "culture_mais"},
        "conclusion": "hyp_mais_carence_potassium",
        "priorite": 80,
        "description": "Bords des feuilles anciennes brûlés : carence en potassium suspectée.",
        "source": "S10, S11"
    },
    {
        "id": "RH12",
        "conditions": {"bandes_blanches_jeunes_feuilles", "culture_mais"},
        "conclusion": "hyp_mais_carence_zinc",
        "priorite": 80,
        "description": "Bandes blanches sur jeunes feuilles : carence en zinc suspectée.",
        "source": "S14"
    },
    {
        "id": "RH32",
        "conditions": {"culture_mais", "fenetres_translucides_feuilles"},
        "conclusion": "hyp_mais_chenille_legionnaire",
        "priorite": 78,
        "description": "Plaques translucides laissées par les jeunes larves : chenille légionnaire suspectée.",
        "source": "S47"
    },
    {
        "id": "RH33",
        "conditions": {"culture_mais", "chenille_y_inverse"},
        "conclusion": "hyp_mais_chenille_legionnaire",
        "priorite": 82,
        "description": "Y inversé sur la tête : chenille légionnaire suspectée.",
        "source": "S47, S48"
    },
    {
        "id": "RD01",
        "conditions": {"chenilles_presentes", "hyp_mais_chenille_legionnaire"},
        "conclusion": "diag_mais_chenille_legionnaire",
        "priorite": 75,
        "description": "Chenilles observées : la chenille légionnaire est confirmée.",
        "source": "S01"
    },
    {
        "id": "RD02",
        "conditions": {"degats_chenilles_foliaires", "hyp_mais_chenille_legionnaire"},
        "conclusion": "diag_mais_chenille_legionnaire",
        "priorite": 75,
        "description": "Rangées de trous dans les feuilles avec chenilles : confirmation.",
        "source": "S02"
    },
    {
        "id": "RD03",
        "conditions": {"attaque_foreur_tige", "hyp_mais_foreur_tiges"},
        "conclusion": "diag_mais_foreur_tiges",
        "priorite": 75,
        "description": "Galeries remplies de déchets dans la tige : foreur confirmé.",
        "source": "S03, S04"
    },
    {
        "id": "RD04",
        "conditions": {"hyp_mais_foreur_tiges", "tiges_cassees"},
        "conclusion": "diag_mais_foreur_tiges",
        "priorite": 72,
        "description": "Tiges affaiblies qui cassent : foreur confirmé.",
        "source": "S04"
    },
    {
        "id": "RD05",
        "conditions": {"contexte_humide", "hyp_mais_helminthosporiose"},
        "conclusion": "diag_mais_helminthosporiose",
        "priorite": 75,
        "description": "Temps humide favorable : helminthosporiose confirmée.",
        "source": "S05"
    },
    {
        "id": "RD06",
        "conditions": {"hyp_mais_helminthosporiose", "inoculum_present_parcelle"},
        "conclusion": "diag_mais_helminthosporiose",
        "priorite": 72,
        "description": "Résidus infectés présents : helminthosporiose confirmée.",
        "source": "S08"
    },
    {
        "id": "RD07",
        "conditions": {"climat_chaud_humide", "hyp_mais_cercosporiose"},
        "conclusion": "diag_mais_cercosporiose",
        "priorite": 75,
        "description": "Temps chaud et humide : cercosporiose confirmée.",
        "source": "S06"
    },
    {
        "id": "RD08",
        "conditions": {"hyp_mais_cercosporiose", "inoculum_present_parcelle"},
        "conclusion": "diag_mais_cercosporiose",
        "priorite": 72,
        "description": "Monoculture avec résidus : cercosporiose confirmée.",
        "source": "S05"
    },
    {
        "id": "RD09",
        "conditions": {"hyp_mais_rouille", "poudre_orange_sur_doigts"},
        "conclusion": "diag_mais_rouille",
        "priorite": 78,
        "description": "Spores poudreuses orange : rouille confirmée.",
        "source": "S07"
    },
    {
        "id": "RD10",
        "conditions": {"climat_frais_humide", "hyp_mais_rouille"},
        "conclusion": "diag_mais_rouille",
        "priorite": 72,
        "description": "Températures modérées et humidité : rouille confirmée.",
        "source": "S06"
    },
    {
        "id": "RD11",
        "conditions": {"cicadelles_presentes", "hyp_mais_striure"},
        "conclusion": "diag_mais_striure",
        "priorite": 75,
        "description": "Cicadelles vectrices présentes : striure confirmée.",
        "source": "S09"
    },
    {
        "id": "RD12",
        "conditions": {"hyp_mais_striure", "plante_rabougrie"},
        "conclusion": "diag_mais_striure",
        "priorite": 72,
        "description": "Stries et plants rabougris : striure confirmée.",
        "source": "S09"
    },
    {
        "id": "RD13",
        "conditions": {"hyp_mais_carence_azote", "risque_carence_nutritive"},
        "conclusion": "diag_mais_carence_azote",
        "priorite": 75,
        "description": "Fertilisation insuffisante : carence en azote confirmée.",
        "source": "S10"
    },
    {
        "id": "RD14",
        "conditions": {"hyp_mais_carence_azote", "plante_rabougrie"},
        "conclusion": "diag_mais_carence_azote",
        "priorite": 70,
        "description": "Plants grêles et rabougris : carence en azote confirmée.",
        "source": "S12"
    },
    {
        "id": "RD15",
        "conditions": {"hyp_mais_carence_phosphore", "plante_rabougrie"},
        "conclusion": "diag_mais_carence_phosphore",
        "priorite": 75,
        "description": "Plants petits à croissance lente : carence en phosphore confirmée.",
        "source": "S10"
    },
    {
        "id": "RD16",
        "conditions": {"hyp_mais_carence_phosphore", "risque_carence_nutritive"},
        "conclusion": "diag_mais_carence_phosphore",
        "priorite": 72,
        "description": "Fertilisation insuffisante : carence en phosphore confirmée.",
        "source": "S10"
    },
    {
        "id": "RD17",
        "conditions": {"hyp_mais_carence_potassium", "risque_carence_nutritive"},
        "conclusion": "diag_mais_carence_potassium",
        "priorite": 75,
        "description": "Fertilisation insuffisante : carence en potassium confirmée.",
        "source": "S11"
    },
    {
        "id": "RD18",
        "conditions": {"hyp_mais_carence_potassium", "verse_plantes"},
        "conclusion": "diag_mais_carence_potassium",
        "priorite": 72,
        "description": "Tiges faibles qui versent : carence en potassium confirmée.",
        "source": "S11"
    },
    {
        "id": "RD19",
        "conditions": {"forte_fumure_phosphatee", "hyp_mais_carence_zinc"},
        "conclusion": "diag_mais_carence_zinc",
        "priorite": 75,
        "description": "Forte fumure phosphatée : carence en zinc induite confirmée.",
        "source": "S14"
    },
    {
        "id": "RD20",
        "conditions": {"hyp_mais_carence_zinc", "risque_carence_nutritive"},
        "conclusion": "diag_mais_carence_zinc",
        "priorite": 72,
        "description": "Sol pauvre ou non fertilisé : carence en zinc confirmée.",
        "source": "S14"
    },
    {
        "id": "RD21",
        "conditions": {"culture_mais", "stress_hydrique_deficit_probable"},
        "conclusion": "diag_mais_stress_hydrique",
        "priorite": 75,
        "description": "Maïs en déficit hydrique avec flétrissement : stress hydrique.",
        "source": "S44"
    },
    {
        "id": "RD63",
        "conditions": {"hyp_mais_chenille_legionnaire", "chenille_y_inverse"},
        "conclusion": "diag_mais_chenille_legionnaire",
        "priorite": 78,
        "description": "L’insecte lui-même est reconnu : chenille légionnaire confirmée.",
        "source": "S47, S48"
    },
    {
        "id": "RD64",
        "conditions": {"hyp_mais_carence_phosphore", "plante_jeune"},
        "conclusion": "diag_mais_carence_phosphore",
        "priorite": 72,
        "description": "Teinte violacée sur jeunes plants : carence en phosphore confirmée.",
        "source": "S54, S56"
    },
    {
        "id": "RD65",
        "conditions": {"culture_mais", "stress_hydrique_possible", "feuilles_enroulees_ternes"},
        "conclusion": "diag_mais_stress_hydrique",
        "priorite": 72,
        "description": "Maïs aux feuilles enroulées sur sol sec : stress hydrique.",
        "source": "S53"
    },
    {
        "id": "RD66",
        "conditions": {"culture_mais", "exces_eau_sol", "jaunissement_feuilles_anciennes"},
        "conclusion": "diag_mais_exces_eau",
        "priorite": 72,
        "description": "Feuilles du bas jaunes sur sol engorgé : excès d’eau.",
        "source": "S53, S66"
    },
    {
        "id": "RD67",
        "conditions": {"culture_mais", "exces_eau_sol", "fletrissement_plante"},
        "conclusion": "diag_mais_exces_eau",
        "priorite": 70,
        "description": "Maïs flétri sur sol engorgé : excès d’eau.",
        "source": "S66"
    },
]

REGLES_MANIOC = [
    {
        "id": "RH13",
        "conditions": {"culture_manioc", "syndrome_mosaique"},
        "conclusion": "hyp_manioc_mosaique",
        "priorite": 80,
        "description": "Mosaïque et déformation des feuilles : mosaïque africaine suspectée.",
        "source": "S15"
    },
    {
        "id": "RH14",
        "conditions": {"culture_manioc", "ponctuations_jaunes"},
        "conclusion": "hyp_manioc_acarien_vert",
        "priorite": 80,
        "description": "Petits points jaunes sur jeunes feuilles : acarien vert suspecté.",
        "source": "S18"
    },
    {
        "id": "RH15",
        "conditions": {"apex_touffu", "culture_manioc"},
        "conclusion": "hyp_manioc_cochenille",
        "priorite": 80,
        "description": "Extrémités touffues : cochenille farineuse suspectée.",
        "source": "S20"
    },
    {
        "id": "RH16",
        "conditions": {"amas_blancs_cotonneux", "culture_manioc"},
        "conclusion": "hyp_manioc_cochenille",
        "priorite": 80,
        "description": "Amas blancs cotonneux : cochenille farineuse suspectée.",
        "source": "S20"
    },
    {
        "id": "RH17",
        "conditions": {"criquets_presents", "culture_manioc"},
        "conclusion": "hyp_manioc_criquet_puant",
        "priorite": 80,
        "description": "Criquets colorés en groupes sur le manioc : criquet puant suspecté.",
        "source": "S22"
    },
    {
        "id": "RH18",
        "conditions": {"chancres_tiges", "culture_manioc"},
        "conclusion": "hyp_manioc_anthracnose",
        "priorite": 80,
        "description": "Chancres sur les tiges : anthracnose suspectée.",
        "source": "S21"
    },
    {
        "id": "RH19",
        "conditions": {"culture_manioc", "lesion_type_cercospora_manioc"},
        "conclusion": "hyp_manioc_cercosporiose",
        "priorite": 80,
        "description": "Taches brunes à halo jaune limitées par les nervures : cercosporiose suspectée.",
        "source": "S24"
    },
    {
        "id": "RH20",
        "conditions": {"culture_manioc", "racines_pourries"},
        "conclusion": "hyp_manioc_pourriture_racines",
        "priorite": 82,
        "description": "Racines pourries : pourriture des racines suspectée.",
        "source": "S26"
    },
    {
        "id": "RH38",
        "conditions": {"culture_manioc", "mycelium_blanc_racines"},
        "conclusion": "hyp_manioc_pourriture_seche",
        "priorite": 82,
        "description": "Feutrage blanc sur les racines : pourriture sèche suspectée.",
        "source": "S57"
    },
    {
        "id": "RH39",
        "conditions": {"culture_manioc", "bords_feuilles_brules_anciennes"},
        "conclusion": "hyp_manioc_carence_potassium",
        "priorite": 80,
        "description": "Bords des feuilles du bas nécrosés : carence en potassium suspectée.",
        "source": "S58"
    },
    {
        "id": "RH40",
        "conditions": {"culture_manioc", "chlorose_type_magnesium"},
        "conclusion": "hyp_manioc_carence_magnesium",
        "priorite": 80,
        "description": "Jaunissement entre les nervures des feuilles du bas : carence en magnésium suspectée.",
        "source": "S58"
    },
    {
        "id": "RD22",
        "conditions": {"hyp_manioc_mosaique", "vecteur_aleurode_present"},
        "conclusion": "diag_manioc_mosaique",
        "priorite": 75,
        "description": "Aleurodes vecteurs présents : mosaïque confirmée.",
        "source": "S16"
    },
    {
        "id": "RD23",
        "conditions": {"boutures_origine_inconnue", "hyp_manioc_mosaique"},
        "conclusion": "diag_manioc_mosaique",
        "priorite": 75,
        "description": "Boutures d’origine non contrôlée : mosaïque confirmée.",
        "source": "S15, S16"
    },
    {
        "id": "RD24",
        "conditions": {"hyp_manioc_mosaique", "plante_rabougrie"},
        "conclusion": "diag_manioc_mosaique",
        "priorite": 72,
        "description": "Plants rabougris : mosaïque confirmée.",
        "source": "S15"
    },
    {
        "id": "RD25",
        "conditions": {"apex_reduit_chandelle", "hyp_manioc_acarien_vert"},
        "conclusion": "diag_manioc_acarien_vert",
        "priorite": 78,
        "description": "Bourgeons en chandelle : acarien vert confirmé.",
        "source": "S18"
    },
    {
        "id": "RD26",
        "conditions": {"hyp_manioc_acarien_vert", "jaunissement_feuilles_jeunes"},
        "conclusion": "diag_manioc_acarien_vert",
        "priorite": 72,
        "description": "Jaunissement des jeunes feuilles : acarien vert confirmé.",
        "source": "S18"
    },
    {
        "id": "RD27",
        "conditions": {"amas_blancs_cotonneux", "apex_touffu", "hyp_manioc_cochenille"},
        "conclusion": "diag_manioc_cochenille",
        "priorite": 78,
        "description": "Cochenilles et bouquets terminaux : cochenille farineuse confirmée.",
        "source": "S20"
    },
    {
        "id": "RD28",
        "conditions": {"amas_blancs_cotonneux", "hyp_manioc_cochenille", "saison_seche"},
        "conclusion": "diag_manioc_cochenille",
        "priorite": 75,
        "description": "Cochenilles en saison sèche : cochenille farineuse confirmée.",
        "source": "S20"
    },
    {
        "id": "RD29",
        "conditions": {"defoliation", "hyp_manioc_criquet_puant", "saison_seche"},
        "conclusion": "diag_manioc_criquet_puant",
        "priorite": 75,
        "description": "Défoliation en saison sèche : criquet puant confirmé.",
        "source": "S22, S23"
    },
    {
        "id": "RD30",
        "conditions": {"hyp_manioc_criquet_puant", "tiges_ecorcees"},
        "conclusion": "diag_manioc_criquet_puant",
        "priorite": 75,
        "description": "Écorce rongée : criquet puant confirmé.",
        "source": "S20, S23"
    },
    {
        "id": "RD31",
        "conditions": {"extremites_dessechees", "hyp_manioc_anthracnose"},
        "conclusion": "diag_manioc_anthracnose",
        "priorite": 75,
        "description": "Dessèchement des extrémités : anthracnose confirmée.",
        "source": "S21"
    },
    {
        "id": "RD32",
        "conditions": {"contexte_humide", "hyp_manioc_anthracnose"},
        "conclusion": "diag_manioc_anthracnose",
        "priorite": 72,
        "description": "Temps humide : anthracnose confirmée.",
        "source": "S21"
    },
    {
        "id": "RD33",
        "conditions": {"hyp_manioc_cercosporiose", "taches_sur_feuilles_anciennes"},
        "conclusion": "diag_manioc_cercosporiose",
        "priorite": 75,
        "description": "Taches sur les feuilles anciennes du bas : cercosporiose confirmée.",
        "source": "S24"
    },
    {
        "id": "RD34",
        "conditions": {"climat_chaud_humide", "hyp_manioc_cercosporiose"},
        "conclusion": "diag_manioc_cercosporiose",
        "priorite": 72,
        "description": "Temps chaud et humide : cercosporiose confirmée.",
        "source": "S24"
    },
    {
        "id": "RD35",
        "conditions": {"exces_eau_sol", "hyp_manioc_pourriture_racines"},
        "conclusion": "diag_manioc_pourriture_racines",
        "priorite": 78,
        "description": "Sol engorgé : pourriture des racines confirmée.",
        "source": "S25"
    },
    {
        "id": "RD36",
        "conditions": {"hyp_manioc_pourriture_racines", "odeur_nauseabonde_racines"},
        "conclusion": "diag_manioc_pourriture_racines",
        "priorite": 75,
        "description": "Pourriture molle malodorante : pourriture des racines confirmée.",
        "source": "S25"
    },
    {
        "id": "RD37",
        "conditions": {"culture_manioc", "exces_eau_sol", "fletrissement_plante"},
        "conclusion": "diag_manioc_exces_eau",
        "priorite": 70,
        "description": "Manioc flétri sur sol engorgé : stress par excès d’eau.",
        "source": "S25, S45"
    },
    {
        "id": "RD38",
        "conditions": {"culture_manioc", "forte_population_aleurodes"},
        "conclusion": "diag_manioc_aleurodes",
        "priorite": 72,
        "description": "Aleurodes nombreux avec fumagine : pullulation d’aleurodes.",
        "source": "S17"
    },
    {
        "id": "RD68",
        "conditions": {"hyp_manioc_cochenille", "climat_chaud_sec", "feuilles_deformees"},
        "conclusion": "diag_manioc_cochenille",
        "priorite": 74,
        "description": "Cochenilles, feuilles déformées et climat chaud et sec : cochenille confirmée.",
        "source": "D3, S57"
    },
    {
        "id": "RD69",
        "conditions": {"hyp_manioc_acarien_vert", "feuilles_deformees"},
        "conclusion": "diag_manioc_acarien_vert",
        "priorite": 72,
        "description": "Piqûres et feuilles déformées : acarien vert confirmé.",
        "source": "S57"
    },
    {
        "id": "RD70",
        "conditions": {"hyp_manioc_pourriture_seche", "tubercules_desseches"},
        "conclusion": "diag_manioc_pourriture_seche",
        "priorite": 78,
        "description": "Feutrage blanc et tubercules desséchés : pourriture sèche confirmée.",
        "source": "S57"
    },
    {
        "id": "RD71",
        "conditions": {"hyp_manioc_carence_potassium", "entre_noeuds_courts"},
        "conclusion": "diag_manioc_carence_potassium",
        "priorite": 75,
        "description": "Bords nécrosés et plant trapu : carence en potassium confirmée.",
        "source": "S58"
    },
    {
        "id": "RD72",
        "conditions": {"hyp_manioc_carence_potassium", "risque_carence_nutritive"},
        "conclusion": "diag_manioc_carence_potassium",
        "priorite": 72,
        "description": "Sol pauvre ou non fertilisé : carence en potassium confirmée.",
        "source": "S58, S59"
    },
    {
        "id": "RD73",
        "conditions": {"hyp_manioc_carence_magnesium", "risque_carence_nutritive"},
        "conclusion": "diag_manioc_carence_magnesium",
        "priorite": 75,
        "description": "Sol pauvre ou non fertilisé : carence en magnésium confirmée.",
        "source": "S58"
    },
    {
        "id": "RD74",
        "conditions": {"culture_manioc", "stress_hydrique_possible", "defoliation"},
        "conclusion": "diag_manioc_stress_hydrique",
        "priorite": 72,
        "description": "Manioc qui perd ses feuilles sur sol sec : stress hydrique.",
        "source": "S59"
    },
    {
        "id": "RD75",
        "conditions": {"culture_manioc", "stress_hydrique_possible", "climat_chaud_sec"},
        "conclusion": "diag_manioc_stress_hydrique",
        "priorite": 72,
        "description": "Manioc flétri sur sol sec par temps chaud et sec : stress hydrique.",
        "source": "D3"
    },
    {
        "id": "RD76",
        "conditions": {"culture_manioc", "stress_hydrique_deficit_probable"},
        "conclusion": "diag_manioc_stress_hydrique",
        "priorite": 75,
        "description": "Manioc en déficit hydrique avec flétrissement : stress hydrique.",
        "source": "S44"
    },
]

REGLES_TOMATE = [
    {
        "id": "RH21",
        "conditions": {"culture_tomate", "lesion_type_alternaria"},
        "conclusion": "hyp_tomate_alternariose",
        "priorite": 80,
        "description": "Taches en cible à halo jaune : alternariose suspectée.",
        "source": "S27"
    },
    {
        "id": "RH22",
        "conditions": {"culture_tomate", "lesion_type_mildiou"},
        "conclusion": "hyp_tomate_mildiou",
        "priorite": 82,
        "description": "Taches huileuses avec duvet blanc : mildiou suspecté.",
        "source": "S29"
    },
    {
        "id": "RH23",
        "conditions": {"culture_tomate", "fruits_taches_brunes_fermes", "taches_huileuses_vert_fonce"},
        "conclusion": "hyp_tomate_mildiou",
        "priorite": 80,
        "description": "Taches huileuses et fruits tachés de brun : mildiou suspecté.",
        "source": "S29"
    },
    {
        "id": "RH24",
        "conditions": {"culture_tomate", "fletrissement_unilateral"},
        "conclusion": "hyp_tomate_fusariose",
        "priorite": 80,
        "description": "Flétrissement d’un seul côté : fusariose suspectée.",
        "source": "S30"
    },
    {
        "id": "RH25",
        "conditions": {"culture_tomate", "fletrissement_sol_humide", "jaunissement_feuilles_anciennes"},
        "conclusion": "hyp_tomate_fusariose",
        "priorite": 75,
        "description": "Flétrissement et jaunissement sans sécheresse : fusariose suspectée.",
        "source": "S30, S31"
    },
    {
        "id": "RH26",
        "conditions": {"culture_tomate", "syndrome_enroulement_jaune"},
        "conclusion": "hyp_tomate_tylcv",
        "priorite": 80,
        "description": "Feuilles enroulées à bords jaunes : TYLCV suspecté.",
        "source": "S33"
    },
    {
        "id": "RH27",
        "conditions": {"culture_tomate", "mines_galeries_feuilles"},
        "conclusion": "hyp_tomate_tuta",
        "priorite": 80,
        "description": "Mines dans les feuilles : mineuse Tuta absoluta suspectée.",
        "source": "S34"
    },
    {
        "id": "RH28",
        "conditions": {"culture_tomate", "galles_racines"},
        "conclusion": "hyp_tomate_nematodes",
        "priorite": 82,
        "description": "Galles sur les racines : nématodes à galles suspectés.",
        "source": "S36, S38"
    },
    {
        "id": "RH29",
        "conditions": {"culture_tomate", "pourriture_apicale_fruit"},
        "conclusion": "hyp_tomate_pourriture_apicale",
        "priorite": 85,
        "description": "Tache sèche à l’extrémité du fruit : pourriture apicale suspectée.",
        "source": "S39"
    },
    {
        "id": "RH30",
        "conditions": {"chlorose_type_magnesium", "culture_tomate"},
        "conclusion": "hyp_tomate_carence_magnesium",
        "priorite": 80,
        "description": "Jaunissement internervaire des feuilles anciennes : carence en magnésium suspectée.",
        "source": "S40"
    },
    {
        "id": "RH31",
        "conditions": {"culture_tomate", "fruits_eclates"},
        "conclusion": "hyp_tomate_eclatement_fruits",
        "priorite": 80,
        "description": "Fruits fendus : éclatement suspecté.",
        "source": "S31"
    },
    {
        "id": "RH34",
        "conditions": {"culture_tomate", "taches_anneaux_concentriques"},
        "conclusion": "hyp_tomate_alternariose",
        "priorite": 76,
        "description": "Taches en cible, même sans halo jaune : alternariose suspectée.",
        "source": "S60"
    },
    {
        "id": "RH35",
        "conditions": {"culture_tomate", "taches_huileuses_vert_fonce", "climat_frais_humide"},
        "conclusion": "hyp_tomate_mildiou",
        "priorite": 80,
        "description": "Taches huileuses par temps modéré et humide : mildiou suspecté.",
        "source": "S60, S61"
    },
    {
        "id": "RH36",
        "conditions": {"culture_tomate", "feutrage_blanc_revers"},
        "conclusion": "hyp_tomate_mildiou",
        "priorite": 78,
        "description": "Duvet blanc sous les feuilles : mildiou suspecté.",
        "source": "D3, S60"
    },
    {
        "id": "RH37",
        "conditions": {"culture_tomate", "feuilles_enroulees_vers_haut", "feuilles_deformees", "vecteur_aleurode_present"},
        "conclusion": "hyp_tomate_tylcv",
        "priorite": 78,
        "description": "Feuilles en cuillère et déformées avec aleurodes : TYLCV suspecté.",
        "source": "D3, S63"
    },
    {
        "id": "RD39",
        "conditions": {"hyp_tomate_alternariose", "taches_sur_feuilles_anciennes"},
        "conclusion": "diag_tomate_alternariose",
        "priorite": 75,
        "description": "Taches débutant sur les feuilles du bas : alternariose confirmée.",
        "source": "S27, S28"
    },
    {
        "id": "RD40",
        "conditions": {"contexte_humide", "hyp_tomate_alternariose"},
        "conclusion": "diag_tomate_alternariose",
        "priorite": 72,
        "description": "Pluies ou fortes rosées : alternariose confirmée.",
        "source": "S27"
    },
    {
        "id": "RD41",
        "conditions": {"climat_frais_humide", "hyp_tomate_mildiou"},
        "conclusion": "diag_tomate_mildiou",
        "priorite": 78,
        "description": "Temps frais et humide : mildiou confirmé.",
        "source": "S29"
    },
    {
        "id": "RD42",
        "conditions": {"hyp_tomate_mildiou", "lesions_brunes_tiges"},
        "conclusion": "diag_tomate_mildiou",
        "priorite": 75,
        "description": "Lésions brunes sur les tiges : mildiou confirmé.",
        "source": "S29"
    },
    {
        "id": "RD43",
        "conditions": {"brunissement_vaisseaux", "hyp_tomate_fusariose"},
        "conclusion": "diag_tomate_fusariose",
        "priorite": 80,
        "description": "Vaisseaux brun-rouge à la coupe : fusariose confirmée.",
        "source": "S30, S31"
    },
    {
        "id": "RD44",
        "conditions": {"fletrissement_unilateral", "hyp_tomate_fusariose", "temperature_elevee"},
        "conclusion": "diag_tomate_fusariose",
        "priorite": 68,
        "description": "Flétrissement unilatéral par temps chaud : fusariose probable.",
        "source": "S30, S31"
    },
    {
        "id": "RD45",
        "conditions": {"hyp_tomate_tylcv", "vecteur_aleurode_present"},
        "conclusion": "diag_tomate_tylcv",
        "priorite": 78,
        "description": "Aleurodes vecteurs présents : TYLCV confirmé.",
        "source": "S32, S33"
    },
    {
        "id": "RD46",
        "conditions": {"feuilles_reduites", "hyp_tomate_tylcv", "plante_rabougrie"},
        "conclusion": "diag_tomate_tylcv",
        "priorite": 75,
        "description": "Plants rabougris à petites feuilles : TYLCV confirmé.",
        "source": "S33"
    },
    {
        "id": "RD47",
        "conditions": {"chute_fleurs", "hyp_tomate_tylcv"},
        "conclusion": "diag_tomate_tylcv",
        "priorite": 72,
        "description": "Chute des fleurs : TYLCV confirmé.",
        "source": "S32"
    },
    {
        "id": "RD48",
        "conditions": {"fruits_perces_galeries", "hyp_tomate_tuta"},
        "conclusion": "diag_tomate_tuta",
        "priorite": 78,
        "description": "Fruits percés de galeries : Tuta absoluta confirmée.",
        "source": "S34"
    },
    {
        "id": "RD49",
        "conditions": {"excrements_noirs_mines", "hyp_tomate_tuta"},
        "conclusion": "diag_tomate_tuta",
        "priorite": 75,
        "description": "Excréments noirs dans les mines : Tuta absoluta confirmée.",
        "source": "S35"
    },
    {
        "id": "RD50",
        "conditions": {"chenilles_presentes", "hyp_tomate_tuta"},
        "conclusion": "diag_tomate_tuta",
        "priorite": 75,
        "description": "Larves observées : Tuta absoluta confirmée.",
        "source": "S34"
    },
    {
        "id": "RD51",
        "conditions": {"hyp_tomate_nematodes", "plante_rabougrie"},
        "conclusion": "diag_tomate_nematodes",
        "priorite": 75,
        "description": "Plants rabougris : nématodes à galles confirmés.",
        "source": "S36"
    },
    {
        "id": "RD52",
        "conditions": {"fletrissement_plante", "hyp_tomate_nematodes"},
        "conclusion": "diag_tomate_nematodes",
        "priorite": 72,
        "description": "Plants flétris : nématodes à galles confirmés.",
        "source": "S36"
    },
    {
        "id": "RD53",
        "conditions": {"hyp_tomate_nematodes", "sol_sableux_pauvre"},
        "conclusion": "diag_tomate_nematodes",
        "priorite": 70,
        "description": "Sol sableux favorable : nématodes à galles confirmés.",
        "source": "S38"
    },
    {
        "id": "RD54",
        "conditions": {"culture_tomate", "forte_population_aleurodes"},
        "conclusion": "diag_tomate_aleurodes",
        "priorite": 72,
        "description": "Aleurodes nombreux avec fumagine : pullulation d’aleurodes.",
        "source": "S33"
    },
    {
        "id": "RD55",
        "conditions": {"alimentation_eau_irreguliere", "hyp_tomate_pourriture_apicale"},
        "conclusion": "diag_tomate_pourriture_apicale",
        "priorite": 80,
        "description": "Arrosage irrégulier : pourriture apicale confirmée.",
        "source": "S31, S39"
    },
    {
        "id": "RD56",
        "conditions": {"deficit_hydrique", "hyp_tomate_pourriture_apicale"},
        "conclusion": "diag_tomate_pourriture_apicale",
        "priorite": 78,
        "description": "Sécheresse : pourriture apicale confirmée.",
        "source": "S39"
    },
    {
        "id": "RD57",
        "conditions": {"fumure_azotee_excessive", "hyp_tomate_pourriture_apicale"},
        "conclusion": "diag_tomate_pourriture_apicale",
        "priorite": 75,
        "description": "Excès d’engrais azoté : pourriture apicale confirmée.",
        "source": "S39"
    },
    {
        "id": "RD58",
        "conditions": {"hyp_tomate_pourriture_apicale", "sol_acide"},
        "conclusion": "diag_tomate_pourriture_apicale",
        "priorite": 75,
        "description": "Sol acide : pourriture apicale confirmée.",
        "source": "S39"
    },
    {
        "id": "RD59",
        "conditions": {"hyp_tomate_carence_magnesium", "risque_carence_nutritive"},
        "conclusion": "diag_tomate_carence_magnesium",
        "priorite": 75,
        "description": "Fertilisation insuffisante : carence en magnésium confirmée.",
        "source": "S40, S41"
    },
    {
        "id": "RD60",
        "conditions": {"culture_tomate", "stress_hydrique_deficit_probable"},
        "conclusion": "diag_tomate_stress_hydrique",
        "priorite": 75,
        "description": "Tomate en déficit hydrique avec flétrissement : stress hydrique.",
        "source": "S44, S45"
    },
    {
        "id": "RD61",
        "conditions": {"alimentation_eau_irreguliere", "hyp_tomate_eclatement_fruits"},
        "conclusion": "diag_tomate_eclatement_fruits",
        "priorite": 78,
        "description": "Arrosage irrégulier : éclatement des fruits confirmé.",
        "source": "S31"
    },
    {
        "id": "RD62",
        "conditions": {"exces_eau_sol", "hyp_tomate_eclatement_fruits", "temperature_elevee"},
        "conclusion": "diag_tomate_eclatement_fruits",
        "priorite": 72,
        "description": "Forte chaleur et sol très humide : éclatement des fruits confirmé.",
        "source": "S31"
    },
    {
        "id": "RD77",
        "conditions": {"culture_tomate", "exces_eau_sol", "fletrissement_plante"},
        "conclusion": "diag_tomate_exces_eau",
        "priorite": 72,
        "description": "Tomate flétrie sur sol engorgé : excès d’eau.",
        "source": "S66"
    },
    {
        "id": "RD78",
        "conditions": {"culture_tomate", "exces_eau_sol", "jaunissement_feuilles_anciennes"},
        "conclusion": "diag_tomate_exces_eau",
        "priorite": 70,
        "description": "Feuilles jaunes sur sol engorgé : excès d’eau.",
        "source": "S66"
    },
    {
        "id": "RD79",
        "conditions": {"contexte_humide", "feutrage_blanc_revers", "hyp_tomate_mildiou"},
        "conclusion": "diag_tomate_mildiou",
        "priorite": 76,
        "description": "Duvet blanc et temps humide : mildiou confirmé.",
        "source": "D3, S60"
    },
]

REGLES_ZONES = [
    {
        "id": "RZ01",
        "conditions": {"saison_pluies", "zone_hauts_plateaux_ouest"},
        "conclusion": "contexte_humide",
        "priorite": 88,
        "description": "Hauts plateaux de l’Ouest en saison des pluies : contexte humide.",
        "source": "S42, S43"
    },
    {
        "id": "RZ02",
        "conditions": {"saison_pluies", "zone_foret_monomodale"},
        "conclusion": "contexte_humide",
        "priorite": 88,
        "description": "Forêt humide monomodale en saison des pluies : contexte humide.",
        "source": "S42, S43"
    },
    {
        "id": "RZ03",
        "conditions": {"saison_pluies", "zone_foret_bimodale"},
        "conclusion": "contexte_humide",
        "priorite": 88,
        "description": "Forêt humide bimodale en saison des pluies : contexte humide.",
        "source": "S42, S43"
    },
    {
        "id": "RZ04",
        "conditions": {"non_temperature_elevee", "saison_pluies", "zone_hauts_plateaux_ouest"},
        "conclusion": "climat_frais_humide",
        "priorite": 86,
        "description": "Hautes terres de l’Ouest, saison des pluies, pas de forte chaleur : climat frais et humide (favorable au mildiou).",
        "source": "S29, S42"
    },
    {
        "id": "RZ05",
        "conditions": {"saison_seche", "zone_soudano_sahelienne"},
        "conclusion": "contexte_zone_seche",
        "priorite": 90,
        "description": "Zone soudano-sahélienne en saison sèche (7 à 9 mois) : contexte de sécheresse.",
        "source": "S43"
    },
    {
        "id": "RZ06",
        "conditions": {"drainage_insuffisant", "saison_pluies", "zone_foret_monomodale"},
        "conclusion": "exces_eau_sol",
        "priorite": 88,
        "description": "Zone très arrosée, saison des pluies, parcelle mal drainée : excès d’eau.",
        "source": "S25, S42"
    },
    {
        "id": "RZ07",
        "conditions": {"drainage_insuffisant", "saison_pluies", "zone_foret_bimodale"},
        "conclusion": "exces_eau_sol",
        "priorite": 88,
        "description": "Zone forestière humide, saison des pluies, parcelle mal drainée : excès d’eau.",
        "source": "S25, S42"
    },
    {
        "id": "RZ08",
        "conditions": {"culture_manioc", "zone_foret_monomodale"},
        "conclusion": "zone_aire_zonocerus",
        "priorite": 85,
        "description": "Forêts humides de basse altitude : aire du criquet puant sur manioc.",
        "source": "S22"
    },
    {
        "id": "RZ09",
        "conditions": {"culture_manioc", "zone_foret_bimodale"},
        "conclusion": "zone_aire_zonocerus",
        "priorite": 85,
        "description": "Forêts humides de basse altitude : aire du criquet puant sur manioc.",
        "source": "S22"
    },
    {
        "id": "RZ10",
        "conditions": {"culture_manioc", "zone_hautes_savanes"},
        "conclusion": "zone_aire_zonocerus",
        "priorite": 85,
        "description": "Savanes : aire du criquet puant sur manioc.",
        "source": "S22"
    },
    {
        "id": "RZ11",
        "conditions": {"hyp_manioc_criquet_puant", "saison_seche", "zone_aire_zonocerus"},
        "conclusion": "diag_manioc_criquet_puant",
        "priorite": 73,
        "description": "Criquets sur manioc, en zone d’aire du ravageur et en saison sèche (pic des populations) : criquet puant confirmé.",
        "source": "S22, S23"
    },
    {
        "id": "RZ12",
        "conditions": {"contexte_zone_seche", "culture_mais", "fletrissement_persistant"},
        "conclusion": "diag_mais_stress_hydrique",
        "priorite": 72,
        "description": "Maïs flétri durablement en zone soudano-sahélienne, saison sèche : stress hydrique.",
        "source": "S43, S44"
    },
    {
        "id": "RZ13",
        "conditions": {"contexte_zone_seche", "culture_tomate", "fletrissement_persistant"},
        "conclusion": "diag_tomate_stress_hydrique",
        "priorite": 72,
        "description": "Tomate flétrie durablement en zone soudano-sahélienne, saison sèche : stress hydrique.",
        "source": "S43, S44"
    },
    {
        "id": "RZ14",
        "conditions": {"categorie_stress_hydrique", "contexte_zone_seche"},
        "conclusion": "reco_zone_seche",
        "priorite": 24,
        "description": "Stress hydrique en zone soudano-sahélienne : gestion de l’eau adaptée.",
        "source": "S43, S44"
    },
    {
        "id": "RZ15",
        "conditions": {"categorie_maladie_fongique"},
        "conclusion": "probleme_identifie",
        "priorite": 45,
        "description": "Un problème de la catégorie maladie fongique a été identifié.",
        "source": ""
    },
    {
        "id": "RZ16",
        "conditions": {"categorie_maladie_virale"},
        "conclusion": "probleme_identifie",
        "priorite": 45,
        "description": "Un problème de la catégorie maladie virale a été identifié.",
        "source": ""
    },
    {
        "id": "RZ17",
        "conditions": {"categorie_ravageur"},
        "conclusion": "probleme_identifie",
        "priorite": 45,
        "description": "Un problème de la catégorie ravageur a été identifié.",
        "source": ""
    },
    {
        "id": "RZ18",
        "conditions": {"categorie_carence"},
        "conclusion": "probleme_identifie",
        "priorite": 45,
        "description": "Un problème de la catégorie carence a été identifié.",
        "source": ""
    },
    {
        "id": "RZ19",
        "conditions": {"categorie_stress_hydrique"},
        "conclusion": "probleme_identifie",
        "priorite": 45,
        "description": "Un problème de la catégorie stress hydrique a été identifié.",
        "source": ""
    },
    {
        "id": "RZ20",
        "conditions": {"probleme_identifie"},
        "conclusion": "reco_confirmation_locale",
        "priorite": 12,
        "description": "Tout diagnostic : faire confirmer localement (MINADER, IRAD) et utiliser des produits homologués au Cameroun.",
        "source": ""
    },
]

REGLES_RISQUES = [
    {
        "id": "RP01",
        "conditions": {"diag_mais_helminthosporiose", "climat_frais_humide"},
        "conclusion": "risque_propagation_eleve",
        "priorite": 40,
        "description": "Climat favorable à l’helminthosporiose.",
        "source": "S50"
    },
    {
        "id": "RP02",
        "conditions": {"diag_tomate_mildiou", "climat_frais_humide"},
        "conclusion": "risque_propagation_eleve",
        "priorite": 40,
        "description": "Climat favorable au mildiou.",
        "source": "S60, S61"
    },
    {
        "id": "RP03",
        "conditions": {"diag_tomate_alternariose", "climat_chaud_humide"},
        "conclusion": "risque_propagation_eleve",
        "priorite": 40,
        "description": "Climat favorable à l’alternariose.",
        "source": "S60"
    },
    {
        "id": "RP04",
        "conditions": {"diag_manioc_cochenille", "saison_seche"},
        "conclusion": "risque_propagation_eleve",
        "priorite": 40,
        "description": "Les attaques augmentent en saison sèche.",
        "source": "S57"
    },
    {
        "id": "RP05",
        "conditions": {"diag_manioc_mosaique", "saison_seche"},
        "conclusion": "risque_propagation_eleve",
        "priorite": 40,
        "description": "Les aleurodes se multiplient en saison sèche.",
        "source": "S57"
    },
    {
        "id": "RP06",
        "conditions": {"diag_tomate_tuta", "temperature_elevee"},
        "conclusion": "risque_propagation_eleve",
        "priorite": 40,
        "description": "La chaleur raccourcit le cycle de l’insecte.",
        "source": "S64"
    },
]

REGLES_CONSEILS = [
    {
        "id": "RG01",
        "conditions": {"categorie_maladie_virale"},
        "conclusion": "reco_virus_general",
        "priorite": 20,
        "description": "Toute maladie virale : pas de traitement curatif, éliminer les plants atteints.",
        "source": "S15, S33"
    },
    {
        "id": "RG02",
        "conditions": {"categorie_maladie_virale", "vecteur_aleurode_present"},
        "conclusion": "reco_lutte_aleurodes",
        "priorite": 25,
        "description": "Virus et aleurodes vecteurs présents : lutter contre le vecteur.",
        "source": "S16, S33"
    },
    {
        "id": "RG03",
        "conditions": {"boutures_origine_inconnue", "categorie_maladie_virale"},
        "conclusion": "reco_materiel_sain",
        "priorite": 25,
        "description": "Virus et boutures non contrôlées : changer de source de boutures.",
        "source": "S16"
    },
    {
        "id": "RG04",
        "conditions": {"categorie_maladie_fongique", "contexte_humide"},
        "conclusion": "reco_aerer_feuillage",
        "priorite": 22,
        "description": "Maladie fongique en contexte humide : réduire l’humidité du feuillage.",
        "source": "S27, S29"
    },
    {
        "id": "RG05",
        "conditions": {"categorie_maladie_fongique", "inoculum_present_parcelle"},
        "conclusion": "reco_rotation_residus",
        "priorite": 22,
        "description": "Maladie fongique et résidus infectés : rotation et gestion des résidus.",
        "source": "S06, S08"
    },
    {
        "id": "RG06",
        "conditions": {"categorie_carence"},
        "conclusion": "reco_analyse_sol",
        "priorite": 20,
        "description": "Toute carence : faire analyser le sol.",
        "source": "S11, S39"
    },
    {
        "id": "RG07",
        "conditions": {"categorie_carence", "fertilisation_insuffisante"},
        "conclusion": "reco_plan_fertilisation",
        "priorite": 22,
        "description": "Carence sans fertilisation : établir un plan de fumure.",
        "source": "S10"
    },
    {
        "id": "RG08",
        "conditions": {"categorie_stress_hydrique", "deficit_hydrique"},
        "conclusion": "reco_irrigation_paillage",
        "priorite": 22,
        "description": "Stress par déficit d’eau : irriguer et pailler.",
        "source": "S44, S45"
    },
    {
        "id": "RG09",
        "conditions": {"categorie_stress_hydrique", "exces_eau_sol"},
        "conclusion": "reco_drainage_billons",
        "priorite": 22,
        "description": "Stress par excès d’eau : drainer et planter sur billons.",
        "source": "S25, S45"
    },
    {
        "id": "RG10",
        "conditions": {"categorie_ravageur"},
        "conclusion": "reco_surveillance_ravageurs",
        "priorite": 20,
        "description": "Tout ravageur : surveillance régulière et protection des ennemis naturels.",
        "source": "S01, S20"
    },
    {
        "id": "RG11",
        "conditions": {"climat_frais_humide", "diag_tomate_mildiou"},
        "conclusion": "reco_alerte_mildiou",
        "priorite": 32,
        "description": "Mildiou par temps frais et humide : alerte, propagation rapide.",
        "source": "S29"
    },
    {
        "id": "RG12",
        "conditions": {"diag_mais_chenille_legionnaire"},
        "conclusion": "reco_securite_pesticides",
        "priorite": 18,
        "description": "Traitement possible contre la chenille légionnaire : règles de sécurité.",
        "source": "S01"
    },
    {
        "id": "RG13",
        "conditions": {"diag_tomate_mildiou"},
        "conclusion": "reco_securite_pesticides",
        "priorite": 18,
        "description": "Traitement fongicide contre le mildiou : règles de sécurité.",
        "source": "S29"
    },
    {
        "id": "RG14",
        "conditions": {"diag_tomate_alternariose"},
        "conclusion": "reco_securite_pesticides",
        "priorite": 18,
        "description": "Traitement fongicide contre l’alternariose : règles de sécurité.",
        "source": "S27"
    },
    {
        "id": "RG15",
        "conditions": {"fletrissement_thermique_passager"},
        "conclusion": "reco_fletrissement_passager",
        "priorite": 15,
        "description": "Flétrissement passager dû à la chaleur : ne pas sur-arroser, surveiller.",
        "source": "S44"
    },
    {
        "id": "RG16",
        "conditions": {"risque_propagation_eleve"},
        "conclusion": "reco_surveillance_rapprochee",
        "priorite": 28,
        "description": "Risque élevé : suivi rapproché.",
        "source": "S48, S68"
    },
    {
        "id": "RG17",
        "conditions": {"diag_mais_chenille_legionnaire", "semis_tardif"},
        "conclusion": "reco_semis_precoce",
        "priorite": 25,
        "description": "Les semis tardifs aggravent les attaques.",
        "source": "S47, S48"
    },
    {
        "id": "RG18",
        "conditions": {"diag_mais_striure", "semis_tardif"},
        "conclusion": "reco_semis_precoce",
        "priorite": 25,
        "description": "La pression virale est plus faible en début de saison.",
        "source": "S09"
    },
    {
        "id": "RG19",
        "conditions": {"diag_manioc_pourriture_seche", "parcelle_ancienne_foret"},
        "conclusion": "reco_extirper_souches",
        "priorite": 25,
        "description": "Le champignon persiste sur les racines d’arbres.",
        "source": "S57"
    },
    {
        "id": "RG20",
        "conditions": {"diag_tomate_pourriture_apicale", "arrosage_irregulier"},
        "conclusion": "reco_regulariser_arrosage",
        "priorite": 25,
        "description": "L’arrosage irrégulier limite l’absorption du calcium.",
        "source": "S60, S65"
    },
]

# Chaque diagnostic donne une règle de catégorie et une règle de recommandation.
REGLES_CATEGORIES = [
    {
        "id": "RC" + fiche["numero"],
        "conditions": {diagnostic},
        "conclusion": fiche["categorie"],
        "priorite": 50,
        "description": "Catégorie du problème : " + CATEGORIES[fiche["categorie"]] + ".",
        "source": fiche["source"]
    }
    for diagnostic, fiche in DIAGNOSTICS.items()
]

REGLES_RECOMMANDATIONS = [
    {
        "id": "RR" + fiche["numero"],
        "conditions": {diagnostic},
        "conclusion": diagnostic.replace("diag_", "reco_"),
        "priorite": 30,
        "description": "Conseils propres au problème : " + fiche["nom"] + ".",
        "source": fiche["source"]
    }
    for diagnostic, fiche in DIAGNOSTICS.items()
]

# L'ordre des règles départage les dernières égalités (même priorité, même spécificité).
REGLES = (
    REGLES_ALERTES
    + REGLES_INTERMEDIAIRES
    + REGLES_MAIS
    + REGLES_MANIOC
    + REGLES_TOMATE
    + REGLES_ZONES
    + REGLES_RISQUES
    + REGLES_CATEGORIES
    + REGLES_RECOMMANDATIONS
    + REGLES_CONSEILS
)


# ==================================================
# 8. SOURCES DOCUMENTAIRES
# ==================================================

SOURCES = {
    "D3": "Apports de la contribution 3 citant la FAO, l’IITA, le CIRAD, l’IRAD Cameroun ou PlantVillage sans référence détaillée. À compléter.",
    "S01": "FAO (2018), Fall Armyworm Guidance Note 4 : How to manage FAW, a quick guide for smallholders. https://ges.research.ncsu.edu/wp-content/uploads/2018/10/FAW-How-to-Manage-FAW-Guidance-note-4-Allan-Hruska.pdf",
    "S02": "IPPC / CIMMYT, Survey guidance for Spodoptera frugiperda. https://assets.ippc.int/static/media/uploads/Africa_app/11_survey_guidance_for_spodoptera_frugiperda.pdf",
    "S03": "CIP, Pest Distribution and Risk Atlas for Africa : Maize stalk borer, Busseola fusca. https://cipotato.org/riskatlasforafrica?p=1284",
    "S04": "Infonet-Biovision / icipe, African maize stalkborer. https://infonet-biovision.org/plant_pests/African-maize-stalkborer",
    "S05": "Penn State Extension, Not every spot is the same : identifying corn leaf diseases. https://extension.psu.edu/not-every-spot-is-the-same-identifying-corn-leaf-diseases",
    "S06": "University of Nebraska-Lincoln Extension, EC1867 Corn disease profile I : foliar diseases. https://extensionpubs.unl.edu/publication/ec1867/2011/pdf/view/ec1867-2011.pdf",
    "S07": "University of Minnesota Extension, Corn : spots or streaks on leaves. https://apps.extension.umn.edu/garden/diagnose/plant/vegetable/corn/leavesspotsstreaks.html",
    "S08": "University of Wisconsin, A3879-02 Corn foliar diseases visual quick guide. https://corn.agronomy.wisc.edu/Management/pdfs/A3879-02.pdf",
    "S09": "Shepherd et al. (2010), Maize streak virus : an old and complex ’emerging’ pathogen, Molecular Plant Pathology. [page] https://pmc.ncbi.nlm.nih.gov/articles/PMC6640477",
    "S10": "Iowa State University, IPM 42 Nutrient deficiencies and application injuries in field crops. https://www.agronext.iastate.edu/soilfertility/info/IPM42.pdf",
    "S11": "Kansas State University, MF3028 Diagnosing nutrient deficiencies. https://bookstore.ksre.ksu.edu/pubs/MF3028.pdf",
    "S12": "Yara, Nitrogen deficiency in maize. https://www.yara.co.uk/crop-nutrition/forage-maize/nutrient-deficiencies-maize/nitrogen-deficiency-maize/",
    "S13": "TNAU Agritech Portal, Maize : nitrogen deficiency. https://agritech.tnau.ac.in/agriculture/plant_nutri/maize_nitrogen.html",
    "S14": "University of Missouri Extension, G9069 (phosphore et carence induite en zinc). https://extension.missouri.edu/publications/g9069",
    "S15": "Hillocks & Thresh, Cassava mosaic and cassava brown streak virus diseases in Africa : a comparative guide to symptoms (NRI). https://assets.publishing.service.gov.uk/media/57a08d8140f0b649740018d4/R7563RootsEng.pdf",
    "S16": "Sseruwagi et al. (2004), Methods of surveying CMD and whitefly vector populations, Virus Research (IITA). https://biblio.iita.org/documents/sseruwagi-methods-2004.pdf-541c11e79c55e76e010dd22ba4171e77.pdf",
    "S17": "PlantVillage, Whiteflies on cassava (d’après J. Legg, IITA). https://plantvillage.psu.edu/diseases/2175",
    "S18": "Plantix, Cassava green spider mite (Mononychellus tanajoa). https://plantix.net/en/library/plant-diseases/800045/cassava-green-spider-mite/",
    "S19": "Pacific Pests, Pathogens & Weeds, Cassava green mite (438), d’après CABI. https://apps.lucidcentral.org/ppp_v9/pdf/web_mini/cassava_green_mite_438.pdf",
    "S20": "IITA, IPM Field Guide : Pest control in cassava farms. https://www.iita.org/wp-content/uploads/2016/06/Pest_control_in_cassava_farms.pdf",
    "S21": "IITA, IPM Field Guide : Disease control in cassava farms (Msikita et al.). https://biblio.iita.org/documents/U00ManMsikitaDiseaseNothomDev.pdf-076369f4489dbe608835d4e6f819e693.pdf",
    "S22": "Modder (1994), Control of the variegated grasshopper Zonocerus variegatus on cassava, African Crop Science Journal. https://biblio1.iita.org/handle/20.500.12478/4569",
    "S23": "Defoliation and crop loss in cassava caused by Zonocerus variegatus, Bulletin of Entomological Research. https://www.cambridge.org/core/journals/bulletin-of-entomological-research/article/abs/defoliation-and-consequent-crop-loss-in-cassava-caused-by-the-grasshopper-zonocerus-variegatus-l-orthoptera-pyrgomorphidae-in-southern-nigeria/19B5A5D9BD1D890624728EA8B00DD6FA",
    "S24": "Pacific Pests, Pathogens & Weeds, Cassava brown leaf spot (095). https://apps.lucidcentral.org/pppw_v10/pdf/web_full/cassava_brown_leaf_spot_095.pdf",
    "S25": "Moses et al. (2007), Root rot of cassava in Ghana, Proceedings 13th ISTRC Symposium. https://istrc.net/images/Documents/Symposiums/Thirteenth/p1_moses.pdf",
    "S26": "PlantwisePlus Knowledge Bank, Cassava root rot disease : pest management decision guide. https://plantwiseplusknowledgebank.org/doi/10.1079/PWKB.20207800549",
    "S27": "University of Maryland Extension, Early blight of vegetables. https://extension.umd.edu/resource/early-blight-vegetables",
    "S28": "University of Wisconsin Extension, Early blight. https://hort.extension.wisc.edu/articles/early-blight/",
    "S29": "UMass Extension, Tomato leaf blights / Recognizing tomato blights. https://www.umass.edu/agriculture-food-environment/vegetable/fact-sheets/tomato-leaf-blights",
    "S30": "UC Master Gardeners, Tomato problems (Fusarium wilt). https://class.ucanr.edu/sites/default/files/2022-01/362903.pdf",
    "S31": "UC Cooperative Extension, Tomato disease and insect problems. https://www.ccfruitandnuts.ucanr.edu/sites/default/files/2020-08/332132.pdf",
    "S32": "NC State Extension, Tomato yellow leaf curl virus. https://content.ces.ncsu.edu/tomato-yellow-leaf-curl-virus",
    "S33": "University of Florida IFAS, Tomato yellow leaf curl (U-Scout et IPM). https://plantpath.ifas.ufl.edu/u-scout/tomato/tomato-yellow-leaf-curl.html",
    "S34": "EPPO Global Database, Tuta absoluta datasheet. https://gd.eppo.int/taxon/GNORAB/datasheet",
    "S35": "Agence canadienne d’inspection des aliments, Tuta absoluta fact sheet. https://inspection.canada.ca/en/plant-health/invasive-species/insects/tomato-leafminer/fact-sheet",
    "S36": "NC State Extension, Root-knot nematode of tomato. https://content.ces.ncsu.edu/root-knot-nematode-of-tomato",
    "S37": "Oklahoma State University Extension, Root-knot on tomatoes. https://extension.okstate.edu/programs/digital-diagnostics/plant-diseases/root-knot-on-tomatoes",
    "S38": "UC IPM, Tomato : root-knot nematode. https://ipm.ucanr.edu/agriculture/tomato/root-knot-nematodes/",
    "S39": "University of Maryland Extension, Blossom-end rot of vegetables. https://extension.umd.edu/resource/blossom-end-rot-vegetables",
    "S40": "Rutgers Plant & Pest Advisory, Magnesium deficiency in tomato. https://plant-pest-advisory.rutgers.edu/tag/magnesium-deficiency/",
    "S41": "University of Arizona Extension, Guide to symptoms of plant nutrient deficiencies. https://www.extension.arizona.edu/publication/guide-symptoms-plant-nutrient-deficiencies",
    "S42": "FAO, Le Cameroun en un coup d’œil : les cinq zones agroécologiques. https://www.fao.org/cameroun/notre-bureau/le-cameroun-en-un-coup-d-oeil/fr",
    "S43": "FAO AQUASTAT (2005), Cameroun : zones agro-écologiques et climat. https://openknowledge.fao.org/server/api/core/bitstreams/0fa5e716-4972-46df-a51c-107abbf5f3ea/content",
    "S44": "NC State Extension (Beaufort), What wilting really means : heat stress vs. water needs. https://beaufort.ces.ncsu.edu/2025/07/what-wilting-really-means-heat-stress-vs-water-needs",
    "S45": "University of Maryland Extension, Wilting can be caused by drought or waterlogged soil. https://extension.umd.edu/resource/wilting-vegetable-plants",
    "S46": "Taiz et al., Plant Physiology 6e, Topic 5.1 : symptoms of deficiency in essential minerals. https://learninglink.oup.com/access/content/taiz-plant-physiology-6e-student-resources/taiz-plant-physiology-6e-topic-5-1-symptoms-of-deficiency-in-essential-minerals",
    "S47": "FAO (2018). Gestion intégrée de la chenille légionnaire d’automne sur le maïs. Un guide pour les champs-écoles des producteurs en Afrique. ISBN 978-92-5-130514-0. [page] https://fao-test.atmire.com/bitstreams/8437de84-044a-4fa8-9ce0-7575ece6532d/download",
    "S48": "FAO. Comment gérer la chenille légionnaire d’automne (affiche I7839F). [extrait] https://www.fao.org/3/a-i7839f.pdf",
    "S49": "Mushayi M., Shimelis H., Derera J., Tesfamariam S. A. (2025). Breeding for resistance to maize streak virus: challenges, progress and future directions: a review. Frontiers in Plant Science, 16:1590870. [extrait] https://www.frontiersin.org/articles/10.3389/fpls.2025.1590870/full",
    "S50": "University of Minnesota Extension. Northern corn leaf blight. [extrait] https://extension.umn.edu/corn-pest-management/northern-corn-leaf-blight",
    "S51": "Kleczewski N. (révision Betts A., 2025). Northern Corn Leaf Blight. University of Delaware Cooperative Extension. [extrait] https://udel.edu/academics/colleges/canr/cooperative-extension/fact-sheets/northern-corn-leaf-blight/",
    "S52": "Wise K. Northern Corn Leaf Blight, BP-84-W. Purdue Extension. [extrait] https://www.extension.purdue.edu/extmedia/bp/bp-84-w.pdf",
    "S53": "University of Florida, UF/IFAS Extension. Clé de diagnostic des problèmes du maïs, publication AG201. [page] https://edis.ifas.ufl.edu/publication/AG201",
    "S54": "Kaiser D., McDivitt P. (2021). Scouting for nutrient deficiencies in corn. University of Minnesota Extension. [extrait] https://blog-crop-news.extension.umn.edu/2021/06/scouting-for-nutrient-deficiencies-in.html",
    "S55": "Mississippi State University Extension. Publication P3591 (nutrition du maïs). [extrait] https://extension.msstate.edu/sites/default/files/publications/P3591_web.pdf",
    "S56": "Grain SA (2016). Grain Guide : Macro nutrient element deficiencies in maize, p. 76. [extrait] https://www.grainsa.co.za/grainguide2016/files/assets/basic-html/page-84.html",
    "S57": "PIP/COLEACP (2011). Guide de bonnes pratiques phytosanitaires pour la production de manioc (Manihot esculenta). [page] https://resources.colead.link/fr/system/files/file_fields/2016/02/19/gbpp-manioc-07-2009-13-1-fr.pdf",
    "S58": "Howeler R. H. (CIAT). Fertility Maintenance and Liming of Cassava. CGSpace / CGIAR. [page] https://cgspace.cgiar.org/server/api/core/bitstreams/8aa0d0b8-57ee-4758-9dd6-47afebeb5b63/content",
    "S59": "Imas P., John K. S. Potassium Nutrition of Cassava. e-ifc n° 34, International Potash Institute. [extrait] https://www.ipipotash.org/udocs/e-ifc-34-rf3.pdf",
    "S60": "Clemson University, Home & Garden Information Center. Tomato Diseases. [page] https://hgic.clemson.edu/factsheet/tomato-diseases/",
    "S61": "DeBacco M. (2026). Late Blight of Tomato. University of Connecticut, IPM. [extrait] https://ipm.cahnr.uconn.edu/tomato-late-blight/",
    "S62": "Melanson R. A., Coker C. E. H. (2022). Common Problems with Tomatoes, Publication 2975. Mississippi State University Extension. [page] https://extension.msstate.edu/sites/default/files/publications/P2975_web.pdf",
    "S63": "Camara M., Mbaye A. A., Samba S. A. N., Gueye T., Noba K., Diao S., Cilas C. (2013). Évaluation de la virose du jaunissement et de l’enroulement en cuillère des feuilles de tomate sur divers cultivars au Sénégal. AJST, 12(2), 91-98. [extrait] https://core.ac.uk/download/478332802.pdf",
    "S64": "Sawadogo M. W., Somda I., Nacro S., Legrève A., Verheggen F. (2020). Cinq années d’invasion : impact de Tuta absoluta (Meyrick) sur la production de tomate au Burkina Faso. Tropicultura. [page] https://popups.uliege.be/2295-8010/pdf.php?id=1638",
    "S65": "MacSwan I. C. (rév. 2024). Blossom-end Rot of Tomatoes, FS 139. Oregon State University Extension. [extrait] https://extension.oregonstate.edu/catalog/pub/fs-139-blossom-end-rot-tomatoes",
    "S66": "Purdue University Extension. HO-341-W : Water Management for Vegetable Crops on Small Farms. [extrait] https://ag.purdue.edu/department/hla/extension/extension-publications-library/ext-pubs/ho-341-w.html",
    "S67": "Royal Horticultural Society. Waterlogging and flooding. [extrait] https://www.rhs.org.uk/soil-composts-mulches/waterlogging-flooding",
    "S68": "Cornell University. Managing Tomato Diseases Successfully. [extrait] https://www.vegetables.cornell.edu/?p=2973",
}
