// Appels à l'API Flask. L'API est sans état : on renvoie toutes les réponses à chaque appel.

export class ErreurApi extends Error {
  constructor(message, statut, details = {}) {
    super(message)
    this.statut = statut
    this.details = details
  }
}

async function appeler(adresse, corps) {
  const options = corps && {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(corps),
  }
  let reponse
  try {
    reponse = await fetch('/api/' + adresse, options)
  } catch {
    throw new ErreurApi('Le serveur ne répond pas.', 0)
  }
  const donnees = await reponse.json().catch(() => null)
  if (!reponse.ok || !donnees) {
    throw new ErreurApi(donnees?.erreur || 'Le serveur ne répond pas.', reponse.status, donnees || {})
  }
  return donnees
}

function corps({ culture, zone, reponses }) {
  return {
    culture,
    zone: zone || null,
    reponses: reponses.map(({ fait, reponse, confirme }) => ({ fait, reponse, ...(confirme && { confirme }) })),
  }
}

export const lireConfig = () => appeler('config')
export const lireQuestionnaire = (dossier) => appeler('questionnaire', corps(dossier))
export const lireDiagnostic = (dossier) => appeler('diagnostic', corps(dossier))
export const lireExplication = (dossier, cible) =>
  appeler('explication', { ...corps(dossier), ...(cible && { cible }) })
