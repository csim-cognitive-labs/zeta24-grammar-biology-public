# Point break / plafond — titration de l'ordre (2026-12-14)

Verdict : **pas de point break net, pas de plafond type seuil**.
La statistique s'érode continûment quand on mélange l'ordre, avec
deux lois propres selon l'objet : protéines quasi **linéaire en
(1-p)**, premiers en **(1-p)²**. Sigmoïde et rupture nette battues
partout en AIC. Étiquette : préliminaire, un protocole de
dégradation, pas une loi physique.

Scripts `titration_point_break.py`, journaux `docs/point_break_run.log`
et `docs/point_break_interfaces.log`, bruts
`docs/point_break_results.json`, `docs/point_break_interfaces.json`.

## Protocole

Fraction p des positions choisie au hasard, familles/valeurs
permutées entre positions choisies, composition exactement
constante. p = 0 à 1 par pas de 0,05, 20 répétitions (10 interfaces).
Modèles ajustés sur la courbe moyenne, AIC : linéaire, quadratique,
(1-p)², sigmoïde logistique, rupture piecewise à point libre.

## Protéines, métrique de jonction 0,292

Réplication 1 991 protéines, données locales. Base 0,2919.

| p mélangé | métrique | ratio |
|---|---|---|
| 0 | 0,2919 | 1,00 |
| 0,25 | 0,2171 | 0,74 |
| 0,50 | 0,1446 | 0,50 |
| 0,75 | 0,0710 | 0,24 |
| 0,90 | 0,0278 | 0,10 |
| 1,00 | -0,0010 | 0,00 |

Meilleur modèle quadratique quasi linéaire
(0,292 - 0,301p + 0,008p², AIC -312), linéaire proche (-294),
rupture -233, sigmoïde -190, (1-p)² -132. Moitié du signal perdue
à p = 0,50, 90 % à p = 0,90. Érosion proportionnelle à la fraction
d'ordre détruite, aucun seuil.

## Premiers, écarts normalisés

Crible 20M, 1 270 607 premiers, 1 270 606 écarts / log p.
Lag-1 de base -0,0432, alternance terciles 0,0913.

| p mélangé | lag-1 ratio | alternance ratio |
|---|---|---|
| 0 | 1,00 | 1,00 |
| 0,25 | 0,56 | 0,57 |
| 0,50 | 0,25 | 0,25 |
| 0,75 | 0,08 | 0,07 |
| 1,00 | 0,00 | 0,00 |

Meilleur modèle **(1-p)²** (AIC -348 lag-1, -328 alternance),
quadratique libre quasi identique. Moitié perdue dès p = 0,30,
90 % à p = 0,70. Lecture : la corrélation entre écarts voisins
exige deux voisins intacts, probabilité (1-p)², d'où la loi.
Pas de rupture, pas de plafond.

## Interfaces deux entités, M1 et M2

600 complexes du pilote interfaces, mêmes définitions.

- M1 base 0,0313 : quasi linéaire comme la jonction protéine
  (quadratique AIC -337, linéaire -335, rupture -288,
  sigmoïde -285). Ratio 0,52 à p = 0,50, encore 0,12 à p = 0,95,
  résidu 0,0026 à p = 1 = niveau des contrôles permutation.
- M2 base 0,0052 : chute plus rapide, quadratique AIC -346,
  ratio 0,43 à p = 0,20, 0,18 à p = 0,50, bruit dès p ≈ 0,55.
  Cohérent avec un effet à deux côtés : dégrader les deux
  partenaires coûte plus vite, proche de l'esprit (1-p)² sans
  l'atteindre proprement (bruit, petit effet).

## Lecture plafond / Alpöge

Aucun plafond-seuil où la statistique tiendrait puis s'effondrerait :
ni plateau, ni rupture nette, dans les trois objets. La forme de
la courbe renseigne sur la structure de la statistique : un côté
(protéine, interface M1) → linéaire ; deux voisins/deux côtés
(premiers lag-1, face-à-face M2) → plus rapide, type (1-p)².
C'est un diagnostic d'ordre de corrélation, utile pour classer les
métriques, pas un analogue du plafond d'Alpöge au sens d'une borne
qui force une conclusion. Ne pas surrevendre.

## Limites

- Un seul mode de dégradation (permutation de positions choisies) ;
  dégradation par blocs, bruit d'état ou troncature donneraient
  d'autres courbes.
- AIC sur courbe moyenne 21 points, pas sur répétitions brutes.
- Premiers : écarts jusqu'à 20M seulement, lag-1 connu faible.
- Interfaces : M2 petit et bruité, forme seulement indicative.
