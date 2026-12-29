import { Icone, ImageCulture } from '../composants.jsx'

// Schéma simplifié des cinq zones agro-écologiques (repère visuel, pas une carte exacte).
const FORMES = {
  zone_soudano_sahelienne: { d: 'M96 6l14 10 4 26 14 22-10 14-34-4-4-18 12-20z', x: 104, y: 56, n: 'I' },
  zone_hautes_savanes: { d: 'M80 78l40 5 10 30-24 14-42-4-8-18z', x: 94, y: 108, n: 'II' },
  zone_hauts_plateaux_ouest: { d: 'M52 104l10 22-8 22-22-4-2-22z', x: 45, y: 131, n: 'III' },
  zone_foret_monomodale: { d: 'M28 126l3 21 22 5-4 38-13-8-14-32z', x: 36, y: 166, n: 'IV' },
  zone_foret_bimodale: { d: 'M66 128l42 4 26-14 14 42-6 34-90-3 4-40z', x: 102, y: 166, n: 'V' },
}

export default function CultureZone({ etat, config, changer, accueil }) {
  const choisirCulture = (culture) => {
    // Les questions dépendent de la culture : en changer remet les réponses à zéro.
    if (culture !== etat.culture) changer({ culture, reponses: [], aRevoir: null })
  }
  const continuer = (e) => { e.preventDefault(); changer({ ecran: 'observations' }) }

  return (
    <form className="culture" onSubmit={continuer}>
      <h1>Quelle culture voulez-vous examiner ?</h1>
      <p className="sous-titre">Choisissez-en une</p>

      <div className="cartes-culture" role="radiogroup" aria-label="Culture">
        {config.cultures.map(({ id, nom }) => (
          <label key={id} className="carte-culture">
            <input type="radio" name="culture" checked={etat.culture === id} onChange={() => choisirCulture(id)} />
            <ImageCulture culture={id} ecran="choix" />
            <span className="carte-nom">{nom}</span>
            <span className="pastille"><Icone nom="coche" taille={14} /></span>
          </label>
        ))}
      </div>
      {etat.reponses.length > 0 && <p className="sous-titre">Changer de culture efface vos {etat.reponses.length} réponses.</p>}

      <div className="carte zone">
        <div>
          <label htmlFor="zone">Zone de la parcelle (facultatif)</label>
          <select id="zone" value={etat.zone || ''} onChange={(e) => changer({ zone: e.target.value || null })}>
            <option value="">Je ne sais pas</option>
            {config.zones.map(({ id, nom }) => <option key={id} value={id}>{nom.replace(' - ', ' · ')}</option>)}
          </select>
          <p>La zone aide à préciser le contexte climatique de la parcelle.</p>
        </div>
        <figure>
          <svg viewBox="10 0 150 200" aria-hidden="true">
            {config.zones.filter(({ id }) => FORMES[id]).map(({ id }) => (
              <g key={id} className={etat.zone === id ? 'choisie' : ''} onClick={() => changer({ zone: id })}>
                <path d={FORMES[id].d} /><text x={FORMES[id].x} y={FORMES[id].y}>{FORMES[id].n}</text>
              </g>
            ))}
          </svg>
          <figcaption>Zones I à V du Cameroun (schéma)</figcaption>
        </figure>
      </div>

      <button className="bouton principal grand" disabled={!etat.culture}>Continuer <Icone nom="droite" /></button>
      <button type="button" className="lien" onClick={accueil}><Icone nom="gauche" taille={14} /> Retour à l’accueil</button>
    </form>
  )
}
