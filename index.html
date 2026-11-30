<!DOCTYPE html>
<html lang="fr">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="theme-color" content="#101a30">
  <meta name="description" content="Simulation interactive des coefficients de Fresnel et détection de matériaux métalliques.">
  <title>Détection des métaux · Coefficients de Fresnel</title>
  <style>
    :root {
      color-scheme: dark;
      --bg: #0b1220;
      --surface: #111c30;
      --surface-raised: #17243b;
      --line: #2a3952;
      --text: #edf3ff;
      --muted: #a4b2c9;
      --cyan: #54d6df;
      --blue: #70a7ff;
      --orange: #ffb45c;
      --pink: #f27bc2;
      --green: #70d6a5;
      --red: #ff8383;
      --radius: 16px;
      font-family: Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    }

    * { box-sizing: border-box; }
    html { scroll-behavior: smooth; scroll-padding-top: 85px; }
    body {
      margin: 0;
      color: var(--text);
      background:
        radial-gradient(ellipse at 82% -10%, rgba(52, 111, 178, .2), transparent 40rem),
        var(--bg);
      line-height: 1.6;
    }
    button, input, select { font: inherit; }
    a { color: inherit; }
    .wrap { width: min(1120px, calc(100% - 40px)); margin: 0 auto; }
    .topbar {
      position: sticky;
      z-index: 10;
      top: 0;
      background: rgba(11, 18, 32, .9);
      border-bottom: 1px solid rgba(164, 178, 201, .14);
      backdrop-filter: blur(16px);
    }
    .topbar-inner { min-height: 62px; display: flex; align-items: center; justify-content: space-between; gap: 20px; }
    .brand { display: flex; align-items: center; gap: 10px; text-decoration: none; font-weight: 750; letter-spacing: -.02em; white-space: nowrap; }
    .brand-mark { display: grid; width: 30px; height: 30px; place-items: center; border-radius: 9px; color: #07131d; background: var(--cyan); font-size: 15px; }
    nav { display: flex; gap: 22px; overflow-x: auto; scrollbar-width: none; }
    nav::-webkit-scrollbar { display: none; }
    nav a { color: var(--muted); font-size: .86rem; text-decoration: none; white-space: nowrap; }
    nav a:hover, nav a:focus-visible { color: var(--text); }
    .hero { padding: 66px 0 42px; }
    .eyebrow { color: var(--cyan); font-size: .76rem; font-weight: 800; letter-spacing: .13em; text-transform: uppercase; }
    h1 { max-width: 850px; margin: 12px 0 18px; font-size: clamp(2.2rem, 6vw, 4.1rem); line-height: 1.06; letter-spacing: -.055em; }
    h1 span { color: var(--cyan); }
    .hero-copy { max-width: 760px; color: var(--muted); font-size: 1.05rem; }
    .hero-actions { display: flex; flex-wrap: wrap; gap: 12px; margin-top: 26px; }
    .button { display: inline-flex; min-height: 42px; align-items: center; justify-content: center; padding: 9px 16px; border: 1px solid var(--line); border-radius: 10px; color: var(--text); background: var(--surface-raised); text-decoration: none; cursor: pointer; }
    .button.primary { color: #07131d; border-color: var(--cyan); background: var(--cyan); font-weight: 750; }
    .button:hover { filter: brightness(1.09); }
    .chips { display: flex; flex-wrap: wrap; gap: 9px; margin-top: 25px; }
    .chip, .tag { padding: 4px 10px; border: 1px solid var(--line); border-radius: 999px; color: var(--muted); background: rgba(23, 36, 59, .7); font-size: .78rem; }
    main { padding-bottom: 70px; }
    section { margin: 26px 0; scroll-margin-top: 85px; }
    .section-heading { display: flex; align-items: end; justify-content: space-between; gap: 18px; margin: 0 0 15px; }
    .section-heading h2 { margin: 0; font-size: clamp(1.4rem, 3vw, 2rem); letter-spacing: -.035em; }
    .section-heading p { max-width: 590px; margin: 0; color: var(--muted); font-size: .91rem; }
    .panel { padding: 22px; border: 1px solid var(--line); border-radius: var(--radius); background: linear-gradient(145deg, rgba(23, 36, 59, .94), rgba(17, 28, 48, .94)); box-shadow: 0 14px 40px rgba(0, 0, 0, .13); }
    .grid { display: grid; gap: 16px; }
    .grid.two { grid-template-columns: repeat(2, minmax(0, 1fr)); }
    .grid.three { grid-template-columns: repeat(3, minmax(0, 1fr)); }
    .metric { padding: 18px; border: 1px solid var(--line); border-radius: 13px; background: rgba(11, 18, 32, .4); }
    .metric strong { display: block; color: var(--cyan); font-size: 1.3rem; letter-spacing: -.025em; }
    .metric span { color: var(--muted); font-size: .84rem; }
    .equations { display: grid; gap: 10px; margin: 16px 0; }
    .equation { overflow-x: auto; padding: 12px 14px; border-left: 3px solid var(--cyan); border-radius: 5px; background: rgba(11, 18, 32, .52); font-family: "Cambria Math", "Times New Roman", serif; font-size: 1.04rem; white-space: nowrap; }
    .note { padding: 13px 15px; border: 1px solid rgba(84, 214, 223, .24); border-radius: 11px; color: #c9d8e9; background: rgba(84, 214, 223, .06); font-size: .89rem; }
    .note strong { color: var(--cyan); }
    .table-wrap { overflow-x: auto; }
    table { width: 100%; border-collapse: collapse; font-size: .89rem; }
    th, td { padding: 11px 12px; border-bottom: 1px solid rgba(164, 178, 201, .14); text-align: left; white-space: nowrap; }
    th { color: var(--muted); font-size: .77rem; font-weight: 700; letter-spacing: .04em; text-transform: uppercase; }
    tbody tr:last-child td { border-bottom: 0; }
    .material-name { font-weight: 700; }
    .subtle { color: var(--muted); font-size: .82rem; }
    .badge { display: inline-flex; padding: 3px 9px; border-radius: 999px; font-size: .75rem; font-weight: 750; }
    .badge.metal { color: #ffcf91; background: rgba(255, 180, 92, .13); }
    .badge.dielectric { color: #9dc2ff; background: rgba(112, 167, 255, .13); }
    .chart-panel { min-width: 0; }
    .chart-title { margin: 0 0 2px; font-size: 1rem; }
    .chart-subtitle { margin: 0 0 8px; color: var(--muted); font-size: .82rem; }
    canvas { display: block; width: 100%; height: 310px; }
    .controls { display: flex; flex-wrap: wrap; align-items: end; gap: 13px; margin: 0 0 15px; }
    .control { display: grid; gap: 5px; min-width: 135px; }
    .control label { color: var(--muted); font-size: .78rem; }
    .control select, .control input { width: 100%; min-height: 39px; padding: 7px 10px; border: 1px solid var(--line); border-radius: 8px; color: var(--text); background: #0d1729; }
    .control input[type="range"] { accent-color: var(--cyan); padding: 0; }
    .range-value { color: var(--cyan); font-variant-numeric: tabular-nums; }
    .contrast-layout { display: grid; grid-template-columns: minmax(0, 1.45fr) minmax(260px, .75fr); gap: 16px; margin-top: 16px; }
    .contrast-list { display: grid; gap: 8px; margin: 0; padding: 0; list-style: none; }
    .contrast-list li { display: flex; justify-content: space-between; gap: 12px; padding: 9px 0; border-bottom: 1px solid rgba(164, 178, 201, .12); font-size: .84rem; }
    .contrast-list li:last-child { border-bottom: 0; }
    .contrast-list strong { color: var(--cyan); white-space: nowrap; }
    .analysis-grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 13px; }
    details { padding: 15px 16px; border: 1px solid var(--line); border-radius: 12px; background: rgba(11, 18, 32, .32); }
    summary { cursor: pointer; font-weight: 700; }
    details p { margin: 10px 0 0; color: var(--muted); font-size: .89rem; }
    .result-good { color: var(--green); font-weight: 750; }
    .result-bad { color: var(--red); font-weight: 750; }
    .detector-summary { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 14px; margin: 10px 0 15px; padding: 13px 15px; border-radius: 11px; background: rgba(11, 18, 32, .45); }
    .detector-summary strong { color: var(--cyan); }
    .small { font-size: .82rem; }
    footer { padding: 24px 0 35px; border-top: 1px solid var(--line); color: var(--muted); font-size: .82rem; }
    footer a { color: var(--cyan); }
    @media (max-width: 760px) {
      .topbar-inner { flex-wrap: wrap; padding: 10px 0; gap: 8px; }
      nav { width: 100%; gap: 17px; }
      .hero { padding-top: 45px; }
      .section-heading { align-items: start; flex-direction: column; }
      .grid.two, .grid.three, .contrast-layout, .analysis-grid { grid-template-columns: 1fr; }
      .panel { padding: 17px; }
      canvas { height: 285px; }
    }
    @media (prefers-reduced-motion: reduce) {
      html { scroll-behavior: auto; }
      *, *::before, *::after { animation-duration: .01ms !important; transition-duration: .01ms !important; }
    }
  </style>
</head>
<body>
  <header class="topbar">
    <div class="wrap topbar-inner">
      <a class="brand" href="#accueil"><span class="brand-mark" aria-hidden="true">∿</span> Fresnel · Métaux</a>
      <nav aria-label="Navigation principale">
        <a href="#modele">Modèle</a>
        <a href="#etude-1">Incidence normale</a>
        <a href="#etude-2">Angle</a>
        <a href="#etude-3">Fréquence</a>
        <a href="#etude-4">Détecteur</a>
        <a href="#analyse">Analyse</a>
      </nav>
    </div>
  </header>

  <div class="wrap">
    <header class="hero" id="accueil">
      <div class="eyebrow">Mini-projet n° 1 · Électromagnétisme</div>
      <h1>Détecter les métaux par <span>réflexion</span>.</h1>
      <p class="hero-copy">Une simulation interactive des coefficients de Fresnel à une interface air–matériau. Comparez les métaux et les diélectriques selon la fréquence, l’angle et la polarisation, puis testez un classifieur en présence de bruit.</p>
      <div class="hero-actions">
        <a class="button primary" href="#etude-1">Explorer les résultats <span aria-hidden="true">↘</span></a>
        <a class="button" href="#etude-4">Tester le détecteur</a>
      </div>
      <div class="chips" aria-label="Domaine simulé">
        <span class="chip">1–10 GHz</span><span class="chip">0–80°</span><span class="chip">TE &amp; TM</span><span class="chip">5 matériaux</span><span class="chip">Modèle sans dépendance externe</span>
      </div>
    </header>

    <main>
      <section id="modele">
        <div class="section-heading">
          <div><div class="eyebrow">01 · Modèle physique</div><h2>De l’onde incidente à la réflectance</h2></div>
          <p>Interface plane, milieu homogène et matériaux non magnétiques (μᵣ = 1). Les coefficients sont calculés en nombres complexes.</p>
        </div>
        <div class="panel">
          <div class="grid three">
            <div class="metric"><strong>Air → matériau</strong><span>Onde plane monochromatique, interface infinie</span></div>
            <div class="metric"><strong>εᵣ = 1 − jσ/(ωε₀)</strong><span>Métaux : convention temporelle e<sup>jωt</sup></span></div>
            <div class="metric"><strong>R = |Γ|²</strong><span>Réflectance énergétique (incidence normale et oblique)</span></div>
          </div>
          <div class="equations" aria-label="Équations du modèle">
            <div class="equation">εᵣ, métal(ω) = 1 − j σ / (ω ε₀) &nbsp; ; &nbsp; n₂ = √εᵣ &nbsp; ; &nbsp; cos θₜ = √(1 − sin² θᵢ / εᵣ)</div>
            <div class="equation">Γ<sub>TE</sub> = (η₂ cos θᵢ − η₁ cos θₜ) / (η₂ cos θᵢ + η₁ cos θₜ) &nbsp; ; &nbsp; Γ<sub>TM</sub> = (η₁ cos θᵢ − η₂ cos θₜ) / (η₁ cos θᵢ + η₂ cos θₜ)</div>
            <div class="equation">R<sub>TE,TM</sub> = |Γ<sub>TE,TM</sub>|² &nbsp; ; &nbsp; φ = arg(Γ) (degrés) &nbsp; ; &nbsp; η₂ = η₀ / n₂</div>
          </div>
          <div class="note"><strong>Convention et interprétation.</strong> La permittivité des métaux a une partie imaginaire négative avec la convention e<sup>jωt</sup>. Le coefficient TM utilise la base de polarisation parallèle usuelle ; son signe absolu peut changer avec le choix du vecteur réfléchi, sans changer R. Le modèle suppose des matériaux semi-infinis, lisses et isotropes ; il n’inclut ni couche d’oxydation, ni rugosité, ni transmission dans un objet de dimensions finies. L’acier est un modèle simplifié, pas une caractérisation d’un alliage particulier.</div>
        </div>
      </section>

      <section id="etude-1">
        <div class="section-heading">
          <div><div class="eyebrow">02 · Étude 1</div><h2>Incidence normale</h2></div>
          <p>À incidence normale, TE et TM donnent la même réflectance. Le tableau est recalculé à partir du modèle pour les trois fréquences demandées.</p>
        </div>
        <div class="panel">
          <div class="table-wrap">
            <table>
              <thead><tr><th>Matériau</th><th>εᵣ ou σ</th><th>R à 1 GHz</th><th>R à 5 GHz</th><th>R à 10 GHz</th><th>Classe</th></tr></thead>
              <tbody id="normal-table"></tbody>
            </table>
          </div>
          <div class="note" style="margin-top:16px"><strong>Lecture.</strong> Les diélectriques sans pertes ont une réflectance indépendante de la fréquence dans ce modèle non dispersif. Les métaux réfléchissent presque toute la puissance incidente. Le faible écart entre métaux reste calculable, mais sa mesure exige une bonne calibration et un contrôle des pertes de surface.</div>
        </div>
      </section>

      <section id="etude-2">
        <div class="section-heading">
          <div><div class="eyebrow">03 · Étude 2</div><h2>Influence de l’angle d’incidence</h2></div>
          <p>À 5 GHz, comparez les réflectances TE et TM pour chacun des cinq matériaux sur la plage 0–80°.</p>
        </div>
        <div class="panel">
          <div class="grid two">
            <article class="chart-panel"><h3 class="chart-title">Polarisation TE</h3><p class="chart-subtitle">Réflectance R<sub>TE</sub> (%) en fonction de l’angle</p><canvas id="angle-te" role="img" aria-label="Graphique de la réflectance TE en fonction de l’angle d’incidence pour cinq matériaux"></canvas></article>
            <article class="chart-panel"><h3 class="chart-title">Polarisation TM</h3><p class="chart-subtitle">Réflectance R<sub>TM</sub> (%) en fonction de l’angle</p><canvas id="angle-tm" role="img" aria-label="Graphique de la réflectance TM en fonction de l’angle d’incidence pour cinq matériaux"></canvas></article>
          </div>
          <div class="contrast-layout">
            <div class="note"><strong>Comportement attendu.</strong> Pour un diélectrique sans pertes, la polarisation TM présente un minimum à l’angle de Brewster (≈ 58° pour le plastique et ≈ 66° pour le verre, air vers matériau). La réflectance des deux polarisations augmente à l’approche du rasement. Les métaux n’ont pas de zéro de Brewster exact, en raison de leur permittivité complexe, et restent fortement réfléchissants.</div>
            <div class="metric"><strong>Meilleurs contrastes simulés</strong><span>Écart |R<sub>métal</sub> − R<sub>diélectrique</sub>| le plus élevé sur 0–80°</span><ul class="contrast-list" id="contrast-results"></ul></div>
          </div>
        </div>
      </section>

      <section id="etude-3">
        <div class="section-heading">
          <div><div class="eyebrow">04 · Étude 3</div><h2>Influence de la fréquence</h2></div>
          <p>À incidence normale, suivez l’amplitude énergétique et la phase complexe de 1 à 10 GHz.</p>
        </div>
        <div class="panel">
          <div class="grid two">
            <article class="chart-panel"><h3 class="chart-title">Réflectance R(f)</h3><p class="chart-subtitle">Puissance réfléchie (%) — incidence normale</p><canvas id="frequency-r" role="img" aria-label="Graphique de la réflectance en fonction de la fréquence"></canvas></article>
            <article class="chart-panel"><h3 class="chart-title">Phase φ(f)</h3><p class="chart-subtitle">Phase de Γ (degrés, convention e<sup>jωt</sup>) — incidence normale</p><canvas id="frequency-phase" role="img" aria-label="Graphique de la phase du coefficient de réflexion en fonction de la fréquence"></canvas></article>
          </div>
          <div class="note"><strong>Sensibilité à σ.</strong> Une conductivité plus élevée rapproche l’impédance du métal de zéro : |Γ| tend vers 1 et sa phase tend vers ±180° (affichée près de +180° avec la convention et le repli adoptés). Les courbes cuivre/aluminium/acier peuvent se superposer à cette échelle ; la phase et une mesure large bande apportent une information supplémentaire, mais identifier précisément un métal reste plus difficile que séparer métal et diélectrique.</div>
        </div>
      </section>

      <section id="etude-4">
        <div class="section-heading">
          <div><div class="eyebrow">05 · Étude 4</div><h2>Détecteur numérique</h2></div>
          <p>Le classifieur compare la réflectance mesurée à un seuil fixe, puis estime la robustesse par des essais bruités.</p>
        </div>
        <div class="panel">
          <div class="controls">
            <div class="control"><label for="det-frequency">Fréquence (GHz)</label><input id="det-frequency" type="number" min="1" max="10" step=".1" value="5"></div>
            <div class="control"><label for="det-angle">Angle (°) <span class="range-value" id="angle-value">0°</span></label><input id="det-angle" type="range" min="0" max="80" step="1" value="0"></div>
            <div class="control"><label for="det-pol">Polarisation</label><select id="det-pol"><option value="TE">TE</option><option value="TM">TM</option></select></div>
            <div class="control"><label for="det-noise">Bruit σ (points de R, %)</label><input id="det-noise" type="number" min="0" max="30" step=".5" value="2"></div>
            <button type="button" class="button primary" id="run-detector">Simuler 500 mesures</button>
          </div>
          <div class="detector-summary"><span>Seuil de décision : <strong>R = 57 %</strong> (au-dessus : métal)</span><span class="small">Séparation des références à incidence normale : diélectriques ≤ 14,6 % ; métaux ≥ 99,8 %.</span></div>
          <div class="table-wrap">
            <table>
              <thead><tr><th>Matériau</th><th>R théorique</th><th>Mesure bruitée (exemple)</th><th>Décision sur l’exemple</th><th>Succès sur 500 essais</th></tr></thead>
              <tbody id="detector-table"></tbody>
            </table>
          </div>
          <p class="subtle" id="detector-status" aria-live="polite"></p>
          <div class="note"><strong>Limite du seuil.</strong> Le seuil 57 % est situé à mi-distance du plus grand R diélectrique et du plus petit R métallique calculés à incidence normale ; il donne une large marge dans ce cas. L’angle, les pertes diélectriques, la géométrie réelle et les erreurs de calibration peuvent réduire cette marge. Le bruit simulé est gaussien, indépendant et ajouté à R en points de pourcentage, avec saturation physique entre 0 et 100 %.</div>
        </div>
      </section>

      <section id="analyse">
        <div class="section-heading">
          <div><div class="eyebrow">06 · Discussion</div><h2>Résultats, fiabilité et limites</h2></div>
          <p>Les résultats sont des prédictions idéalisées, cohérentes avec les paramètres fournis—notamment pour les matériaux supposés sans pertes.</p>
        </div>
        <div class="panel analysis-grid">
          <details open><summary>La réflexion distingue-t-elle toujours un métal d’un diélectrique ?</summary><p>Non, pas dans toutes les conditions. Dans le modèle idéal, la séparation est nette à incidence normale et aux fréquences étudiées. En pratique, angle rasant, rugosité, couches de peinture/oxyde, matériau diélectrique à fortes pertes et géométrie peuvent faire se recouvrir les réponses. La réflexion seule ne garantit pas une identification universelle.</p></details>
          <details open><summary>Pourquoi les métaux ont-ils des réponses si proches ?</summary><p>Leur conductivité est élevée devant ωε₀ sur 1–10 GHz. La profondeur de peau est faible et l’impédance de surface est très inférieure à celle de l’air ; le coefficient approche donc −1 et R approche 100 %. Les différences de σ persistent surtout dans les petites variations de module et de phase.</p></details>
          <details><summary>Amplitude, phase ou combinaison ?</summary><p>L’amplitude est simple et très discriminante pour le tri métal/diélectrique dans les conditions idéales. La phase est sensible à l’impédance complexe et peut aider à distinguer des matériaux proches. Une combinaison amplitude–phase, sur plusieurs fréquences et angles, est généralement plus informative, au prix d’une calibration cohérente en phase.</p></details>
          <details><summary>Quelles limites pour un objet réel ?</summary><p>L’interface plane infinie ignore les arêtes, la courbure, la taille finie, la diffraction, la polarisation croisée, la rugosité, l’orientation, les couches successives et le couplage de l’antenne. Les matériaux réels sont dispersifs et dissipatifs ; σ seule ne décrit pas l’alliage, l’oxydation ou l’état de surface. Une validation expérimentale est indispensable.</p></details>
          <details><summary>Fiabilité numérique des courbes</summary><p>Les valeurs sont calculées directement avec les équations de Fresnel et les paramètres indiqués ; la précision arithmétique JavaScript est largement suffisante ici. La principale incertitude est celle du modèle et des paramètres matériels, pas l’arrondi numérique. Les métaux sont très proches de 100 %, donc il faut afficher assez de décimales pour rendre leurs écarts visibles.</p></details>
          <details><summary>Peut-on identifier le métal exact ?</summary><p>Pas de façon robuste avec une seule mesure de réflectance énergétique : les trois métaux sont presque parfaitement réfléchissants et leurs amplitudes se ressemblent. Il faut une mesure complexe calibrée, plusieurs fréquences et idéalement une estimation de l’impédance de surface ; même alors, les tolérances, la température et l’état de surface limitent la précision.</p></details>
        </div>
      </section>
    </main>
  </div>
  <footer><div class="wrap">Mini-projet de détection par coefficients de Fresnel · Calculs exécutés localement dans le navigateur · <a href="#accueil">Retour en haut ↑</a></div></footer>

  <script>
    "use strict";
    const EPSILON_0 = 8.8541878128e-12;
    const MATERIALS = [
      { id: "copper", name: "Cuivre", kind: "metal", sigma: 5.8e7, color: "#ffb45c" },
      { id: "aluminum", name: "Aluminium", kind: "metal", sigma: 3.5e7, color: "#f27bc2" },
      { id: "steel", name: "Acier simplifié", kind: "metal", sigma: 1.4e6, color: "#70d6a5" },
      { id: "plastic", name: "Plastique", kind: "dielectric", epsilon: 2.5, color: "#70a7ff" },
      { id: "glass", name: "Verre", kind: "dielectric", epsilon: 5, color: "#54d6df" }
    ];

    const c = (re, im = 0) => ({ re, im });
    const cAdd = (a, b) => c(a.re + b.re, a.im + b.im);
    const cSub = (a, b) => c(a.re - b.re, a.im - b.im);
    const cMul = (a, b) => c(a.re * b.re - a.im * b.im, a.re * b.im + a.im * b.re);
    const cDiv = (a, b) => {
      const d = b.re * b.re + b.im * b.im;
      return c((a.re * b.re + a.im * b.im) / d, (a.im * b.re - a.re * b.im) / d);
    };
    const cSqrt = (z) => {
      const magnitude = Math.hypot(z.re, z.im);
      let root = c(Math.sqrt(Math.max(0, (magnitude + z.re) / 2)), Math.sign(z.im || 1) * Math.sqrt(Math.max(0, (magnitude - z.re) / 2)));
      if (root.re < 0) root = c(-root.re, -root.im);
      return root;
    };
    const cAbs2 = (z) => z.re * z.re + z.im * z.im;
    const phaseDeg = (z) => Math.atan2(z.im, z.re) * 180 / Math.PI;
    const epsilonOf = (material, frequencyHz) => material.kind === "metal"
      ? c(1, -material.sigma / (2 * Math.PI * frequencyHz * EPSILON_0))
      : c(material.epsilon);

    function fresnel(material, frequencyGHz, angleDeg, polarization) {
      const omega = 2 * Math.PI * frequencyGHz * 1e9;
      const epsilon = epsilonOf(material, omega / (2 * Math.PI));
      const n2 = cSqrt(epsilon);
      const angle = angleDeg * Math.PI / 180;
      const cosI = Math.cos(angle);
      const sin2 = Math.sin(angle) ** 2;
      const cosT = cSqrt(cSub(c(1), cDiv(c(sin2), epsilon)));
      const eta1 = c(1);
      const eta2 = cDiv(c(1), n2);
      const numerator = polarization === "TE"
        ? cSub(cMul(eta2, c(cosI)), cMul(eta1, cosT))
        : cSub(c(cosI), cMul(eta2, cosT));
      const denominator = polarization === "TE"
        ? cAdd(cMul(eta2, c(cosI)), cMul(eta1, cosT))
        : cAdd(c(cosI), cMul(eta2, cosT));
      const gamma = cDiv(numerator, denominator);
      return { gamma, reflectance: cAbs2(gamma) };
    }

    const pct = (value, digits = 3) => `${(value * 100).toFixed(digits)} %`;
    const formatSigma = (sigma) => {
      const exponent = Math.floor(Math.log10(sigma));
      const superscript = String(exponent).replace(/[0-9]/g, (digit) => "⁰¹²³⁴⁵⁶⁷⁸⁹"[Number(digit)]);
      return `${(sigma / (10 ** exponent)).toFixed(1)} × 10${superscript} S/m`;
    };
    const materialParameter = (material) => material.kind === "metal"
      ? `σ = ${formatSigma(material.sigma)}`
      : `εᵣ = ${material.epsilon}`;

    function renderNormalTable() {
      const body = document.getElementById("normal-table");
      body.innerHTML = MATERIALS.map((material) => {
        const values = [1, 5, 10].map((f) => fresnel(material, f, 0, "TE").reflectance);
        const classification = material.kind === "metal"
          ? '<span class="badge metal">Métal</span>'
          : '<span class="badge dielectric">Diélectrique</span>';
        return `<tr><td class="material-name">${material.name}</td><td>${materialParameter(material)}</td>${values.map((v) => `<td>${pct(v, 3)}</td>`).join("")}<td>${classification}</td></tr>`;
      }).join("");
    }

    function drawChart(canvasId, series, options) {
      const canvas = document.getElementById(canvasId);
      if (!canvas) return;
      const rect = canvas.getBoundingClientRect();
      if (!rect.width) return;
      const ratio = window.devicePixelRatio || 1;
      canvas.width = Math.round(rect.width * ratio);
      canvas.height = Math.round(rect.height * ratio);
      const ctx = canvas.getContext("2d");
      ctx.setTransform(ratio, 0, 0, ratio, 0, 0);
      const width = rect.width;
      const height = rect.height;
      const left = 51;
      const right = 18;
      const top = 41;
      const bottom = 36;
      const plotW = width - left - right;
      const plotH = height - top - bottom;
      const xMin = options.xMin;
      const xMax = options.xMax;
      const yMin = options.yMin;
      const yMax = options.yMax;
      ctx.clearRect(0, 0, width, height);
      ctx.font = "11px system-ui, sans-serif";
      ctx.textBaseline = "middle";
      ctx.lineWidth = 1;
      const yTicks = options.yTicks || 4;
      for (let i = 0; i <= yTicks; i++) {
        const value = yMin + (yMax - yMin) * i / yTicks;
        const y = top + plotH * (1 - i / yTicks);
        ctx.strokeStyle = "rgba(164,178,201,.15)";
        ctx.beginPath(); ctx.moveTo(left, y); ctx.lineTo(width - right, y); ctx.stroke();
        ctx.fillStyle = "#a4b2c9";
        ctx.textAlign = "right";
        ctx.fillText(`${value.toFixed(options.yDigits ?? 0)}${options.yUnit}`, left - 8, y);
      }
      const xTicks = 4;
      for (let i = 0; i <= xTicks; i++) {
        const value = xMin + (xMax - xMin) * i / xTicks;
        const x = left + plotW * i / xTicks;
        ctx.strokeStyle = "rgba(164,178,201,.1)";
        ctx.beginPath(); ctx.moveTo(x, top); ctx.lineTo(x, top + plotH); ctx.stroke();
        ctx.fillStyle = "#a4b2c9";
        ctx.textAlign = "center";
        ctx.fillText(`${value.toFixed(options.xDigits ?? 0)}${options.xUnit}`, x, height - 17);
      }
      let legendX = left;
      let legendY = 15;
      ctx.font = "10px system-ui, sans-serif";
      for (const item of series) {
        const labelWidth = ctx.measureText(item.name).width;
        if (legendX + labelWidth + 32 > width - right) { legendX = left; legendY += 17; }
        ctx.strokeStyle = item.color;
        ctx.lineWidth = 2.5;
        ctx.beginPath(); ctx.moveTo(legendX, legendY); ctx.lineTo(legendX + 15, legendY); ctx.stroke();
        ctx.fillStyle = "#cbd5e4";
        ctx.textAlign = "left";
        ctx.fillText(item.name, legendX + 20, legendY);
        legendX += labelWidth + 34;
      }
      for (const item of series) {
        ctx.strokeStyle = item.color;
        ctx.lineWidth = 2;
        ctx.lineJoin = "round";
        ctx.lineCap = "round";
        ctx.beginPath();
        item.points.forEach((point, index) => {
          const x = left + (point.x - xMin) / (xMax - xMin) * plotW;
          const y = top + (1 - (point.y - yMin) / (yMax - yMin)) * plotH;
          if (index === 0) ctx.moveTo(x, y); else ctx.lineTo(x, y);
        });
        ctx.stroke();
      }
    }

    const makeSeries = (materials, fn) => materials.map((material) => ({
      name: material.name,
      color: material.color,
      points: fn(material)
    }));

    function renderAngleStudy() {
      const angles = Array.from({ length: 81 }, (_, i) => i);
      for (const polarization of ["TE", "TM"]) {
        const series = makeSeries(MATERIALS, (material) => angles.map((angle) => ({
          x: angle,
          y: fresnel(material, 5, angle, polarization).reflectance * 100
        })));
        drawChart(`angle-${polarization.toLowerCase()}`, series, {
          xMin: 0, xMax: 80, yMin: 0, yMax: 100, xUnit: "°", yUnit: "%", yTicks: 5
        });
      }
      const contrasts = [];
      for (const polarization of ["TE", "TM"]) {
        let best = { delta: -1 };
        for (let angle = 0; angle <= 80; angle++) {
          for (const metal of MATERIALS.filter((m) => m.kind === "metal")) {
            for (const dielectric of MATERIALS.filter((m) => m.kind === "dielectric")) {
              const metalR = fresnel(metal, 5, angle, polarization).reflectance;
              const dielectricR = fresnel(dielectric, 5, angle, polarization).reflectance;
              const delta = Math.abs(metalR - dielectricR);
              if (delta > best.delta) best = { delta, angle, metal: metal.name, dielectric: dielectric.name };
            }
          }
        }
        contrasts.push(`<li><span>${polarization} · ${best.metal} / ${best.dielectric} · ${best.angle}°</span><strong>${(best.delta * 100).toFixed(2)} pts</strong></li>`);
      }
      document.getElementById("contrast-results").innerHTML = contrasts.join("");
    }

    function renderFrequencyStudy() {
      const frequencies = Array.from({ length: 91 }, (_, i) => 1 + i * 0.1);
      const rSeries = makeSeries(MATERIALS, (material) => frequencies.map((frequency) => ({
        x: frequency,
        y: fresnel(material, frequency, 0, "TE").reflectance * 100
      })));
      const phaseSeries = makeSeries(MATERIALS, (material) => frequencies.map((frequency) => ({
        x: frequency,
        y: phaseDeg(fresnel(material, frequency, 0, "TE").gamma)
      })));
      drawChart("frequency-r", rSeries, {
        xMin: 1, xMax: 10, yMin: 0, yMax: 100, xUnit: " GHz", yUnit: "%", yTicks: 5
      });
      drawChart("frequency-phase", phaseSeries, {
        xMin: 1, xMax: 10, yMin: -180, yMax: 180, xUnit: " GHz", yUnit: "°", yTicks: 6
      });
    }

    function gaussianNoise(stdDev) {
      if (stdDev === 0) return 0;
      const u1 = Math.max(Number.EPSILON, Math.random());
      const u2 = Math.random();
      return stdDev * Math.sqrt(-2 * Math.log(u1)) * Math.cos(2 * Math.PI * u2);
    }

    function renderDetector() {
      const frequency = Number(document.getElementById("det-frequency").value);
      const angle = Number(document.getElementById("det-angle").value);
      const polarization = document.getElementById("det-pol").value;
      const noise = Number(document.getElementById("det-noise").value);
      const status = document.getElementById("detector-status");
      if (!Number.isFinite(frequency) || frequency < 1 || frequency > 10 || !Number.isFinite(noise) || noise < 0 || noise > 30) {
        status.textContent = "Valeurs invalides : fréquence entre 1 et 10 GHz et bruit entre 0 et 30 points.";
        status.className = "subtle result-bad";
        return;
      }
      const threshold = 0.57;
      const rows = MATERIALS.map((material) => {
        const theoretical = fresnel(material, frequency, angle, polarization).reflectance;
        const noisyExample = Math.max(0, Math.min(1, theoretical + gaussianNoise(noise / 100)));
        const predicted = noisyExample >= threshold ? "Métal" : "Diélectrique";
        const successCount = Array.from({ length: 500 }, () => {
          const measurement = Math.max(0, Math.min(1, theoretical + gaussianNoise(noise / 100)));
          return (measurement >= threshold) === (material.kind === "metal");
        }).filter(Boolean).length;
        return `<tr><td class="material-name">${material.name}</td><td>${pct(theoretical, 3)}</td><td>${pct(noisyExample, 2)}</td><td class="${predicted === (material.kind === "metal" ? "Métal" : "Diélectrique") ? "result-good" : "result-bad"}">${predicted}</td><td>${(successCount / 5).toFixed(1)} %</td></tr>`;
      });
      document.getElementById("detector-table").innerHTML = rows.join("");
      status.textContent = `Simulation mise à jour : ${polarization}, ${frequency.toFixed(1)} GHz, ${angle}°, bruit σ = ${noise.toFixed(1)} point(s) de R.`;
      status.className = "subtle";
    }

    function renderAll() {
      renderNormalTable();
      renderAngleStudy();
      renderFrequencyStudy();
      renderDetector();
    }

    document.getElementById("det-angle").addEventListener("input", (event) => {
      document.getElementById("angle-value").textContent = `${event.target.value}°`;
    });
    document.getElementById("run-detector").addEventListener("click", renderDetector);
    window.addEventListener("resize", () => {
      renderAngleStudy();
      renderFrequencyStudy();
    });
    renderAll();
  </script>
</body>
</html>
