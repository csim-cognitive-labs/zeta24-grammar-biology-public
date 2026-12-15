# Métapatterns entre protéines — grammaires entières comparées

Date : 2026-12-15. Plan 1/8. Objet : les transitions et leur dynamique,
pas la classification de la protéine (déjà connue). Alphabet établi H/S/B.
Résultats antérieurs rappelés sans les re-démontrer : métrique de jonction
0,292 sur 1 991 protéines nouvelles, entrée +0,65 / sortie −0,66, optimum
de persistance ~4, PDB dédupliqué 0,54, deux entités v2 répliquée
(627 assemblages, M1 +0,0277, M2 +0,0041, M4 +0,0650).

## Pré-enregistrement (écrit avant tout calcul de cette analyse)

Données locales uniquement : `results_replication.json` (1 991 protéines,
796 413 résidus, longueurs 120–800, séquences de familles H/S/B et degré
de contact par résidu) et, comme échantillon externe disjoint,
`results_v3.json` (249 protéines, aucun accession commun vérifié).
Aucune donnée nouvelle téléchargée. Unité indépendante = la protéine
(bootstrap et plis par protéine, jamais par résidu).

Signature grammaticale par protéine : composition H/S/B, matrice de
transition 3×3 normalisée par ligne, statistiques de runs par état
(longueur moyenne, fraction de runs de longueur 1, fraction ≥5), taux de
jonction, entropie de transition, longueur moyenne de run.

Hypothèses et critères de passage, fixés à l'avance :

1. **Familles de grammaires.** K-means (k=4 primaire ; 3, 5, 6 en
   sensibilité) sur les signatures standardisées résidualisées sur la
   composition et log-longueur. Famille « réelle » seulement si :
   silhouette ≥ 0,15, stabilité médiane ARI ≥ 0,6 sous sous-échantillon
   80 % des protéines, silhouette supérieure d'au moins 0,05 au contrôle
   permuté (résidus mélangés dans chaque protéine, composition
   préservée), et ARI ≤ 0,6 contre un clustering composition-seule
   (sinon ce n'est que de la composition déguisée). Sinon : partition
   descriptive, verdict préliminaire/frontière.
2. **Métapatterns motifs.** Fréquences de trigrammes (27) et 4-grammes
   (81) contre attente Markov-1 globale ; distributions de longueurs de
   runs par état contre géométrique de même probabilité de sortie ;
   corrélation des longueurs de runs consécutifs (log) contre mélange
   des runs. Motif retenu si |log2(observé/attendu)| ≥ 0,15 avec IC
   bootstrap-protéine 95 % excluant 0 (multiplicité 27/81 signalée) ;
   corrélation retenue si |r| ≥ 0,05 et p de permutation < 0,01.
3. **Prédicteur de transitions hors échantillon.** 5 plis groupés par
   protéine, prédire l'état suivant. Baselines : composition globale,
   Markov-1. Extensions : Markov-2, Markov-3, Markov-1+durée du run en
   cours (buckets 1,2,3,4,5–7,8+), Markov-2+durée, Markov-1 par famille
   (assignation transductive sur signature entière, étiquetée comme
   telle). Lissage α=1. Métrique primaire : log-loss (nats/résidu),
   secondaire : exactitude. Gain métapattern revendiqué si
   Δlog-loss ≥ 0,005 nats contre Markov-1, IC bootstrap-protéine 95 %
   excluant 0, et gain du contrôle permuté (composition préservée)
   inférieur à la moitié du gain observé. « Répliqué » seulement si le
   même modèle garde le même signe et Δ ≥ 0,002 sur l'externe v3
   (entraîné sur la réplication entière). Expérience B : première moitié
   de chaque protéine de test pour estimer Markov propre / assigner la
   famille, prédiction sur la seconde moitié, contre Markov-1 global.
4. **Familles et métrique de jonction.** Métrique par protéine
   (changement de degré moyen ±5 à l'entrée S→H moins celui à la sortie
   H→S, ≥5 événements de chaque type). Effet de famille revendiqué si
   η² ≥ 0,02 après résidualisation composition+log-longueur, p de
   permutation des étiquettes < 0,01, et gain de R² hors échantillon
   (ridge 5 plis, composition+grammaire contre composition seule)
   ≥ 0,02. Sinon frontière.

Verdicts possibles par axe : répliqué / préliminaire / frontière.
Aucune revendication causale, aucun prédicteur de protéine, aucune
publication dans ce plan.

## Résultats

Script : `metapatterns_proteins.py` (+ contrôle de confusion exploratoire
`metapatterns_proteins_confound_check.py`), chiffres complets :
`docs/metapatterns_proteins_results.json`, log :
`docs/metapatterns_proteins_run.log`. Rien publié, rien poussé.

**Verdict global : un métapattern répliqué (la grammaire entière prédit
la force de jonction de la protéine, au-delà de la composition), un
motif contrôlé mais à répliquer en externe (récurrence des B à distance
2), et deux frontières nettes (pas de familles naturelles séparées ;
le prédicteur de transitions ne dépasse Markov-1 que faiblement, sous
le seuil pré-enregistré).**

### 1. Familles de grammaires — frontière (partition descriptive stable, pas de familles naturelles)

K-means k=4 sur signatures résidualisées composition+longueur :
silhouette 0,142 (seuil 0,15 non atteint), contrôle permuté
(composition préservée) 0,120, écart 0,022 (seuil 0,05 non atteint).
Stabilité sous sous-échantillon 80 % : ARI médian 0,915 — la partition
est stable, mais c'est un découpage stable d'un continuum, pas des
familles séparées. ARI 0,04 contre le clustering composition-seule :
le découpage n'est pas de la composition déguisée (compositions des
4 groupes quasi identiques, H 0,377–0,391). Sensibilité : silhouette
k=3 : 0,145, k=5 : 0,114, k=6 : 0,117 — aucun k ne sépare.

Profils (descriptifs) : groupe 1 « persistant » (n=356, P(H→H)=0,447,
P(S→S)=0,529, run moyen 1,92, taux de jonction 0,520) ; groupe 3
« alternant » (n=491, P(H→H)=0,343, run moyen 1,60, jonction 0,622) ;
groupe 2 « B persistant » (n=345, P(B→B)=0,249 contre ~0,135 ailleurs) ;
groupe 0 intermédiaire (n=799).

### 2. Motifs métapatterns — préliminaire fort (contrôlé, réplication externe à faire)

Contre Markov-1 global, les motifs centrés B dominent : BBB
log2(observé/attendu)=+0,55, BBBB +1,61, BHB +0,43, BSB +0,35 ;
déplétions SBB −0,23, BBS −0,19 (IC bootstrap-protéine excluant 0).
Contrôle décisif ajouté en robustesse (exploratoire, étiqueté comme
tel) : attente sous Markov-1 **propre à chaque protéine**, qui retire
l'hétérogénéité entre protéines. BBB tombe à +0,13 (sous le seuil
0,15 : une grande part était de l'hétérogénéité), mais la récurrence
des B à distance 2 survit : BHB +0,23 [0,19 ; 0,27], BSB +0,18
[0,15 ; 0,21], et en 4-grammes BHBB +0,51, BBHB +0,51, BBBB +0,49,
BBSB +0,39 ; déplétion SBB −0,16. Lecture : un B (Gly/Pro, casseur)
tend à réapparaître un ou deux résidus plus loin, au-delà de ce que
la grammaire Markov-1 de la protéine elle-même prédit. Multiplicité
27/81 motifs : seuls les motifs ci-dessus, largement au-dessus du
seuil, sont retenus.

Longueurs de runs contre géométrique : H et S proches de la
géométrique ; B en excès aux deux bouts (runs de 1 : 0,845 contre
0,828 ; runs ≥5 : 0,0035 contre 0,0009), cohérent avec un mélange
de contextes B. Corrélation des longueurs de runs consécutifs
(log) : r=−0,059 sur 460 333 paires, permutation intra-protéine
p<0,005 (moyenne permutée +0,009) ; par type de transition
−0,02 à −0,04. Passe le critère pré-enregistré (|r|≥0,05) mais
effet petit : un long run tend faiblement à être suivi d'un run court.

### 3. Prédicteur de transitions hors échantillon — préliminaire (sous le seuil)

5 plis par protéine, log-loss nats/résidu : composition 0,9833,
Markov-1 0,9819 (Markov-1 ne bat la composition que de 0,0014).
Gains contre Markov-1, IC bootstrap-protéine excluant 0 et contrôle
permuté ~0,0003 : Markov-3 +0,0039, Markov-1 par famille
(transductif) +0,0035, Markov-2+durée +0,0030, Markov-1+durée
+0,0021, Markov-2 +0,0015. **Aucun n'atteint le seuil pré-enregistré
de 0,005** : il y a de la structure au-delà de Markov-1 (contexte long
et durée du run comptent), mais faible ; exactitude ~49,3–49,7 %
partout. Externe v3 (249 protéines) : mêmes signes, Markov-3 +0,0019,
famille transductive +0,0034.

Piège identifié et mesuré : le gain « famille » est transductif
(assignation sur la signature entière de la protéine prédite).
Assignée depuis la première moitié seulement, la famille **nuit**
(−0,0014 contre Markov-1 global, prédiction seconde moitié), alors
que le Markov-1 propre à la protéine estimé sur sa première moitié
gagne +0,0036. L'hétérogénéité grammaticale entre protéines est
réelle, mais 4 familles grossières ne la capturent pas de façon
utilisable en prédiction ; la grammaire propre de chaque protéine,
si, modestement.

### 4. Grammaire entière et force de jonction — répliqué (association prédictive, pas causale)

Métrique de jonction par protéine (1 988 protéines avec ≥5 entrées et
≥5 sorties ; moyenne 0,281, écart-type entre protéines 0,285) :
η² des 4 groupes 0,048 brut, 0,053 après résidualisation
composition+longueur, p de permutation <0,0005. Moyennes par groupe :
persistant 0,161, B-persistant 0,247, alternant 0,317,
intermédiaire 0,326 — à composition égale, une grammaire persistante
a une jonction environ deux fois plus faible qu'une grammaire
alternante. Ridge hors échantillon : R² composition seule 0,018,
composition+grammaire 0,161 (gain 0,143, seuil 0,02 largement passé).
Confirmation externe exploratoire sur v3 (249 protéines, modèle
entraîné sur la réplication) : même ordre des groupes
(0,187 / 0,236 / 0,335 / 0,391), η² résidualisé 0,083, R² externe
composition −0,017 contre composition+grammaire +0,187.

Confusion mesurée, à ne pas cacher : la métrique de jonction croît
mécaniquement avec le niveau de degré (r=0,55 avec le degré moyen,
0,40 avec le pLDDT moyen ; R² composition+degré+pLDDT = 0,338).
La grammaire ajoute encore +0,041 de R² au-delà
(0,338 → 0,378), au-dessus du seuil de 0,02 : l'association n'est
pas qu'un proxy de repliement, mais une bonne part du gain brut
0,143 l'était. Conducteurs univariés : fraction de runs S ≥5
(r=−0,16), P(S→H) (+0,15), run moyen (−0,13), taux de jonction
(+0,13). Aucune lecture causale : signature et métrique viennent de
la même séquence, le degré est la variable structurale indépendante.

## Limites

Alphabet H/S/B grossier (3 états) ; degré issu des structures
AlphaFold du jeu local ; longueurs plafonnées 120–800, échantillon
local unique pour les motifs (pas de réplication externe des motifs
B?B dans ce plan) ; k-means impose des groupes à un continuum ;
motifs testés en nombre (27/81) ; gain prédicteur réel mais petit,
sous le seuil fixé ; effet jonction partiellement proxy degré/pLDDT
(gain net +0,041). Rien ici ne classe les protéines, ne prédit une
fonction, ni n'établit une cause.

## Suite proposée

1. Répliquer le motif B?B et la corrélation run-run sur un échantillon
   externe frais (PDB expérimental dédupliqué déjà local), critères
   ci-dessus inchangés. (recommandé)
2. Prédicteur hiérarchique : Markov propre à la protéine régularisé
   vers un prior appris sur signatures continues (pas 4 familles),
   seuil 0,005 maintenu.
3. Jonction : tester si le gain net +0,041 survit sur PDB expérimental
   et à alphabet raffiné (sensibilité d'états déjà établie 0,21–0,37).
