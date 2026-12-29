import { useEffect, useState } from 'react'
import { lireDiagnostic } from '../api.js'
import { Icone, Panne, zoneCourte } from '../composants.jsx'

// Une piste est une liste de faits à réunir ; ceux qui correspondent à une question
// peuvent être renseignés directement.
function Piste({ piste, surReponse }) {
  return (
    <li>
      {piste.map((f) => (
        <div key={f.fait} className="piste">
          <span className={f.question ? '' : 'fait-deduit'}>{f.question ? <>{f.question} <em>(réponse attendue : {f.reponse})</em></> : f.libelle}</span>
          {f.question && <button className="bouton ambre" onClick={() => surReponse(f)}>Répondre</button>}
          {f.questions?.length > 0 && (
            <ul className="questions-utiles">
              {f.questions.map((q) => (
                <li key={q.fait}><button className="lien" onClick={() => surReponse(q)}>{q.question}</button></li>
              ))}
            </ul>
          )}
        </div>
      ))}
    </li>
  )
}

export default function Resultats({ etat, changer, recommencer }) {
  const { culture, zone, reponses } = etat
  const [donnees, setDonnees] = useState(null)
  const [erreur, setErreur] = useState(null)
  const [essai, setEssai] = useState(0)

  useEffect(() => {
    let actif = true
    setErreur(null)
    lireDiagnostic({ culture, zone, reponses })
      .then((d) => actif && setDonnees(d), (e) => actif && setErreur(e))
    return () => { actif = false }
  }, [culture, zone, reponses, essai])

  if (erreur) return <Panne erreur={erreur} surReessai={() => setEssai(essai + 1)} />
  if (!donnees) return <p className="attente" role="status">Analyse de vos réponses…</p>

  const { diagnostics, hypotheses, constats, recommandations } = donnees
  const modifier = () => changer({ ecran: 'observations', aRevoir: null })
  const expliquer = (cible) => changer({ ecran: 'explication', cible })
  const repondreA = (f) => {
    const fait = f.fait.replace(/^non_/, '')
    const connue = reponses.find((r) => r.fait === fait)
    changer({ ecran: 'observations', aRevoir: { ...(connue || { fait, texte: f.question, depend_de: null }), retour: true } })
  }

  const urgences = recommandations.filter((r) => r.urgent)
  const dejaDits = new Set(diagnostics.flatMap((d) => d.recommandations))
  const generaux = [...new Set(recommandations.filter((r) => !r.urgent && !dejaDits.has(r.texte)).map((r) => r.texte))]

  return (
    <>
      <p className="fil">{[donnees.culture.nom, donnees.zone && zoneCourte(donnees.zone.nom), new Date().toLocaleDateString('fr-FR')].filter(Boolean).join(' · ')}</p>
      <h1>Résultat du diagnostic</h1>
      {urgences.map((r) => (
        <div key={r.texte} className="bandeau urgent" role="alert"><Icone nom="attention" /><p>{r.texte}</p></div>
      ))}

      <div className="colonnes">
        <div className="pile">
          {diagnostics.map((d) => (
            <article key={d.id} className="carte diagnostic">
              <span className={`badge ${d.categorie}`}>{d.categorie_nom}</span>
              <h2>{d.nom}</h2>
              <p className="cause">{d.cause}</p>
              <h3>Que faire</h3>
              <ol>{d.recommandations.map((texte) => <li key={texte}>{texte}</li>)}</ol>
              <button className="bouton clair" onClick={() => expliquer(d.id)}><Icone nom="aide" /> Pourquoi ce diagnostic ?</button>
            </article>
          ))}

          {diagnostics.length === 0 && (
            <section className="carte vide">
              <span className="vide-image"><Icone nom="loupe" taille={44} /></span>
              <h2>Aucun diagnostic confirmé</h2>
              <p>Les informations fournies ne suffisent pas pour conclure.
                {hypotheses.length > 0 && ' Répondez aux questions « À vérifier » pour affiner le résultat.'}</p>
              <button className="bouton principal" onClick={modifier}><Icone nom="loupe" /> Modifier les réponses</button>
            </section>
          )}

          {diagnostics.length === 0 && constats.length > 0 && (
            <section className="carte">
              <h2>Ce que le système a compris</h2>
              <ul className="liste">{constats.map((c) => <li key={c.fait}>{c.libelle}</li>)}</ul>
            </section>
          )}

          {donnees.suspicion_bacterienne && diagnostics.length > 0 && (
            <section className="carte">
              <h2>Suspicion de maladie bactérienne</h2>
              <p>Vos observations font aussi penser à une maladie bactérienne, que ce système ne diagnostique pas précisément.</p>
              <button className="bouton clair" onClick={() => expliquer('suspicion_bacterienne')}><Icone nom="aide" /> Pourquoi cette suspicion ?</button>
            </section>
          )}

          {generaux.length > 0 && (
            <section className="carte conseils">
              <h2>Conseils généraux</h2>
              <ul className="liste">{generaux.map((texte) => <li key={texte}>{texte}</li>)}</ul>
            </section>
          )}
        </div>

        <aside className="pile">
          {hypotheses.length > 0 && (
            <section className="carte a-verifier">
              <h2><Icone nom="info" /> À vérifier</h2>
              {hypotheses.map((h) => (
                <div key={h.id} className="hypothese">
                  <h3>{h.nom}</h3>
                  {h.pistes.length === 0
                    ? <p>Vos observations écartent les confirmations connues.</p>
                    : <><p>{h.pistes.length > 1 ? 'Un seul de ces éléments suffirait à confirmer :' : 'Il manque :'}</p>
                      <ul>{h.pistes.map((p) => <Piste key={p.map((f) => f.fait).join()} piste={p} surReponse={repondreA} />)}</ul></>}
                </div>
              ))}
            </section>
          )}
          <section className="carte actions">
            <h2>Actions</h2>
            {donnees.regles_activees.length > 0 &&
              <button className="bouton doux" onClick={() => expliquer(null)}><Icone nom="arbre" /> Comment le système a raisonné</button>}
            <button className="bouton doux" onClick={modifier}><Icone nom="reglages" /> Modifier mes réponses</button>
            <button className="bouton doux" onClick={() => window.print()}><Icone nom="document" /> Exporter le rapport (PDF)</button>
            <button className="bouton principal" onClick={recommencer}><Icone nom="relancer" /> Nouveau diagnostic</button>
          </section>
          <p className="note">Outil d’aide à la décision. Faites confirmer le diagnostic par le MINADER ou l’IRAD.</p>
        </aside>
      </div>
    </>
  )
}
