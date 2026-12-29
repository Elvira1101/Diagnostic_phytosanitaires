# API web de PhytoDiag

L'API expose le système expert à un frontend web (React, Angular…). Elle **appelle les modules existants** (`base_faits`, `moteur_inference`, `module_explication`) sans en recopier la logique : la base de connaissances et le moteur restent la seule source de vérité.

## Lancement

```bash
pip install -r requirements.txt
python api.py
```

L'API écoute sur `http://127.0.0.1:5000`. Tests : `python tests_api.py`.

## Principe : une API sans état

Le serveur ne garde aucune session. À chaque appel, le frontend envoie la culture, la zone et **toutes les réponses déjà données**, dans l'ordre. Le serveur reconstruit la base de faits avec les mêmes contrôles que la console : dépendances entre questions, contradictions et combinaisons inhabituelles.

Corps commun aux appels `POST` :

```json
{
  "culture": "culture_tomate",
  "zone": "zone_hauts_plateaux_ouest",
  "reponses": [
    {"fait": "saison_pluies", "reponse": "oui"},
    {"fait": "temperature_elevee", "reponse": "non"},
    {"fait": "humidite_elevee", "reponse": "inconnu"}
  ]
}
```

- `zone` : un identifiant de zone, ou `null` (« Je ne sais pas »).
- `reponse` : `"oui"`, `"non"` ou `"inconnu"`. Une réponse inconnue n'ajoute aucun fait.
- Options d'une réponse, après un code 409 :
  - `"remplacer": true` : la nouvelle réponse remplace l'ancienne qui la contredisait ;
  - `"confirme": true` : l'utilisateur confirme une combinaison inhabituelle.

## Endpoints

| Méthode | Adresse | Rôle |
| --- | --- | --- |
| GET | `/api/sante` | État de l'API et taille de la base. |
| GET | `/api/config` | Cultures, zones et catégories, pour les premiers écrans. |
| POST | `/api/questionnaire` | Question suivante à poser, numéro et nombre estimé de questions. |
| POST | `/api/diagnostic` | Chaînage avant : diagnostics, hypothèses, recommandations, trace. |
| POST | `/api/explication` | Justification d'une conclusion (`cible`), ou de tout le raisonnement si `cible` est absente. |
| GET | `/api/sources/<code>` | Référence complète d'une source (ex. `S01`). |

### POST `/api/questionnaire`

Réponse `200` :

```json
{
  "termine": false,
  "question": {"fait": "taches_feuilles", "theme": "Taches et lésions sur les feuilles",
               "texte": "Y a-t-il des taches ou des lésions sur les feuilles ?", "depend_de": null},
  "numero": 7,
  "total_estime": 40,
  "reponses": [{"fait": "saison_pluies", "reponse": "oui", "question": "Sommes-nous actuellement en saison des pluies ?"}]
}
```

Quand `termine` vaut `true`, `question` vaut `null` : le frontend appelle alors `/api/diagnostic`.

Réponse `409` (réponse à faire corriger ou confirmer) :

```json
{"erreur": "Cette réponse contredit une réponse précédente.", "type": "contradiction",
 "position": 8, "fait": "sol_engorge",
 "conflits": [{"fait": "sol_sec", "libelle": "…", "question": "Le sol est-il sec en profondeur… ?", "reponse": "oui"}]}
```

`type` vaut `"contradiction"` (proposer de modifier ou de remplacer) ou `"alerte"` (champ `message` à afficher, puis demander confirmation). `position` est l'indice de la réponse en cause dans `reponses`.

### POST `/api/diagnostic`

Champs principaux de la réponse :

- `diagnostics` : liste de fiches `{id, nom, categorie, categorie_nom, cause, recommandations[], chaine[], references[]}` ;
- `hypotheses` : problèmes suspectés mais non confirmés, avec `pistes`. Chaque piste est une liste de faits qui suffiraient à confirmer l'hypothèse, avec la question correspondante, ou `questions` (les questions sans réponse qui permettraient de l'établir) si le fait est déduit ;
- `recommandations` : `{id, texte, urgent}` dans l'ordre de déduction (`urgent` pour les alertes à afficher en bandeau) ;
- `informations_suffisantes` : `false` si aucun diagnostic n'est confirmé ;
- `constats`, `faits_initiaux`, `suspicion_bacterienne` ;
- `regles_activees` : la trace complète du chaînage avant, `{id, type, priorite, conditions[], conclusion, description, sources[]}`.

### POST `/api/explication`

Même corps, plus `"cible": "diag_tomate_mildiou"`. La réponse contient :

- `observations` : les faits de départ utilisés, avec la question et la réponse (« Ce que vous avez observé ») ;
- `deductions` : les règles intermédiaires et les hypothèses (« Ce que le système en déduit ») ;
- `conclusion` : la ou les règles de diagnostic ;
- `regles` : toute la chaîne, pour le détail repliable ;
- `references` : les sources citées.

## Frontend

En développement, le frontend (Vite, port 5173) appelle l'API sur le port 5000 : les en-têtes CORS sont déjà envoyés. Pour limiter l'accès à une seule origine, définissez la variable d'environnement `PHYTODIAG_ORIGINE` (ex. `http://localhost:5173`).

En production, compilez le frontend dans `frontend/dist` : `python api.py` servira alors l'application et l'API à la même adresse.
