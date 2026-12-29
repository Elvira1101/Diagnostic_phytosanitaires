import { useCallback, useEffect, useRef, useState } from 'react'
import { lireQuestionnaire } from '../api.js'
import { Icone, Panne, zoneCourte } from '../composants.jsx'
import { LIBELLES_REPONSE, oublier, parRang, repondre } from '../reponses.js'

const CHOIX = [
  { valeur: 'oui', touche: 'o', icone: 'coche' },
  { valeur: 'non', touche: 'n', icone: 'croix' },
  { valeur: 'inconnu', touche: 's' },
]

export default function Observations({ etat, config, changer }) {
  const { culture, zone, reponses, aRevoir } = etat
  const [suite, setSuite] = useState(null)        // réponse de /questionnaire
  const [conflit, setConflit] = useState(null)    // { question, valeur, liste, details }
  const [erreur, setErreur] = useState(null)
  const [occupe, setOccupe] = useState(false)
  const verrou = useRef(false)
  const titre = useRef(null)

  const triees = parRang(reponses)
  const question = aRevoir || suite?.question
  const position = aRevoir ? triees.findIndex((r) => r.fait === aRevoir.fait) : -1
  const precedente = position >= 0 ? triees[position - 1] : triees.at(-1)

  // Envoie une liste de réponses ; elle n'est gardée que si l'API l'accepte.
  const envoyer = useCallback(async (liste, essai) => {
    if (verrou.current) return
    verrou.current = true
    setOccupe(true)
    setErreur(null)
    try {
      const donnees = await lireQuestionnaire({ culture, zone, reponses: liste })
      setSuite(donnees)
      setConflit(null)
      if (essai) {
        const finir = donnees.termine || essai.retour
        changer({ reponses: liste, aRevoir: null, ...(finir && { ecran: 'resultats' }) })
        titre.current?.focus({ preventScroll: true })
      }
    } catch (e) {
      if (e.statut === 409 && essai) setConflit({ ...essai, liste, details: e.details })
      else setErreur(e)
    } finally {
      verrou.current = false
      setOccupe(false)
    }
  }, [culture, zone, changer])

  // Première question, ou reprise après une actualisation.
  // eslint-disable-next-line react-hooks/exhaustive-deps
  useEffect(() => { envoyer(reponses) }, [envoyer])

  const choisir = useCallback((valeur) => {
    if (!question) return
    const { fait, texte, theme, depend_de } = question
    envoyer(repondre(reponses, { fait, texte, theme, depend_de }, valeur),
      { question, valeur, retour: question.retour })
  }, [question, reponses, envoyer])

  const revoir = (r) => { setConflit(null); setErreur(null); changer({ aRevoir: r }) }

  const accepter = () => {
    const { question: q, valeur, retour, liste, details } = conflit
    const nouvelle = details.type === 'alerte'
      ? liste.map((r) => (r.fait === details.fait ? { ...r, confirme: true } : r))
      : oublier(liste, details.conflits.map((c) => c.fait.replace(/^non_/, '')))
    envoyer(nouvelle, { question: q, valeur, retour })
  }

  useEffect(() => {
    const touche = (e) => {
      if (e.ctrlKey || e.metaKey || e.altKey || e.repeat || conflit) return
      const choix = CHOIX.find((c) => c.touche === e.key.toLowerCase())
      if (choix) choisir(choix.valeur)
    }
    window.addEventListener('keydown', touche)
    return () => window.removeEventListener('keydown', touche)
  }, [choisir, conflit])

  const nomCulture = config.cultures.find((c) => c.id === culture)?.nom
  const nomZone = config.zones.find((z) => z.id === zone)?.nom
  const actuelle = conflit?.valeur ?? aRevoir?.reponse

  return (
    <>
      <div className="contexte">
        <span className="puce verte"><Icone nom="feuille" taille={14} />{nomCulture}</span>
        <span className="puce"><Icone nom="lieu" taille={14} />{nomZone ? zoneCourte(nomZone) : 'Zone non précisée'}</span>
        <button className="lien" onClick={() => changer({ ecran: 'culture', aRevoir: null })}>Modifier</button>
      </div>

      <div className="colonnes">
        <div className="pile">
          {erreur && <Panne erreur={erreur} surReessai={() => envoyer(reponses)} />}
          {question && (
            <section className="carte question" aria-busy={occupe}>
              <div className="question-tete">
                <strong>{question.theme || 'À vérifier'}</strong>
                <span>{aRevoir ? 'Réponse à revoir' : `Question ${suite.numero} sur ${suite.total_estime}`}</span>
              </div>
              {suite && <progress value={reponses.length} max={suite.total_estime || 1} aria-label="Avancement du questionnaire" />}
              <h1 ref={titre} tabIndex={-1} aria-live="polite">{question.texte}</h1>
              <p>Observez plusieurs plants avant de répondre. En cas de doute, choisissez « Je ne sais pas ».</p>
              <div className="choix">
                {CHOIX.map(({ valeur, touche, icone }) => (
                  <button key={valeur} className={`reponse ${valeur}`} aria-pressed={actuelle === valeur}
                    disabled={occupe} onClick={() => choisir(valeur)}>
                    {icone && <Icone nom={icone} />}{LIBELLES_REPONSE[valeur]}<kbd>{touche.toUpperCase()}</kbd>
                  </button>
                ))}
              </div>
              <div className="question-pied">
                <button className="bouton clair" disabled={!precedente} onClick={() => revoir(precedente)}>
                  <Icone nom="gauche" /> Question précédente
                </button>
                {aRevoir && !suite?.termine && !aRevoir.retour &&
                  <button className="lien" onClick={() => revoir(null)}>Revenir à la question en cours</button>}
                <button className="lien" onClick={() => changer({ ecran: 'resultats', aRevoir: null })}>Terminer et voir le résultat</button>
              </div>
            </section>
          )}
          {!question && suite?.termine && (
            <section className="carte vide">
              <h1>Toutes les questions ont une réponse</h1>
              <p>Cliquez sur une réponse pour la modifier, ou passez au résultat.</p>
              <button className="bouton principal" onClick={() => changer({ ecran: 'resultats' })}>Voir le résultat <Icone nom="droite" /></button>
            </section>
          )}
          {!question && !suite && !erreur && <p className="attente" role="status">Chargement…</p>}

          {conflit && (
            <div className="bandeau verifier" role="alert">
              <Icone nom="attention" />
              <div>
                {conflit.details.type === 'alerte' ? <p>{conflit.details.message} Confirmez-vous cette réponse ?</p> : (
                  <>
                    <p>Cette réponse contredit une réponse précédente. Vous avez déjà indiqué :</p>
                    <ul>{conflit.details.conflits.map((c) => (
                      <li key={c.fait}>{c.question || c.libelle} <strong>{LIBELLES_REPONSE[c.reponse]}</strong></li>
                    ))}</ul>
                  </>
                )}
                <div className="actions-ligne">
                  <button className="bouton ambre" disabled={occupe} onClick={accepter}>
                    {conflit.details.type === 'alerte' ? 'Oui, je confirme' : 'Remplacer l’ancienne réponse'}
                  </button>
                  <button className="bouton clair" onClick={() => setConflit(null)}>Changer ma réponse</button>
                </div>
              </div>
            </div>
          )}
        </div>

        <aside className="carte reponses">
          <h2>Vos réponses</h2>
          {triees.length === 0 ? <p>Elles s’afficheront ici au fur et à mesure.</p> : (
            <>
              <p>Cliquez sur une réponse pour la modifier.</p>
              <ul>
                {[...triees].reverse().map((r) => (
                  <li key={r.fait}>
                    <button onClick={() => revoir(r)} aria-current={aRevoir?.fait === r.fait || undefined}>
                      <span>{r.texte}</span><span className={`etiquette ${r.reponse}`}>{LIBELLES_REPONSE[r.reponse]}</span>
                    </button>
                  </li>
                ))}
              </ul>
            </>
          )}
          <p className="note">Les questions de détail n’apparaissent que si vous avez répondu « oui » à la question principale.</p>
        </aside>
      </div>
    </>
  )
}
