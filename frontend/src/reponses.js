// Opérations sur la liste des réponses.
// Chaque réponse : { fait, reponse, texte, theme, depend_de, rang, confirme }
// La réponse la plus récente est toujours en fin de liste : l'API signale alors
// un conflit sur elle, jamais sur une réponse plus ancienne. « rang » garde
// l'ordre du questionnaire pour l'affichage.

export const LIBELLES_REPONSE = { oui: 'Oui', non: 'Non', inconnu: 'Je ne sais pas' }

// Retire les questions de détail qui dépendent d'un fait, de proche en proche.
function sansDetails(reponses, fait) {
  return reponses
    .filter((r) => r.depend_de === fait)
    .reduce((reste, detail) => sansDetails(reste.filter((r) => r.fait !== detail.fait), detail.fait), reponses)
}

export function repondre(reponses, question, reponse, confirme = false) {
  const ancienne = reponses.find((r) => r.fait === question.fait)
  let reste = reponses.filter((r) => r.fait !== question.fait)
  if (reponse !== 'oui') reste = sansDetails(reste, question.fait)
  const rang = ancienne?.rang ?? Math.max(0, ...reponses.map((r) => r.rang)) + 1
  return [...reste, { ...question, reponse, rang, confirme }]
}

// L'utilisateur préfère la nouvelle réponse : les anciennes en conflit deviennent inconnues.
export function oublier(reponses, faits) {
  return faits.reduce(
    (liste, fait) =>
      sansDetails(liste, fait).map((r) => (r.fait === fait ? { ...r, reponse: 'inconnu', confirme: false } : r)),
    reponses,
  )
}

export const parRang = (reponses) => [...reponses].sort((a, b) => a.rang - b.rang)
