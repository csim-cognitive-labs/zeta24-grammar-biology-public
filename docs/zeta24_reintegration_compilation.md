# Zeta24 maths — réintégration, compilation Lean, seuil explicite

*15 décembre 2026. Local, rien poussé, rien posté, rien public.
RH non prouvée ; théorème terminal conditionnel à une hypothèse
équivalente à RH ; Q475/E526 ouverts. Aucun énoncé ouvert n'est
affirmé dans ce qui suit : les Lean compilés sont de la logique
conditionnelle à hypothèses nommées.*

## 1. Inventaire (vérifié localement)

Chaîne du 13 déc. (`docs/INDEX_zeta24_soiree_2026-12-13.md`) :
7 notes (`lemme_pont_z24`, `lemme_pont_gemini_alpoge_fenetre`,
`b3_energy_resultats`, `somme_tours_premier_partage`, `b2_somme_e526`,
`identite_primeerror_tours`, `seuil_explicite_l2_moments`),
6 énoncés Lean `lean/Bridge*_statement.lean`, 9 scripts Python.
Tous présents. Balayage simple : aucun motif secret/token dans ces
fichiers. Dossier prêt à pousser assemblé dans
`zeta24_reintegration/` (24 fichiers, 160 Ko : 8 docs, 7 lean dont
la version Mathlib en `.txt`, 9 scripts).

## 2. Compilation : 6/6 en Lean core

Lean **est** sur la VM : `~/.elan/bin/lean`, version 4.15.0
(hors PATH, d'où le « binaire absent » du 13 déc.). Aucun projet
Mathlib local. Résultat initial : 3 OK, 3 échecs. Après correction :
**6/6 compilent**, sans `sorry` ni axiome ajouté. Bonus :
`Q475_statement.lean`, `GeneJunction.lean`, `JunctionDynamics.lean`,
`TwoEntities.lean` compilent aussi.

| Fichier | Avant | Correction |
|---|---|---|
| BridgeLemma | OK | en-tête mis à jour |
| BridgeAlpogeWindow | OK | en-tête mis à jour |
| BridgeB2SumE526 | OK | en-tête mis à jour |
| BridgeIdentityPrimeError | `omega` échoue (ne déplie pas `RouteB`) | `obtain ⟨h1,h2⟩ := hB` avant `omega` |
| BridgeTowerSum | `omega` échoue : **vrai trou logique** | voir ci-dessous |
| BridgeSeuilL2 | `Real.log/exp`, `MeasureTheory`, `∫` inconnus (pas de Mathlib, pas d'`import`) | version core abstraite compilée + énoncé réel conservé |

### Le trou TowerSum (le point important)

`B2Sum` du 13 déc. bornait les autres Tours **d'un seul côté**
(`othersSum ≤ othersCeiling`). C'est insuffisant : `othersSum → −∞`
absorbe toute amplitude miroir — exactement la direction
d'absorption déjà signalée dans `b2_somme_e526.md`, mais pas
appliquée dans cet énoncé. Corrections, sans rien affirmer :

- `B2Sum` énonce maintenant la borne **bilatère**
  `−othersCeiling ≤ othersSum ≤ othersCeiling` (hypothèse ouverte) ;
- l'ancienne forme est conservée comme `B2SumOneSided` avec
  contre-modèle compilé `one_sided_b2_insufficient`
  (miroir 100, autres −1000, agrégat −900 ≤ plafond 0, arrivée
  basse, B1+B3 satisfaits, aucune contradiction).

### SeuilL2 : deux versions, honnêtement séparées

- `lean/BridgeSeuilL2_statement.lean` : squelette **core compilé**
  (entiers mis à l'échelle), incluant le nouveau théorème de seuil
  relâché (§3).
- `lean/BridgeSeuilL2_mathlib_statement.lean.txt` : énoncé réel
  exact (ℝ, log, exp, intégrale L2), `import Mathlib` ajouté,
  **non compilé ici** — à compiler dans le projet Mathlib du dépôt
  privé `zeta24-lean`. Ne pas le citer comme compilé avant.

## 3. Attaque seuil : `log x₀ ≤ t` se relâche en `log x₀ ≤ t² − 2π/T`

Le plafond décroissant compilé est de forme « ∀ x assez grand »
(`classCeiling`, ∀ᶠ x), soit ∀ u ≥ log x₀ — pas seulement dans la
fenêtre. La note du 13 déc. demandait le plafond ∀u ∈ [t,t²], donc
`log x₀ ≤ t`. Mais on n'a besoin du plafond qu'**au u de phase
choisi**, et la phase `cos(Tu+φ) ≥ 0,99` récurre avec période
`2π/T` (intervalles bons de largeur `2·arccos(0,99)/T`, écart
maximal entre débuts d'intervalles bons `2π/T` ; pour T = 14,13 :
période 0,445, écart entre intervalles bons 0,424). Il suffit donc
d'un u de phase dans `[max(log x₀, u*), t²]`, soit :

**`log x₀(ε(δ),d,q) + 2π/T ≤ t² = (10⁶·log p)²`**,
au lieu de `log x₀ ≤ t = 10⁶·log p`.

Relâchement d'un facteur t : p = 101 → t = 4,6151e6,
t² = 2,1299e13 ; p = 10⁶ → t² = 1,9087e14. Formalisé en core :
`collision_of_eventual_ceiling_phase_recurrence` +
`threshold_relaxed` (hypothèses nommées : plafond éventuel,
récurrence de phase, excès en phase dans la fenêtre, identité
d'objet au même u).

Sensibilité en δ (ε = δ/16, p = 101), si une preuve explicite de
`exists_data`/⋆ donnait `log x₀ ≤ A·ε^(−k)` :

| forme | critère `≤ t` | critère `≤ t²` |
|---|---|---|
| k=1, A=100 | δ ≥ 3,5e-4 | δ ≥ 7,5e-12 |
| k=2, A=100 | δ ≥ 7,4e-2 | δ ≥ 3,5e-5 |
| k=3, A=100 | δ ≥ 4,5e-1 | δ ≥ 2,7e-3 |
| `log x₀ ≤ exp(C/ε)`, C=0,1 | δ ≥ 0,104 | δ ≥ 0,052 |

Donc : toute borne polynomiale en 1/ε sur `log x₀`, même avec de
grosses constantes, passerait sous le critère t² pour δ modéré ;
seule une forme doublement exponentielle en 1/ε resterait bloquante
pour petit δ. Le travail utile n'est plus « seuil ≤ t » mais
« **forme de dépendance de x₀ en ε** dans exists_data/⋆ ».

Caveats, inchangés et bloquants à part entière :

1. `x₀(ε,d,q)` reste non explicite dans les énoncés relus
   (`exists_data`, ⋆ en ∀ᶠ/∃C) : le relâchement dit quelle borne
   suffirait, il ne la produit pas.
2. Récurrence de phase à formaliser **au porteur** (hauteur T du
   raccord, pas seulement T = 14,13) ; si T peut être arbitrairement
   petit, `2π/T` doit être contrôlé — mais il reste ≪ t² dès que
   T ≥ 1e-6, marge énorme.
3. Excès en phase valable jusqu'à u = t² (amplitude miroir croissante
   en u, croisement u* ≈ 257–2572 après φ : favorable, à vérifier
   dans la normalisation exacte du privé).
4. Identité d'objet `primeError_d` ↔ somme de Tours au même u, même
   classe d (facteur φ(M) = 3840, termes tordus) : toujours ouverte,
   c'est elle — avec la borne bilatère sur les autres Tours
   (absorption, §2) — le vrai verrou, pas le seuil.
5. Si excès + identité + absorption étaient un jour prouvés pour
   tout u assez grand (pas seulement dans la fenêtre), le seuil
   deviendrait sans objet ; la localité Q475 au premier partagé est
   ce qui rend la borne t² pertinente. À trancher dans le privé.

Route (b) inchangée : densité/L2 non extractibles des moments AR1
seuls (contre-modèle par pic, facteur e^{c·t²}).

## 4. Réintégration dépôt maths : prêt, non poussé

Vérifié le 15 déc. via le connecteur GitHub (lecture seule) :

- `csim-cognitive-labs/zeta24-lean` : **privé** (`private: true`),
  branche `main`, HEAD `ad8c8d5b985404996738fed21a5d453674224f52`
  (« E526 : la limite lue dans la fenêtre du raccord (StepBZ1)… »,
  9 déc.). Accès lecture effectif confirmé (racine + commits).
- `zeta24-lean-public` et `zeta24-grammar-biology-public` : publics,
  **à ne pas utiliser** pour ce contenu.
- Contenu sensible : aucun secret détecté ; mais notes de recherche
  non publiées (lemme-pont, fenêtre Alpöge) → privé uniquement,
  conformément à l'INDEX du 13 déc. (« à pousser en privé uniquement
  après accord de Charles »).

**Non poussé** : l'accord explicite de Charles sur ce contenu
précis n'est pas acquis, et un write GitHub déclenche une carte
d'approbation. Dossier prêt : `zeta24_reintegration/` (24 fichiers).
Proposition d'emplacement dans `zeta24-lean` :
`experiments/E527_bridge_window_threshold/` (numéro à confirmer
contre le privé, E526 étant le dernier connu), avec
`docs/`, `lean/`, `scripts/` tels quels, plus ce rapport.
Après push : compiler la version Mathlib de SeuilL2 dans le projet,
vérifier le commit par relecture, ne rien poster en public.

## 5. Prochaines attaques nommées

1. Dépendance en ε de `exists_data`/⋆ : extraire la forme
   (polynomiale en 1/ε ? doublement exponentielle ?) et comparer
   au critère t² ci-dessus.
2. Récurrence de phase au porteur + excès en phase jusqu'à t²,
   formalisés dans le privé.
3. Identité d'objet au même u / borne bilatère autres Tours :
   le verrou restant.
