# Mini-Projet n° 1 — Détection de matériaux métalliques par coefficients de Fresnel

> Application / site web d'analyse et de simulation électromagnétique pour distinguer un matériau métallique d'un matériau diélectrique à partir de la réflexion d'une onde plane sur une interface air–matériau (`1–10 GHz`, `0°–80°`, polarisations **TE** et **TM**).

## Aperçu du projet web

Ce site présente l'étude théorique, les résultats numériques, les graphiques interactifs et le détecteur numérique permettant de comparer la réponse en réflexion de cinq matériaux :
- **Métaux (permittivité complexe)** : Cuivre ($\sigma = 5{,}8 \times 10^7\ \text{S/m}$), Aluminium ($\sigma = 3{,}5 \times 10^7\ \text{S/m}$), Acier simplifié ($\sigma = 1{,}4 \times 10^6\ \text{S/m}$).
- **Diélectriques sans pertes** : Plastique ($\varepsilon_r = 2{,}5$), Verre ($\varepsilon_r = 5$).

## Structure du site

1. **Accueil & Modèle physique** (`#accueil`) : formulation des coefficients de Fresnel $\underline{\Gamma}_{\text{TE}}$, $\underline{\Gamma}_{\text{TM}}$ et des réflectances énergétiques $R_{\text{TE}}$, $R_{\text{TM}}$.
2. **Étude 1 — Incidence normale** (`#etude-1`) : tableau comparatif à $1\text{ GHz}$, $5\text{ GHz}$ et $10\text{ GHz}$, avec interprétation et fiabilité.
3. **Étude 2 — Influence de l'angle** (`#etude-2`) : courbes $R_{\text{TE}}(\theta_i)$ et $R_{\text{TM}}(\theta_i)$ de $0^\circ$ à $80^\circ$ à $5\text{ GHz}$, angle de Brewster et angles de contraste maximal.
4. **Étude 3 — Influence de la fréquence** (`#etude-3`) : évolution de $R(f)$ et de la phase sur $1–10\text{ GHz}$, sensibilité à la conductivité et limites de discrimination entre métaux.
5. **Étude 4 — Détecteur numérique** (`#etude-4`) : classification *Métal* vs *Diélectrique* avec seuil justifié et simulation du bruit de mesure.
6. **Questions d'analyse & Limites** (`#analyse`) : réponses argumentées sur la pertinence de la réflexion, la proximité des métaux, l'usage amplitude/phase et les limites du modèle d'interface plane.

## Résultats clés (Incidence normale)

| Matériau | $R$ @ $1\text{ GHz}$ | $R$ @ $5\text{ GHz}$ | $R$ @ $10\text{ GHz}$ | Classe attendue |
| :--- | :---: | :---: | :---: | :--- |
| Plastique ($\varepsilon_r = 2{,}5$) | $5{,}07\%$ | $5{,}07\%$ | $5{,}07\%$ | Diélectrique |
| Verre ($\varepsilon_r = 5$) | $14{,}59\%$ | $14{,}59\%$ | $14{,}59\%$ | Diélectrique |
| Acier ($\sigma = 1{,}4 \times 10^6\ \text{S/m}$) | $99{,}94\%$ | $99{,}87\%$ | $99{,}82\%$ | Métal |
| Aluminium ($\sigma = 3{,}5 \times 10^7\ \text{S/m}$) | $99{,}99\%$ | $99{,}98\%$ | $99{,}96\%$ | Métal |
| Cuivre ($\sigma = 5{,}8 \times 10^7\ \text{S/m}$) | $99{,}99\%$ | $99{,}98\%$ | $99{,}97\%$ | Métal |

## Installation et déploiement (GitHub Pages)

1. Cloner le dépôt :
   ```bash
   git clone [https://github.com/](https://github.com/)<votre-utilisateur>/<votre-depot>.git
