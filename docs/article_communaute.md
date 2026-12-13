# Ce qui se décide à la jonction : une grammaire des transitions pour les interactions protéiques

## Résumé

Nous ne classons pas la protéine, elle est déjà connue. Nous étudions la
dynamique des mouvements le long de sa séquence — les transitions entre états
hydrophobe, surface et rupture — et leurs relations avec les interactions
entre objets, les contacts spatiaux prédits par AlphaFold. Sur 249 protéines
et 98 926 résidus, la trajectoire dominante S→H→S fait naître l'interaction à
l'entrée (+0,71) et la rompt à la sortie (−0,72). Une réplication indépendante
sur 1 991 protéines disjointes et 796 413 résidus retrouve la métrique de
jonction à 0,292 (contre 0,323), la symétrie naissance/rupture à +0,65/−0,66
sur 115 738 trajectoires S→H→S, et l'optimum de persistance à longueur 4.
Les contrôles par permutation, shuffle de runs et shuffle markovien donnent
≈ 0, au pilote comme à grande échelle. La dynamique améliore la prédiction du
degré d'interaction au-delà de la composition (AUC 0,701 contre 0,694 en
réplication), mais pas celle de la confiance AlphaFold. Un pilote gènes sur le
chromosome 21 montre que la jonction d'épissage est aussi un lieu de
changement de régime. Nous présentons la méthode, les résultats, leurs limites,
et un appel à réplication et à critique.

## Introduction

Les séquences biologiques ont une grammaire : c'est connu, des modèles de
Markov cachés aux modèles de langage de protéines, et la syntaxe des motifs
régulateurs est un champ actif. Notre point de départ est différent. Il vient
d'un travail de formalisation autour de l'hypothèse de Riemann, Zeta24, où les
objets — les nombres premiers — sont connus, et où la structure est portée par
les écarts entre eux, leurs transitions, et un point de rencontre privilégié,
le premier partagé entre deux écarts consécutifs.

Transposée aux protéines, la question devient : les objets sont les résidus,
connus ; les mouvements sont les transitions d'état le long de la chaîne ; les
interactions sont les contacts que le repliement crée entre objets éloignés
dans la séquence. Comment la dynamique des mouvements produit-elle le graphe
des interactions ? Et existe-t-il un analogue du premier partagé, un lieu où
l'interaction se décide ?

## Méthode

Chaque résidu est réduit à un état : H hydrophobe, S surface (polaire ou
chargé), B rupture (glycine, proline). Nous classons d'abord les patterns de
transitions (mots de longueur 3 à 5 sur le protéome humain, 11,4 millions de
transitions), puis les familles de patterns, puis les méta-patterns en triplets
de runs, et les répétitions. Sur un échantillon AlphaFold de 249 protéines,
nous mesurons le degré d'interaction de chaque résidu (contacts CB < 8 Å,
séparation de séquence ≥ 12), le changement de degré à chaque jonction de
régime, et les trajectoires complètes : naissance à l'entrée d'un run H,
persistance pendant le séjour, rupture à la sortie.

Validation : permutation à composition constante, shuffle à longueurs de runs
constantes, shuffle markovien, bootstrap par protéine, split-half, contrôle
négatif sur les runs de surface. Métriques pré-enregistrées avant les contrôles.

## Résultats

**La jonction décide.** Entrer dans l'état H fait naître l'interaction
(Δ degré S→H +0,106, B→H +0,176), en sortir la rompt (H→S −0,217). La
métrique combinée vaut 0,323 ; les trois contrôles donnent ≈ 0 ; le bootstrap
par protéine donne un intervalle de confiance à 95 % de [0,293 ; 0,357] ; les
deux moitiés de l'échantillon donnent 0,322 et 0,324.

**La trajectoire dominante est symétrique.** S→H→S, présente dans les 249
protéines, naissance +0,71, rupture −0,72. Encadrée par des ruptures,
B→H→B, la trajectoire ne décolle pas : degré 2,30, naissance +0,23.

**La persistance amplifie, puis sature.** Degré moyen selon la longueur du
séjour en H : 2,81, 2,99, 3,53, 3,89 à longueur 4, puis 3,53. Le contrôle
négatif va dans l'autre sens : le degré des runs de surface décroît avec la
longueur.

**La dynamique parle des interactions, pas de la confiance du modèle.**
Prédire un degré d'interaction élevé : composition AUC 0,674, dynamique seule
0,638, combiné 0,688. Prédire une faible confiance AlphaFold : combiné 0,772
contre composition 0,774, aucun gain. C'est cohérent avec le cadre : nous
étudions les mouvements et leurs interactions, pas l'objet ni le modèle.

## Limites

Structures prédites et non expérimentales pour l'essentiel. États grossiers à
trois familles. L'effet est statistique, pas un théorème : la biologie n'est
pas l'arithmétique. La réplication indépendante est faite ; restent la
comparaison aux structures expérimentales PDB, la prédiction d'inclusion
d'exon pour les gènes, et la stratification par famille de protéines. Nous ne revendiquons ni la découverte
d'une grammaire des séquences, ni un outil prédictif concurrent d'AlphaFold :
la contribution visée est un formalisme — transitions, jonctions, défaut local,
trajectoires naissance/persistance/rupture — validé par contrôles, et sa
formalisation en Lean.

## Appel à la communauté

Nous cherchons trois choses. D'abord, une réplication critique : le protocole
et le code sont ouverts à la relecture, et un résultat négatif propre nous
intéresse autant qu'une confirmation. Ensuite, des regards de biologistes sur
les extensions proposées — jonctions d'épissage, syntaxe des enhancers,
mutations de jonction et pathogénicité — et sur les contrôles qui manquent.
Enfin, des regards de formalisateurs : les identités de balance et de
trajectoire méritent d'être énoncées proprement, comme la grammaire des
premiers l'a été dans Zeta24, en séparant ce qui se prouve de ce qui se mesure.

Ce qui se décide à la jonction, dans les nombres comme dans les protéines,
mérite d'être regardé de près.

*Charles Similia — projet Zeta24 / Grammar Biology, décembre 2026.*
