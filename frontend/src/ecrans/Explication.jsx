import { useEffect, useState } from 'react'
import { lireDiagnostic, lireExplication } from '../api.js'
import { Icone, Panne } from '../composants.jsx'
import { LIBELLES_REPONSE } from '../reponses.js'

const TYPES = {
  alerte: 'Alerte', intermediaire: 'Intermédiaire', hypothese: 'Hypothèse', diagnostic: 'Diagnostic', zone: 'Zone',
  risque: 'Risque', categorie: 'Catégorie', recommandation: 'Recommandation', autre: 'Autre',
}

function Reference({ texte }) {
  return texte.split(/(https?:\/\/\S+)/).map((bout, i) =>
    i % 2 ? <a key={i} href={bout} target="_blank" rel="noreferrer">{bout}</a> : bout)
}

function Etape({ icone, ton, titre, children }) {
  return (
    <li className={ton}>
      <span className="jalon"><Icone nom={icone} taille={16} /></span>
      <section className="carte"><h2>{titre}</h2>{children}</section>
    </li>
  )
}

export default function Explication({ etat, changer }) {
  const { culture, zone, reponses, cible } = etat
  const [donnees, setDonnees] = useState(null)
  const [erreur, setErreur] = useState(null)
  const [essai, setEssai] = useState(0)

  useEffect(() => {
    let actif = true
    const dossier = { culture, zone, reponses }
    setErreur(null)
    Promise.all([lireExplication(dossier, cible), lireDiagnostic(dossier)]).then(
      ([explication, { diagnostics }]) => actif && setDonnees({
        ...explication, noms: Object.fromEntries(diagnostics.map((d) => [d.id, d.nom])),
      }),
      (e) => actif && setErreur(e))
    return () => { actif = false }
  }, [culture, zone, reponses, cible, essai])

  const retour = <button className="lien" onClick={() => changer({ ecran: 'resultats' })}><Icone nom="gauche" taille={14} /> Retour aux résultats</button>
  if (erreur) return <div className="explication">{retour}<Panne erreur={erreur} surReessai={() => setEssai(essai + 1)} /></div>
  if (!donnees) return <p className="attente" role="status">Chargement…</p>

  const nom = cible && (donnees.noms[cible] || donnees.cible.libelle)
  // Les recommandations sont des conseils, pas des déductions sur la plante.
  const deductions = donnees.deductions.filter((r) => !['recommandation', 'categorie'].includes(r.type))

  return (
    <div className="explication">
      {retour}
      <h1>{nom ? `Pourquoi « ${nom} » ?` : 'Comment le système a raisonné'}</h1>
      <ol className="parcours">
        <Etape icone="oeil" titre="Ce que vous avez observé">
          <ul className="liste">
            {donnees.observations.map((o) => (
              <li key={o.fait}>{o.question ? <>{o.question} <strong>{LIBELLES_REPONSE[o.reponse]}</strong></> : o.libelle}</li>
            ))}
          </ul>
        </Etape>
        {deductions.length > 0 && (
          <Etape icone="idee" ton="ambre" titre="Ce que le système en déduit">
            {deductions.map((r) => <p key={r.id}>{r.description}</p>)}
          </Etape>
        )}
        {donnees.conclusion.map((r) => (
          <Etape key={r.id} icone="coche" ton="vert" titre={`Conclusion : ${donnees.noms[r.conclusion] || r.conclusion_libelle}`}>
            <p>{r.description}</p>
          </Etape>
        ))}
      </ol>

      <details className="regles">
        <summary>Voir le détail des règles ({donnees.regles.length}) <Icone nom="chevron" /></summary>
        {donnees.regles.map((r) => (
          <article key={r.id} className="carte">
            <div className="regle-tete"><code>{r.id}</code><span className={`type ${r.type}`}>{TYPES[r.type]}</span><span>priorité {r.priorite}</span></div>
            <pre>SI {r.conditions.join(' ET ')} ALORS {r.conclusion}</pre>
            {r.sources.length > 0 && <p>Source : {r.sources.join(', ')}</p>}
          </article>
        ))}
      </details>

      {donnees.references.length > 0 && (
        <details className="regles">
          <summary>Sources documentaires ({donnees.references.length}) <Icone nom="chevron" /></summary>
          <ul className="carte references">{donnees.references.map((t) => <li key={t}><Reference texte={t} /></li>)}</ul>
        </details>
      )}
    </div>
  )
}
