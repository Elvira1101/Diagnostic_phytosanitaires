# Système expert d'aide au diagnostic phytosanitaire

Système expert en Python (bibliothèque standard uniquement, sans dépendance externe) conçu pour aider au diagnostic des problèmes phytosanitaires et abiotiques sur **trois cultures agricoles** (**Maïs**, **Manioc**, **Tomate**) dans le contexte des **cinq zones agro-écologiques du Cameroun**.

---

## Commandes de lancement

Depuis le dossier du projet :

- **Lancer le système expert (mode interactif en ligne de commande)** :

```bash
python main.py
```

- **Lancer la suite de tests (`28` tests, dont les scénarios `T1` à `T8`)** :

```bash
python tests.py
```

> **Prérequis** : Python 3.10+ (utilise les expressions d'affectation `:=`, `dict | dict`, `str.removeprefix`). Aucune installation de paquet tiers n'est requise.

---

## Architecture du projet

| Fichier | Rôle |
| --- | --- |
| [main.py](main.py) | Point d'entrée : orchestre la boucle de diagnostic interactif (`effectuer_diagnostic`) et la relance. |
| [base_connaissances.py](base_connaissances.py) | Base de connaissances purement déclarative : cultures, zones, catégories, questionnaire, groupes d'incompatibilité, diagnostics, recommandations, règles de production et sources documentaires. |
| [base_faits.py](base_faits.py) | Base de faits : filtrage dynamique des questions (`questions_a_poser`), gestion des réponses (`oui` / `non` / `inconnu`), négations (`non_`), dépendances (`depend_de`), détection des conflits (`trouver_conflits`) et alertes sur combinaisons inhabituelles (`trouver_alerte`). |
| [moteur_inference.py](moteur_inference.py) | Moteur d'inférence indépendant du domaine : chaînage avant (`chainage_avant`), filtrage des règles applicables et cohérentes (`regles_applicables`), résolution de conflits (`choisir_regle`). |
| [module_explication.py](module_explication.py) | Module d'explication : traduction lisible des faits (`libelle`), formatage des règles (`decrire_regle`), remontée de la chaîne de raisonnement (`chaine_raisonnement`), références bibliographiques (`references`) et pistes de confirmation (`pistes_confirmation` avec `est_exclu`). |
| [interface.py](interface.py) | Interface console : saisie des choix et observations, gestion interactive des alertes et contradictions, affichage des règles activées, diagnostics, recommandations et justifications détaillées. |
| [tests.py](tests.py) | Suite de tests unitaires et scénarios de validation (`T1` à `T8`, intégrité de la base de connaissances, cohérence des faits, explications et exécution complète). |

---

## Fonctionnement du système

1. **Acquisition des faits** :
   - Choix de la culture (`culture_mais`, `culture_manioc`, `culture_tomate`) et de la zone agro-écologique (`5` zones ou « Je ne sais pas »).
   - Questionnaire adapté à la culture et aux symptômes déjà observés (`depend_de`). Les réponses acceptées sont `o` / `oui`, `n` / `non` et `i` / `inconnu` (ou Entrée).
   - Contrôle de cohérence en temps réel : une information inconnue n'est jamais considérée comme fausse ; les contradictions sont bloquées (avec possibilité de remplacer l'ancienne réponse) et les combinaisons rares demandent confirmation.
2. **Raisonnement par chaînage avant** :
   - À chaque cycle, `regles_applicables` sélectionne les règles dont toutes les conditions sont vraies, dont la conclusion est nouvelle et ne contredit aucun fait connu.
   - `choisir_regle` départage les règles applicables par **priorité décroissante**, puis par **spécificité** (nombre de conditions), puis par **ordre dans la base**.
3. **Restitution et explication** :
   - Affichage de la base de faits initiale, de la trace des règles activées, des diagnostics retenus (parmi `5` catégories : maladie fongique, maladie virale, ravageur, carence nutritionnelle, stress hydrique) et des recommandations associées.
   - En cas d'informations insuffisantes, affichage des constats établis, des hypothèses suspectées et des pistes de confirmation encore possibles.
   - Sur demande, justification détaillée étape par étape avec les sources documentaires.

---

## Contenu actuel de la base de connaissances

- **Cultures** : `3` (`Maïs`, `Manioc`, `Tomate`)
- **Zones agro-écologiques** : `5` (Soudano-sahélienne, Hautes savanes guinéennes, Hauts plateaux de l'Ouest, Forêt humide monomodale, Forêt humide bimodale)
- **Questions** : `92`
- **Diagnostics** : `37`
- **Règles de production** : `278` (alertes `RB`, intermédiaires `RI`, par culture `RH`/`RD`, zones/générales `RZ`, risques `RP`, catégories `RC`, recommandations `RR`/`RG`)
- **Sources documentaires** : `69` (`D3`, `S01` à `S68`)

---

## Interface web

L'interface web (React) suit la maquette « PhytoDiag » et passe par l'API Flask (détails dans [API.md](API.md)). Il faut Node.js 20+ pour la compiler.

```bash
pip install -r requirements.txt
cd frontend
npm install
npm run build
cd ..
python api.py
```

L'application est alors sur `http://127.0.0.1:5000`. Pour développer l'interface, laissez `python api.py` tourner et lancez `npm run dev` dans `frontend/`.

Photos : elles sont dans `frontend/src/assets/`, une par culture et par écran (`accueil-mais.webp`, détourée sur fond transparent, pour l'accueil ; `choix-mais.jpg` pour le choix de la culture, etc.). Un fond d'accueil `accueil.jpg` est possible. Recompilez après un changement. Sans photo, un dessin est affiché.
