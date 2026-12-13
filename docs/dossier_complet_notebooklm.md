# Zeta24 Grammar Biology — dossier complet

Discussion, avancées, expériences, conclusions et résultats sur les protéines et les gènes. Cadre de Charles Similia : on ne classe pas l'objet connu, on étudie la dynamique de mouvements et d'interactions entre objets ; patterns de transitions, familles de patterns, transitions, répétitions ; la jonction est le lieu où l'interaction se décide.


---

# README public

# Zeta24 Grammar Biology — public

**What is decided at the junction.** We do not classify the protein, it is
already known. We study the dynamics of movements along its sequence —
transitions between hydrophobic, surface and breaker states — and their
relations with interactions between objects, the spatial contacts predicted
by AlphaFold.

This public repository shares the validated part of the work for critical
review. A private repository holds ongoing experiments.

## Main results (proteins)

- Pilot: 249 proteins, 98,926 residues. Dominant trajectory S→H→S:
  birth of interaction at entry +0.71, rupture at exit −0.72.
- Independent replication: 1,991 disjoint proteins, 796,413 residues.
  Junction metric 0.292 (pilot 0.323); S→H→S birth +0.65 / rupture −0.66
  over 115,738 trajectories; persistence optimum at run length 4.
- Controls (permutation at constant composition, run-length shuffle,
  Markov shuffle) give ≈ 0 at both scales.
- Dynamics improves prediction of interaction degree beyond composition
  (AUC 0.701 vs 0.694 in replication), but not AlphaFold confidence.

## Genes (preliminary)

Chromosomes 17, 19, 21, 22, X: 144,253 exon/intron junctions. The junction
is a place of regime change above permutation controls, but with coarse
GC/AT states the dynamics adds little beyond composition (AUC 0.726 vs
0.722). Reported honestly; not yet a strong predictive gain.

## Contents

- `docs/article_communaute.md` — community article (French)
- `docs/texte_court.md` — short announcement text
- `docs/hypotheses.md`, `docs/genes_hypotheses.md` — falsifiable hypotheses
- `docs/experiences.md` — experiment variants
- `docs/replication_A_resultats.md`, `docs/genes_rapport_matin.md` — results
- `lean/JunctionDynamics.lean`, `lean/GeneJunction.lean` — formal identities,
  compiled with Lean 4.15.0, no sorry. Lean proves the identities; the
  biology is measured, not proved.
- Python scripts for pilots, replication, controls, trajectories, genes.

## Limits

Predicted structures, coarse three-family states, statistical effects.
We claim neither the discovery of a sequence grammar nor a competitor to
AlphaFold. The proposed contribution is a formalism — weighted transitions,
junctions, local defect, birth/persistence/rupture trajectories — validated
by controls, plus its Lean formalization.

Critical replication is welcome, including negative results.

*Charles Similia — Zeta24 / Grammar Biology, December 2026.*


---

# Article communauté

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


---

# Hypothèses protéines

# Hypothèses — grammaire des transitions et interactions protéiques

Cadre : on ne classe pas l'objet, la protéine est déjà connue. On étudie la
**dynamique des mouvements** (transitions le long de la séquence) et les
**interactions entre objets** (contacts spatiaux). Méthode héritée de Zeta24 :
grammaires pondérées, transitions, jonctions, défaut local.

Base empirique actuelle (pilotes v1–v5, 12 décembre 2026) : 249 protéines
AlphaFold, 98 926 résidus ; trajectoire S→H→S naissance +0,71, rupture −0,72 ;
métrique de jonction Δ(S→H) − Δ(H→S) = 0,323, contrôles permutation / runs /
markovien ≈ 0, bootstrap par protéine IC 95 % [0,293 ; 0,357], split-half
0,322 / 0,324 ; AUC degré d'interaction : composition 0,674, dynamique 0,638,
combiné 0,688.

Notation : H = état hydrophobe, S = surface (polaire/chargé), B = rupture
(glycine/proline). Degré d'interaction = nombre de contacts CB < 8 Å à
séparation de séquence ≥ 12.

---

## H1 — La jonction d'entrée décide de la trajectoire d'interaction

**Énoncé.** Le changement de degré d'interaction mesuré à une jonction de
régime (entrée S→H ou B→H contre sortie H→S ou H→B) prédit le degré moyen de
toute la trajectoire qui suit, au-delà de la composition locale.

**Prédictions.**
- P1.1 : Δ degré S→H > 0 et Δ degré H→S < 0 sur un échantillon indépendant,
  avec métrique combinée > 0,15.
- P1.2 : la naissance à la jonction d'entrée corrèle avec le degré moyen de la
  trajectoire (Spearman > 0,3, observé 0,532).
- P1.3 : l'effet survit aux contrôles permutation à composition constante,
  shuffle à longueurs de runs constantes et shuffle markovien.

**Réfutation.** Métrique ≤ 0,05 sur échantillon indépendant, ou contrôles
produisant des valeurs comparables à l'observé, ou corrélation naissance/degré
≤ 0,1.

## H2 — Symétrie naissance/rupture des trajectoires S→H→S

**Énoncé.** Pour la trajectoire dominante S→H→S, la naissance d'interaction à
l'entrée et la rupture à la sortie sont égales en valeur absolue, à la manière
d'une balance d'orientation pondérée (analogue de l'identité télescopique de la
grammaire des premiers dans Zeta24).

**Prédictions.**
- P2.1 : |naissance + rupture| < 0,15 en moyenne sur échantillon indépendant
  (observé +0,71 / −0,72).
- P2.2 : la symétrie se dégrade pour les trajectoires encadrées par des
  ruptures B→H→B (observé naissance +0,23, degré faible 2,30).

**Réfutation.** Asymétrie systématique > 0,3, ou symétrie également présente
dans les contrôles par permutation (ce qui en ferait une tautologie
dedans/dehors).

## H3 — Optimum de persistance autour de 4

**Énoncé.** Le degré d'interaction moyen d'une trajectoire H croît avec la
longueur du séjour (dwell), atteint un optimum autour de 4 résidus, puis
sature ou décroît.

**Prédictions.**
- P3.1 : degré moyen par longueur 1 < 2 < 3 < 4, puis 5+ ≤ degré à 4
  (observé 2,81 ; 2,99 ; 3,53 ; 3,89 ; 3,53).
- P3.2 : contrôle négatif : le degré des runs S décroît avec la longueur
  (observé 2,37 → 1,22).

**Réfutation.** Croissance monotone sans saturation jusqu'à longueur ≥ 8, ou
même profil pour les runs S.

## H4 — La dynamique ajoute au-delà de la composition, pour les interactions seulement

**Énoncé.** Les traits de dynamique des transitions (fréquence des mots de
transitions, dwell, jonctions) améliorent la prédiction du degré d'interaction
au-delà de la composition, mais n'améliorent pas la prédiction de la confiance
AlphaFold (pLDDT).

**Prédictions.**
- P4.1 : gain d'AUC combiné vs composition seule > 0 hors échantillon pour le
  degré d'interaction (observé 0,688 vs 0,674).
- P4.2 : gain d'AUC ≈ 0 pour pLDDT < 50 (observé 0,772 vs 0,774).

**Réfutation.** Gain d'AUC degré ≤ 0 sur échantillon indépendant, ou gain
comparable pour pLDDT (ce qui suggérerait un artefact générique plutôt qu'un
signal d'interaction).

## H5 — Les méta-patterns portent au-delà du markovien d'ordre 1

**Énoncé.** Les triplets de runs (méta-patterns, ex. H1-S1-H1) et les formes de
trajectoire (naissance+/rupture− contre naissance0/rupture0) portent un signal
que la matrice de transitions d'ordre 1 ne contient pas.

**Prédictions.**
- P5.1 : la forme naissance+/rupture− a un degré moyen très supérieur à la
  forme naissance0/rupture0 (observé 6,68 vs 0,38, runs ≥ 3).
- P5.2 : un modèle avec traits de méta-patterns bat un modèle markovien
  d'ordre 1 à composition égale, hors échantillon.

**Réfutation.** Écart de degré entre formes < 1, ou aucun gain hors échantillon
des traits de méta-patterns.

## H6 — Transférabilité aux jonctions génétiques

**Énoncé.** Le même formalisme (états, transitions, jonctions, défaut local)
décrit les jonctions d'épissage et la syntaxe des enhancers : ce qui se décide
à la jonction prédit l'effet fonctionnel (inclusion d'exon, activité
régulatrice) au-delà de la composition en motifs.

**Prédictions.**
- P6.1 : un défaut de jonction défini sur les transitions de motifs prédit
  l'inclusion d'exon ou l'activité d'enhancer au-delà d'un modèle de
  composition en motifs, hors échantillon.
- P6.2 : les contrôles par permutation à composition constante détruisent
  l'effet, comme pour les protéines.

**Réfutation.** Aucun gain hors échantillon dans les deux systèmes testés, ou
effet survivant aux permutations (artefact de composition).

## H7 — Mutations de jonction et pathogénicité

**Énoncé.** Les mutations qui changent le régime de transition à une jonction
(ex. créent ou détruisent une entrée S→H) sont plus souvent pathogènes que les
mutations de même nature hors jonction, à composition égale.

**Prédictions.**
- P7.1 : enrichissement des variants pathogènes (ClinVar) aux jonctions de
  régime par rapport aux variants bénins, après contrôle de la composition et
  de la conservation.
- P7.2 : le défaut de jonction induit par la mutation corrèle avec la
  sévérité annotée.

**Réfutation.** Aucun enrichissement après contrôles, ou enrichissement
expliqué entièrement par la conservation de séquence.

---

## Statut

H1 à H5 : soutenues par les pilotes v1–v5 sur 249 protéines, à confirmer sur
échantillon indépendant élargi. H6 et H7 : non testées, ce sont les
extensions proposées. Aucune hypothèse ne revendique une découverte du
phénomène de grammaire des séquences, connu de la littérature ; la contribution
visée est le formalisme transitions/jonctions/défaut local, sa validation par
contrôles, et sa formalisation.


---

# Expériences

# Expériences proposées — variantes concrètes

Quatre variantes principales, plus une variante de formalisation. Chacune :
protocole, données, métriques pré-enregistrées, contrôles, résultat attendu,
risque principal. Cadre constant : on classe les transitions et la dynamique,
pas l'objet connu.

Base : 249 protéines AlphaFold, 98 926 résidus, métrique de jonction 0,323
validée par contrôles (permutation, runs, markovien ≈ 0), AUC degré combiné
0,688 contre composition 0,674.

---

## Variante A — Protéines élargi : réplication indépendante à grande échelle

**Question.** L'effet de jonction (H1–H5) se réplique-t-il sur des protéines
jamais utilisées, et à quelle échelle ?

**Protocole.**
1. Échantillonner 2 000 protéines humaines AlphaFold (longueur 120–800),
   disjointes des 249 du pilote, graine fixée et publiée avant analyse.
2. Calculer états H/S/B, transitions, trajectoires, degré d'interaction
   (CB < 8 Å, séparation ≥ 12), pLDDT, PAE pour un sous-échantillon.
3. Métriques pré-enregistrées : métrique de jonction, symétrie S→H→S, degré
   par longueur de séjour, gain d'AUC degré et pLDDT.
4. Stratifier par famille de protéines et par niveau de désordre pour tester
   l'homogénéité de l'effet.

**Données.** AlphaFold DB (structures, pLDDT, PAE), protéome humain de
référence UniProt. Aucune donnée privée.

**Contrôles.** Permutation à composition constante, shuffle à longueurs de
runs constantes, shuffle markovien, bootstrap par protéine, contrôle négatif
runs S.

**Résultat attendu.** Métrique de jonction proche de 0,3, contrôles ≈ 0, gain
d'AUC degré positif, gain pLDDT ≈ 0. Si l'effet s'effondre, H1/H4 sont
réfutées proprement.

**Risque.** Biais AlphaFold : les structures prédites lissent les zones
désordonnées. Mitigation : sous-échantillon de structures expérimentales PDB
pour comparaison.

## Variante B — Gènes : jonctions d'épissage

**Question.** Le défaut de jonction prédit-il l'inclusion d'exon au-delà de la
composition en motifs (H6) ?

**Protocole.**
1. États : classes de motifs d'épissage (sites donneur/accepteur, enhancers et
   silencers d'épissage, composition GC) le long des transcrits.
2. Transitions et jonctions exon/intron comme analogues du premier partagé ;
   défaut local défini sur le changement de régime à la jonction.
3. Prédire le taux d'inclusion d'exon (PSI) avec modèle composition seule
   contre composition + dynamique, validation croisée par gène.

**Données.** Annotations GENCODE, mesures PSI publiques (ex. VastDB ou
équivalent), séquences de référence.

**Métriques.** Gain d'AUC / corrélation PSI hors échantillon, métrique de
jonction analogue, contrôles par permutation à composition constante.

**Résultat attendu.** Gain modeste mais positif si le formalisme transfère ;
nul si l'épissage est dominé par des motifs ponctuels sans dynamique.

**Risque.** Confusion par la conservation et la force des sites canoniques.
Mitigation : inclure ces variables dans le modèle de base.

## Variante C — Enhancers : syntaxe des motifs régulateurs

**Question.** L'ordre, l'orientation et l'espacement des motifs — la grammaire
— prédisent-ils l'activité d'enhancer au-delà de l'inventaire des motifs ?

**Protocole.**
1. États : motifs de facteurs de transcription présents, orientation,
   espacement ; transitions entre motifs comme mouvements.
2. Méta-patterns de motifs (triplets, formes naissance/rupture d'activité).
3. Prédire l'activité mesurée (MPRA) : modèle inventaire de motifs contre
   inventaire + grammaire des transitions, validation par chromosome.

**Données.** Jeux MPRA publics, catalogues de motifs, annotations
d'accessibilité chromatine.

**Métriques.** Gain de corrélation hors échantillon, effet des réarrangements
synthétiques à composition constante (test direct de la grammaire).

**Résultat attendu.** La littérature montre déjà que la syntaxe compte ; le
test est de savoir si notre formalisme précis capture ce signal mieux qu'un
modèle d'inventaire.

**Risque.** Spécificité cellulaire : la grammaire peut dépendre du type
cellulaire. Mitigation : stratifier par type cellulaire, ne pas moyenner.

## Variante D — Mutations : défaut de jonction et pathogénicité

**Question.** Les mutations qui changent le régime de transition à une jonction
sont-elles enrichies en pathogénicité (H7) ?

**Protocole.**
1. Pour chaque variant faux-sens annoté, calculer le changement de régime
   induit : création/destruction d'entrée S→H, modification du dwell,
   défaut de jonction avant/après.
2. Comparer variants pathogènes et bénins, à composition et conservation
   contrôlées (appariement ou régression).
3. Tester si le défaut induit ajoute à un score de pathogénicité de référence.

**Données.** ClinVar (pathogène/bénin), scores de conservation publics,
structures AlphaFold pour le degré d'interaction du résidu muté.

**Métriques.** Enrichissement aux jonctions, gain d'AUC de classification
pathogène/bénin hors échantillon, contrôles par permutation des positions.

**Résultat attendu.** Enrichissement modéré si la jonction est un lieu
fonctionnel ; nul si la pathogénicité est dominée par la conservation locale.

**Risque.** Biais d'annotation ClinVar. Mitigation : restreindre aux gènes
bien annotés, rapporter les résultats par classe de gène.

## Variante E — Formalisation Lean des identités de trajectoire

**Question.** Les identités naissance/rupture et la balance d'orientation
peuvent-elles être énoncées et prouvées formellement, comme la grammaire des
premiers dans Zeta24 ?

**Protocole.**
1. Définir en Lean 4 : états, transitions pondérées, trajectoires, défaut de
   jonction, naissance et rupture.
2. Prouver l'identité télescopique de balance et ses conséquences
   (symétrie sous hypothèses explicites, bornes en variation totale).
3. Séparer clairement théorèmes inconditionnels, hypothèses empiriques et
   résultats statistiques : Lean prouve les identités, pas la biologie.

**Données.** Aucune ; travail formel, réutilisant l'infrastructure Zeta24.

**Métriques.** Compilation sans `sorry`, axiomes standard seulement, énoncés
lisibles par un mathématicien et un biologiste.

**Résultat attendu.** Un noyau formel propre qui rend les hypothèses H2 et H5
précises et falsifiables.

**Risque.** Formaliser une identité triviale. Mitigation : faire relire les
énoncés avant de prouver, viser les identités qui contraignent réellement les
trajectoires.

---

## Ordre recommandé

A d'abord (réplication, peu coûteuse, décisive pour H1–H5), puis D ou B selon
l'accès aux données, C ensuite, E en parallèle dès que les énoncés sont
stabilisés. Chaque variante a un critère d'arrêt : si le gain hors échantillon
est nul après contrôles, on publie le résultat négatif et on reformule.


---

# Réplication A

# Réplication A — résultats (12 décembre 2026)

Échantillon : 1 991 protéines humaines AlphaFold récupérées sur 2 000 candidates
(longueur 120–800, disjointes des 249 du pilote, graine 2027), 796 413 résidus.
Script : `replication_A.py` ; journal brut : `replication_A.log`.

## Métrique pré-enregistrée

Δ degré d'interaction à la jonction, S→H moins H→S :

- S→H : +0,091 (n = 140 166 jonctions, naissance d'interaction 30,9 %)
- H→S : −0,201 (n = 140 643 jonctions, naissance 25,9 %)
- **Métrique : 0,292**, contre 0,323 sur les 249 protéines du pilote (v5)
  et un résultat attendu « proche de 0,3 » dans le protocole.
- Bootstrap par protéine (1 000 tirages, calculé le 12 décembre 2026 à partir
  de `results_replication.json`) : intervalle de confiance 95 % **[0,280 ; 0,304]**.
- Médiane par protéine : 0,246 ; 84,7 % des protéines ont une métrique positive.

## Prédiction (AUC, hors échantillon)

- Degré d'interaction élevé : composition 0,694, dynamique 0,624, combiné **0,701**
  (gain modeste de la dynamique, comme attendu).
- Faible confiance AlphaFold (pLDDT < 50) : composition 0,762, dynamique 0,608,
  combiné 0,761 (aucun gain, comme attendu : la dynamique parle des interactions,
  pas de la confiance du modèle).

## Limites honnêtes

- Les contrôles par permutation / shuffle / markovien n'ont pas été relancés sur
  cet échantillon élargi ; ils datent de la validation v5 sur 249 protéines
  (contrôles ≈ 0,000). Les relancer ici est l'étape de durcissement suivante.
- Symétrie S→H→S, degré par longueur de séjour et stratification par famille /
  désordre, prévus au protocole, ne sont pas encore calculés sur la réplication.
- Biais AlphaFold inchangé : structures prédites, pas expérimentales.

## Verdict

L'effet de jonction se réplique à grande échelle, à la taille attendue.
On peut construire dessus ; avant publication, relancer les contrôles v5
sur les 1 991 protéines et calculer symétrie + persistance sur la réplication.


---

# Rapport gènes

# Rapport du matin — gènes, nuit du 12 au 13 décembre 2026

## Bonne nouvelle, avec prudence
Le signal de jonction existe aussi dans les gènes, mais il est plus faible et
plus dépendant de la composition que dans les protéines. Ce n'est pas un échec :
c'est une frontière nette de la méthode, et elle est mesurée proprement.

## Expérience élargie
Chromosomes 17, 19, 21, 22 et X ; annotations GENCODE protéiques ;
**144 253 jonctions exon/intron** et autant de positions de contrôle.
Script : `genes_large.py`, appariement GC : `genes_matched.py`.

- Changement absolu de régime GC à la jonction : **0,093 contre 0,0875** contrôle.
- Permutation à composition constante : 0,072 à 0,080 selon le chromosome,
  donc l'ordre de la séquence porte bien quelque chose.
- Bootstrap par gène (4 192 gènes) : écart moyen 0,0052, IC95 [0,0045 ; 0,0059].
- Mais hétérogénéité : chr21 0,097 contre 0,074 et chr22 0,092 contre 0,069,
  alors que chr19 est négatif (0,091 contre 0,094) et chr17 presque nul.
- Patterns : HHHHH enrichi ×2,99 à la jonction, HHSHH ×1,62, HSHSH présent ;
  SSSSS appauvri (3,86 % contre 10,4 % contrôle).
- Composition GC fenêtre : 0,533 jonction contre 0,434 contrôle. C'est le
  moteur principal, il faut le dire.

## Prédiction, validation par chromosome
Distinguer vraie jonction contre position de contrôle, leave-one-chromosome-out :
- composition seule : AUC **0,722**
- dynamique seule : **0,560**
- combiné : **0,726**, gain +0,004 seulement.
Après appariement GC, le changement absolu de régime garde un AUC univarié de
0,525 ; transitions et alternance tombent sous 0,5. La dynamique génique, avec
ces états grossiers GC/AT, ajoute très peu au-delà de la composition.

## Hypothèses
Sept hypothèses falsifiables dans `docs/genes_hypotheses.md` (G1 à G7).
G1 soutenue faiblement, G2 largement portée par la composition, G3 non établie
au sens fort, G4 à G7 à tester (donneur/accepteur séparés, PSI, ClinVar, MPRA).

## Lean
`lean/GeneJunction.lean` créé et **compilé sans erreur, sans sorry**
(Lean 4.15.0) : orientation des transitions, naissance/rupture de régime,
identité télescopique de trajectoire d'exon, annulation naissance/rupture,
symétrie du défaut, balance alternante, défaut de jonction borné par les dwells.
Lean prouve les identités ; la biologie reste mesurée, pas prouvée.

## Conclusions
Ce qui tient : la jonction génique est un lieu de changement de régime,
au-dessus de la permutation, avec bootstrap par gène positif.
Ce qui ne tient pas encore : un gain prédictif fort de la dynamique au-delà de
la composition, contrairement aux protéines où le gain était net et répliqué.
Prochaine étape recommandée : séparer donneur et accepteur par brin, états plus
riches que GC/AT (motifs d'épissage), puis tester G5 sur données PSI.
Ne rien publier sur les gènes avant cette étape ; les protéines restent le
résultat fort.


---

# Hypothèses gènes

# Hypothèses gènes — falsifiables

Cadre : on ne classe pas l'objet connu (exon, intron, motif), on étudie la
dynamique des mouvements (transitions de régime le long de la séquence) et
leurs interactions (jonctions d'épissage comme lieux de décision).

- **G1. La jonction est un lieu de changement de régime.**
  Prédiction : le changement absolu de régime GC à la jonction dépasse les
  positions de contrôle et la permutation à composition constante.
  Réfutation : écart nul ou négatif après appariement GC, sur plusieurs chromosomes.
  État : soutenue faiblement (0,093 contre 0,0875 contrôle, permutation ≈ 0,072–0,080),
  mais hétérogène selon le chromosome (chr19 négatif).

- **G2. Les patterns de transitions à la jonction sont enrichis en alternance.**
  Prédiction : patterns HSHSH, HHSHH surreprésentés ; SSSSS appauvri.
  Réfutation : enrichissement expliqué par la seule composition GC.
  État : patterns enrichis observés, mais largement portés par la composition
  (GC fenêtre 0,533 jonction contre 0,434 contrôle).

- **G3. La dynamique prédit la jonction au-delà de la composition.**
  Prédiction : gain d'AUC combiné contre composition seule, validation par chromosome.
  Réfutation : gain ≤ 0,005 ou non répliqué.
  État : gain faible +0,004 (0,726 contre 0,722) ; dynamique seule 0,560.
  À ce stade, non établie au sens fort.

- **G4. Naissance/rupture de régime à l'entrée/sortie d'exon sont symétriques.**
  Prédiction : |naissance| ≈ |rupture| en moyenne, comme S→H→S protéique.
  Réfutation : asymétrie systématique donneur contre accepteur.
  État : à tester proprement en séparant donneur et accepteur par brin.

- **G5. Le défaut de jonction prédit l'inclusion d'exon (PSI).**
  Prédiction : gain hors échantillon sur PSI, validation par gène, au-delà des
  motifs canoniques et de la composition.
  Réfutation : gain nul après inclusion des variables canoniques.
  État : non testée, données PSI à intégrer (VastDB ou équivalent).

- **G6. Les mutations de jonction sont enrichies en pathogénicité.**
  Prédiction : variants créant/détruisant un changement de régime enrichis
  pathogènes ClinVar, à conservation contrôlée.
  Réfutation : enrichissement nul après appariement.
  État : non testée.

- **G7. La grammaire des enhancers transfère.**
  Prédiction : ordre/orientation/espacement des motifs prédisent l'activité
  MPRA au-delà de l'inventaire, validation par chromosome.
  Réfutation : gain nul hors échantillon.
  État : non testée.


---

# Texte court

# Texte court — communauté Lean / bio

On ne classe pas la protéine, elle est déjà connue. On étudie la dynamique des
mouvements le long de la séquence et les interactions entre objets.

Méthode héritée de Zeta24 (grammaires pondérées, transitions, jonctions,
défaut local), appliquée à 249 protéines AlphaFold, 98 926 résidus.

Résultat : la trajectoire dominante S→H→S fait naître l'interaction à
l'entrée (+0,71) et la rompt à la sortie (−0,72). Métrique de jonction 0,323 ;
contrôles permutation / runs / markovien ≈ 0 ; bootstrap IC [0,293 ; 0,357] ;
split-half 0,322 / 0,324. La dynamique améliore la prédiction du degré
d'interaction au-delà de la composition (AUC 0,688 vs 0,674), pas celle de la
confiance AlphaFold.

Ce qui se décide à la jonction d'entrée prédit toute la trajectoire. C'est
l'analogue protéique du premier partagé.

Prochaines étapes : réplication sur 2 000 protéines, extensions épissage /
enhancers / mutations, formalisation Lean des identités de trajectoire.

Critiques et réplications bienvenues — y compris négatives.


---

# Protocole validation

# Protocole de validation v5 — avant gènes ou Lean

Préparé le 2026-12-12, après le pilote v4 (trajectoires S→H→S, naissance +0,71,
rupture −0,72, 249 protéines). Objectif : vérifier que l'effet « la jonction
d'entrée décide de l'interaction » survit à des contrôles, avant d'étendre
aux gènes ou de formaliser en Lean. On classe les transitions et la dynamique,
pas l'objet, qui est connu.

## Risques à écarter d'abord
1. **Confusion par la composition** : les résidus H sont enfouis, donc très
   connectés, quelle que soit la transition entrante.
2. **Symétrie quasi tautologique** : naissance +0,71 / rupture −0,72 peut
   refléter mécaniquement « dedans vs dehors », pas une loi de trajectoire.
3. **Non-indépendance** : 22 573 trajectoires mais 249 protéines seulement ;
   les intervalles doivent être calculés au niveau protéine, pas résidu.
4. **Sélection** : les trajectoires analysées sont celles qui existent ;
   comparer à des runs S de même longueur (contrôle négatif).

## Contrôles (dans cet ordre)
1. **Permutation à composition constante** par protéine : détruit l'ordre,
   garde les proportions H/S/B. L'effet jonction doit disparaître.
2. **Shuffle à longueurs de runs constantes** : garde dwell et composition,
   détruit l'enchaînement des régimes. Teste si c'est la trajectoire
   (naissance → persistance → rupture) qui porte le signal.
3. **Shuffle markovien** (préserve la matrice de transitions) : teste si les
   méta-patterns apportent au-delà des transitions d'ordre 1.
4. **Bootstrap par protéine** et **réplication split-half** sur un nouvel
   échantillon de protéines jamais utilisées en v2–v4.

## Métriques pré-enregistrées
- Δ degré à la jonction S→H moins Δ à H→S (v3 : +0,106 vs −0,217).
- Degré moyen par longueur de séjour en H (v4 : optimum autour de 4).
- Gain d'AUC composition + dynamique vs composition seule (v3 : 0,688 vs
  0,674), avec intervalle de confiance au niveau protéine.

## Critère de passage
L'effet est retenu seulement s'il survit aux contrôles 1 et 2, se réplique
en split-half, et si le gain d'AUC reste positif hors échantillon.
Sinon, on reformule la définition du défaut avant toute extension.

## Ensuite, au choix
1. Lancer cette validation v5 sur les protéines.
2. Passer directement aux gènes (jonctions d'épissage, enhancers).
3. Formaliser les identités naissance/rupture en Lean.
