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
