import { useEffect } from 'react'
import { Icone, ImageCulture, Marque, photo } from '../composants.jsx'

// Relief : l'aliment flotte au-dessus de son ombre et s'incline vers la souris.
function incliner(e) {
  const cadre = e.currentTarget.getBoundingClientRect()
  const x = (e.clientX - cadre.left) / cadre.width - 0.5
  const y = (e.clientY - cadre.top) / cadre.height - 0.5
  e.currentTarget.style.setProperty('--ry', `${x * 36}deg`)
  e.currentTarget.style.setProperty('--rx', `${y * -28}deg`)
}
function redresser(e) {
  e.currentTarget.style.removeProperty('--ry')
  e.currentTarget.style.removeProperty('--rx')
}

export default function Accueil({ enCours, surDebut, surReprise }) {
  useEffect(() => {
    const touche = (e) => {
      if (e.key === 'Enter' && e.target.tagName !== 'BUTTON') (enCours ? surReprise : surDebut)()
    }
    window.addEventListener('keydown', touche)
    return () => window.removeEventListener('keydown', touche)
  })
  const fond = photo('accueil')

  return (
    <main className="accueil">
      {fond && <img className="accueil-fond" src={fond} alt="" />}
      <div className="accueil-contenu">
        <Marque />
        <h1>Bienvenue sur PhytoDiag</h1>
        <p>Un assistant qui vous aide à comprendre ce qui affecte vos cultures de maïs, de manioc et de tomate.
          Décrivez simplement ce que vous observez au champ : PhytoDiag analyse vos réponses, propose un
          diagnostic et vous conseille les actions à mener.</p>
        <ul className="accueil-cultures">
          {[['mais', 'Maïs'], ['manioc', 'Manioc'], ['tomate', 'Tomate']].map(([id, nom]) => (
            <li key={id} onPointerMove={incliner} onPointerLeave={redresser} onPointerCancel={redresser}>
              <div className="relief"><span className="relief-ombre" /><ImageCulture culture={id} ecran="accueil" /></div>
              {nom}
            </li>
          ))}
        </ul>
        {enCours && <button className="bouton principal grand" onClick={surReprise}>Reprendre le diagnostic <Icone nom="droite" /></button>}
        <button className={'bouton grand ' + (enCours ? 'clair' : 'principal')} onClick={surDebut}>
          {enCours ? 'Nouveau diagnostic' : <>Commencer le diagnostic <Icone nom="droite" /></>}
        </button>
        <small className="astuce-clavier">ou appuyez sur Entrée</small>
      </div>
    </main>
  )
}
