import { useCallback, useEffect, useState } from 'react'
import { lireConfig } from './api.js'
import { Page, Panne } from './composants.jsx'
import Accueil from './ecrans/Accueil.jsx'
import CultureZone from './ecrans/CultureZone.jsx'
import Observations from './ecrans/Observations.jsx'
import Resultats from './ecrans/Resultats.jsx'
import Explication from './ecrans/Explication.jsx'

const CLE = 'phytodiag'
const VIDE = { ecran: 'accueil', culture: null, zone: null, reponses: [], cible: null, aRevoir: null }

function etatInitial() {
  try {
    return { ...VIDE, ...JSON.parse(sessionStorage.getItem(CLE)) }
  } catch {
    return VIDE
  }
}

export default function App() {
  const [etat, setEtat] = useState(etatInitial)
  const [config, setConfig] = useState(null)
  const [erreur, setErreur] = useState(null)

  const charger = useCallback(() => {
    setErreur(null)
    lireConfig().then(setConfig, setErreur)
  }, [])
  useEffect(charger, [charger])

  // Le dossier survit à une actualisation de la page.
  useEffect(() => {
    try { sessionStorage.setItem(CLE, JSON.stringify(etat)) } catch { /* stockage indisponible */ }
  }, [etat])
  useEffect(() => { window.scrollTo(0, 0) }, [etat.ecran])

  const changer = useCallback((nouveau) => setEtat((ancien) => ({ ...ancien, ...nouveau })), [])
  const accueil = () => changer({ ecran: 'accueil' })
  const recommencer = () => setEtat({ ...VIDE, ecran: 'culture' })

  if (etat.ecran === 'accueil') {
    return <Accueil enCours={etat.reponses.length > 0} surDebut={recommencer}
      surReprise={() => changer({ ecran: 'observations' })} />
  }

  const etape = { culture: 1, observations: 2 }[etat.ecran] || 3
  const props = { etat, config, changer, recommencer, accueil }

  return (
    <Page etape={etape} surAccueil={accueil}>
      {erreur ? <Panne erreur={erreur} surReessai={charger} />
        : !config ? <p className="attente" role="status">Chargement…</p>
        : etat.ecran === 'culture' ? <CultureZone {...props} />
        : etat.ecran === 'observations' ? <Observations {...props} />
        : etat.ecran === 'explication' ? <Explication {...props} />
        : <Resultats {...props} />}
    </Page>
  )
}
