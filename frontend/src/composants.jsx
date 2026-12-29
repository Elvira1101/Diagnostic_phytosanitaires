const TRACES = {
  feuille: ['M5 16C4 8 10 4 20 4c0 10-4 15-11 14', 'M4 20c1-5 4-8 9-10'],
  droite: ['M5 12h14', 'M13 6l6 6-6 6'],
  gauche: ['M19 12H5', 'M11 6l-6 6 6 6'],
  chevron: ['M9 6l6 6-6 6'],
  coche: ['M5 12.5l4.5 4.5L19 7.5'],
  croix: ['M6 6l12 12', 'M18 6L6 18'],
  attention: ['M12 4L2.8 20h18.4L12 4z', 'M12 10v4', 'M12 17v.01'],
  info: ['M12 3a9 9 0 100 18 9 9 0 000-18z', 'M12 8v5', 'M12 16v.01'],
  aide: ['M12 3a9 9 0 100 18 9 9 0 000-18z', 'M9.5 9.5a2.5 2.5 0 114 2c-1 .7-1.5 1.200-1.500 2', 'M12 16.500v.01'],
  lieu: ['M12 21s7-6 7-11a7 7 0 10-14 0c0 5 7 11 7 11z', 'M12 12a2 2 0 100-4 2 2 0 000 4z'],
  oeil: ['M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z', 'M12 15a3 3 0 100-6 3 3 0 000 6z'],
  idee: ['M9 18h6', 'M10 21h4', 'M8 15a6 6 0 118 0c-.7.700-1 1.500-1 3H9c0-1.500-.3-2.300-1-3z'],
  reglages: ['M4 7h10', 'M18 7h2', 'M4 17h2', 'M10 17h10', 'M16 5v4', 'M8 15v4'],
  arbre: ['M6 4v16', 'M6 8h6a4 4 0 014 4v0', 'M16 12v4', 'M14 18h4'],
  document: ['M6 3h8l4 4v14H6z', 'M14 3v4h4', 'M9 13h6', 'M9 17h6'],
  relancer: ['M4 12a8 8 0 108-8c-3 0-5 1-7 3.500', 'M5 3v5h5'],
  loupe: ['M11 18a7 7 0 100-14 7 7 0 000 14z', 'M16 16l5 5'],
}

export function Icone({ nom, taille = 18 }) {
  return (
    <svg className="icone" width={taille} height={taille} viewBox="0 0 24 24" aria-hidden="true">
      {TRACES[nom].map((d) => <path key={d} d={d} />)}
    </svg>
  )
}

export function Marque() {
  return (
    <span className="marque">
      <span className="marque-logo"><Icone nom="feuille" /></span>
      PhytoDiag
    </span>
  )
}

// Photos des cultures, dans src/assets : accueil-mais.jpg (accueil), choix-mais.jpg (choix), etc.
// Tant qu'une photo manque, un dessin la remplace.
const PHOTOS = import.meta.glob('./assets/*.{jpg,jpeg,png,webp}', { eager: true, import: 'default' })
export function photo(nom) {
  const chemin = Object.keys(PHOTOS).find((c) => c.split('/').pop().split('.')[0] === nom)
  return chemin && PHOTOS[chemin]
}

const DESSINS = {
  mais: (
    <>
      <path d="M60 108V52" stroke="#2FA36B" strokeWidth="5" />
      <path d="M60 98C34 94 22 74 20 50c22 4 36 20 40 48z" fill="#2FA36B" />
      <path d="M60 98c26-4 38-24 40-48-22 4-36 20-40 48z" fill="#0F3D2E" />
      <path d="M60 14c13 10 16 38 9 62-3 8-15 8-18 0-7-24-4-52 9-62z" fill="#F2B33D" />
      <path d="M60 18v62M52 34c5 3 11 3 16 0M50 48c6 3 14 3 20 0M51 62c6 3 12 3 18 0" stroke="#B7791F" strokeWidth="2" />
    </>
  ),
  manioc: (
    <>
      <path d="M60 112V62" stroke="#B7791F" strokeWidth="6" />
      {[-100, -60, -22, 22, 60, 100].map((angle, i) => (
        <path key={angle} d="M60 62C50 46 51 26 60 12c9 14 10 34 0 50z" transform={`rotate(${angle} 60 62)`} fill={i % 2 ? '#0F3D2E' : '#2FA36B'} />
      ))}
    </>
  ),
  tomate: (
    <>
      <path d="M60 38c26-12 46 4 44 30-2 24-20 40-44 40S18 92 16 68c-2-26 18-42 44-30z" fill="#E4572E" />
      <path d="M30 62c1-9 6-14 13-15" stroke="#FFEDE8" strokeWidth="5" />
      <path d="M60 40c-8-10-20-10-28-4 8 1 11 7 13 14 5-3 10-3 15 4 5-7 10-7 15-4 2-7 5-13 13-14-8-6-20-6-28 4z" fill="#0F3D2E" />
      <path d="M60 40c0-10 2-18 8-24" stroke="#0F3D2E" strokeWidth="5" />
    </>
  ),
}

// ecran : « accueil » ou « choix »
export function ImageCulture({ culture, ecran }) {
  const nom = culture.replace('culture_', '')
  const source = photo(`${ecran}-${nom}`)
  if (source) return <img className={`image-culture ${ecran}-${nom}`} src={source} alt="" />
  return (
    <span className="image-culture dessin">
      <svg viewBox="0 0 120 120" fill="none" strokeLinecap="round" aria-hidden="true">{DESSINS[nom]}</svg>
    </span>
  )
}

const ETAPES = ['Culture et zone', 'Observations', 'Résultats']

export function Page({ etape, surAccueil, children }) {
  return (
    <div className="page">
      <header className="entete">
        <div className="contenu">
          <button className="lien-marque" onClick={surAccueil} aria-label="PhytoDiag, retour à l’accueil"><Marque /></button>
          <ol className="etapes" aria-label="Étapes">
            {ETAPES.map((nom, i) => {
              const etat = i + 1 < etape ? 'faite' : i + 1 === etape ? 'active' : ''
              return (
                <li key={nom} className={etat} aria-current={etat === 'active' ? 'step' : undefined}>
                  {etat === 'faite' && <Icone nom="coche" taille={13} />}
                  <span>{i + 1}</span><span className="etape-nom"> · {nom}</span>
                </li>
              )
            })}
          </ol>
        </div>
      </header>
      <main className="contenu corps">{children}</main>
      <footer className="pied">Outil d’aide à la décision : faites confirmer le diagnostic par un technicien agricole.</footer>
    </div>
  )
}

export function Panne({ erreur, surReessai }) {
  return (
    <div className="bandeau urgent" role="alert">
      <Icone nom="attention" />
      <div>
        <p>{erreur.statut === 0 || erreur.statut >= 500
          ? 'Impossible de joindre le serveur. Vérifiez que « python api.py » est lancé, puis réessayez.'
          : erreur.message}</p>
        <button className="bouton clair" onClick={surReessai}>Réessayer</button>
      </div>
    </div>
  )
}

// « Zone III - Hauts plateaux de l’Ouest (Ouest, Nord-Ouest) » -> sans la parenthèse
export const zoneCourte = (nom) => nom.replace(/\s*\(.*$/, '').replace(' - ', ' · ')
