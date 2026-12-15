# Gènes — trois bilans séparés et suites testées

Date : 15 décembre 2026. Script nouveau : `genes_trois_bilans.py` ;
résultats machine : `docs/genes_trois_bilans_results.json`.
Sources relues : `docs/genes_rapport_matin.md`, `docs/genes_psi_faisabilite.md`,
`docs/psi_tissu_resultats.md`, `docs/evidence_registry_en.md`.
Rien publié, posté ni poussé. Cadre inchangé : dynamique des transitions et
interactions, pas classification de l'objet déjà connu.

## Verdicts, séparés

| Bilan | Question | Verdict |
|---|---|---|
| 1. Reconnaissance des jonctions | La dynamique distingue-t-elle une vraie jonction exon/intron d'un contrôle, au-delà de la composition ? | **Faible, dominé par le GC.** AUC composition 0,722, dynamique seule 0,560, combiné 0,726 (gain +0,004) sur 144 253 jonctions. Non établi au sens fort. |
| 2. Inclusion globale | La dynamique prédit-elle le niveau moyen d'inclusion (PSI) au-delà de GC + canonique ? | **Oui, petit et maintenant répliqué en quantification indépendante.** VastDB genome-wide +0,0236 ; population ALTERNATIVE propre +0,0189 ; MAJIQlopedia reconstruit +0,0187. Mécanisme diffus, pas causal. |
| 3. Spécificité tissulaire | La dynamique prédit-elle *où* l'exon est davantage inclus ? | **Frontière maintenue pour la grammaire générique** (gains ≈ 0, IC incluant 0). En revanche motif RBP × expression du facteur par tissu donne un gain petit mais réel : +0,0059 de R² intra-exon sur ALTERNATIVE, porté par PTBP et RBFOX — biologie d'épissage connue, pas encore un apport propre de la grammaire. |

Le registre des preuves (« weakly improved, no tissue specificity ») est donc
à mettre à jour sur le bilan 2, pas sur le bilan 3. Formulation proposée en
fin de document.

## Bilan 1 — reconnaissance des jonctions (rappel, aucun nouveau calcul)

144 253 jonctions exon/intron (chr17/19/21/22/X, GENCODE protéique), autant
de contrôles, validation leave-one-chromosome-out :

- composition GC seule : AUC **0,722** ; dynamique seule : **0,560** ;
  combiné : **0,726**, gain +0,004 seulement.
- Changement absolu de régime GC 0,093 contre 0,0875 contrôle ; permutation
  à composition constante 0,072–0,080 ; bootstrap par gène de l'écart
  [0,0045 ; 0,0059]. Mais hétérogène : chr19 négatif, chr17 presque nul,
  chr21/22 positifs. GC de fenêtre 0,533 jonction contre 0,434 contrôle :
  le moteur principal est la composition.
- Après appariement GC, |changement de régime| garde un AUC univarié de
  0,525 ; transitions et alternance tombent sous 0,5.
- Asymétrie entrée/sortie (G4 symétrique réfutée) : accepteur +0,040 en GC
  (intron amont → exon), donneur −0,003 (exon → intron aval), cohérent sur
  les deux brins. Naissance et rupture géniques ne sont pas le miroir
  S→H→S protéique.
- Frontière voisine à ne pas confondre : ClinVar négatif concerne la
  jonction *protéique* H/S (AUC |ΔT| 0,491 parmi les changements d'état,
  195 905 variants), pas l'épissage génique.

Conclusion bilan 1 : la jonction génique est un lieu de changement de régime
au-dessus de la permutation, mais reconnaître une jonction est presque
entièrement affaire de composition et de sites canoniques. Ce bilan ne doit
pas être fusionné avec le bilan 2 : prédire *où sont* les jonctions et
prédire *combien* un exon connu est inclus sont deux questions différentes,
et la seconde répond mieux que la première.

## Bilan 2 — inclusion globale : ALTERNATIVE propre et réplication MAJIQ

### Ce qui était acquis (VastDB)

130 836 exons cassette, 23 tissus, 5 folds à chromosomes disjoints :
R² PSI moyen 0,1878 (GC + canonique) → 0,2114 (+ dynamique complète),
gain **+0,0236** IC95 bootstrap par gène [+0,0221 ; +0,0251], permutation
du bloc dynamique −0,0003 en moyenne, positif dans les 5 folds et les
23 tissus. Limite principale : population bimodale (72,6 % PSI ≥ 0,95),
une seule source de quantification.

### Nouveau 1 : population ALTERNATIVE propre

TYPE d'EVENT_METRICS VastDB (étiquette pré-définie par VastDB, pas un seuil
choisi par nous ; elle dérive néanmoins de la distribution du PSI, donc les
R² intra-type ne sont pas comparables au R² global) :

| Population | n | PSI médian | sd inter-tissus médian | R² base | + dynamique | gain dyn [IC95] | + motifs |
|---|---|---|---|---|---|---|---|
| HIGH_PSI | 83 731 | 0,999 | 0,002 | 0,0053 | 0,0072 | +0,0019 [+0,0011 ; +0,0027] | 0,0074 |
| LOW_PSI | 18 860 | 0,004 | 0,006 | 0,0192 | 0,0194 | +0,0002 [−0,0016 ; +0,0021] | 0,0185 |
| **ALTERNATIVE** | **28 245** | 0,909 | 0,040 | **0,1165** | **0,1354** | **+0,0189 [+0,0158 ; +0,0222]** | 0,1420 |

- Dans ALTERNATIVE (8 660 gènes, 22,2 % d'exons intermédiaires 0,1–0,9),
  le gain dynamique persiste presque à la taille du gain global :
  +0,0189, dont transitions pures +0,0158 ; permutation du bloc dynamique
  à chromosome constant : gain moyen −0,0016 (10 permutations).
  Le gain global n'est donc pas seulement la distinction
  constitutif/rarement inclus.
- Dans HIGH_PSI et LOW_PSI pris séparément, il ne reste presque rien à
  prédire (variance écrasée par la sélection) : gains +0,0019 et +0,0002.
  Une partie du +0,0236 global est bien de la séparation entre types ;
  la part intra-ALTERNATIVE est du même ordre, ce qui est le résultat net.
- Motifs RBP par-dessus la dynamique dans ALTERNATIVE : +0,0065
  [+0,0047 ; +0,0086] sur le PSI moyen.

### Nouveau 2 : réplication MAJIQlopedia (faisable, faite)

Fichier normal téléchargé sans compte le 2026-12-15
(`encyclopedia_normal_psi.tsv`, 249 877 505 octets annoncés, 606 468 lignes
de jonctions LSV, 86 tissus/types cellulaires, PSI médian par jonction ;
1 176 lignes à coordonnées `na` écartées). Reconstruction de l'inclusion
cassette : LSV *source* de l'exon constitutif amont C1, jonction C1→A =
inclusion, C1→C2 = saut, appariement exact par intervalles génomiques
(C1, jonction) aux événements VastDB déjà featurisés. Variables X inchangées,
cible = PSI moyen MAJIQ de la jonction d'inclusion (≥ 20 tissus quantifiés).

Audit d'appariement : 58 836 événements avec au moins une jonction retrouvée,
19 128 avec les deux (inclusion + saut), 32 910 avec inclusion seule.

| Population MAJIQ | n | Accord PSI moyen vs VastDB | R² base | + dynamique | gain dyn [IC95] |
|---|---|---|---|---|---|
| **Inclusion + saut** | **16 710** | corr 0,941, Spearman 0,871, MAE 0,069 | 0,1591 | 0,1778 | **+0,0187 [+0,0145 ; +0,0232]** |
| dont LSV strict à 2 jonctions | 2 966 | corr 0,993, MAE 0,021 | 0,1523 | 0,1738 | +0,0215 [+0,0084 ; +0,0340] |
| Inclusion seule (contrôle négatif) | 29 799 | corr 0,464, Spearman 0,145 | 0,0161 | 0,0169 | +0,0008 [−0,0005 ; +0,0025] |

- Le gain dynamique se réplique : +0,0187 (transitions pures +0,0141,
  permutation −0,0026 en moyenne), et +0,0215 dans le sous-ensemble le
  plus propre (LSV à exactement 2 jonctions, accord VastDB 0,993).
  Motifs par-dessus : +0,0084.
- Le contrôle négatif est instructif : sans jonction de saut appariée, le
  PSI de jonction n'est pas un PSI d'inclusion (corr 0,464) et le gain
  s'effondre (+0,0008, IC incluant 0). La reconstruction exige les deux
  jonctions ; toute réplication future doit garder ce filtre.
- Limites : exiger les deux jonctions sélectionne des exons exprimés et
  alternatifs (50,7 % ALTERNATIVE contre 21,6 % dans la population VastDB
  complète) ; les 86 « tissus » MAJIQ mélangent tissus et types cellulaires
  (médiane 67 quantifiés par exon) ; quantification et pipeline différents
  de vast-tools, mais un recouvrement d'échantillons sources (GTEx) avec
  VastDB n'est pas exclu. C'est une réplication de quantification et de
  source, pas une garantie d'échantillons disjoints au sens des protéines.

Conclusion bilan 2 : le niveau d'inclusion global est le bilan génique
solide — petit (+0,019 à +0,024 de R² selon population/source), diffus,
multivarié, sans effet univarié fort, et toujours pas causal. Il peut être
présenté comme répliqué (VastDB + MAJIQlopedia, ALTERNATIVE propre), en
gardant les limites de sélection ci-dessus.

## Bilan 3 — spécificité tissulaire : frontière, puis motif × expression

### La grammaire générique ne prédit pas où (confirmé sur ALTERNATIVE)

- Écart-type inter-tissus, ALTERNATIVE (n = 28 245) : R² 0,0146 → 0,0162,
  gain dynamique **+0,0016, IC95 [−0,0004 ; +0,0035]** (inclut 0) ;
  permutation −0,0019. Motifs RBP : +0,0092 par-dessus la dynamique.
- Contrastes directs, ALTERNATIVE complets 23 tissus (n = 12 897) :
  gains dynamique +0,0025 (cerveau−sang), +0,0016 (cerveau−foie),
  +0,0028 (muscle−foie), −0,0016 (muscle−cerveau), tous IC incluant 0 ;
  R² totaux avec motifs 0,020–0,041, gains motifs +0,015 à +0,025.
  Sur population propre, les motifs font donc nettement mieux que sur la
  population bimodale (R² contrastes 0,003–0,011), la dynamique non.
- MAJIQ, sd entre 86 tissus/cellules (n = 16 710) : gain dynamique
  +0,0023 [−0,0005 ; +0,0047] ; LSV strict : −0,0157 (n = 2 966, cible sd
  bruitée). Même frontière, autre quantification.

### Nouveau : motif × expression du facteur (faisable, fait)

Expression RBP par tissu : GTEx v8, TPM médian par gène
(`GTEx_Analysis_2017-06-05_v8_RNASeQCv1.1.9_gene_median_tpm.gct.gz`,
6 952 331 octets, sans compte). 21 tissus VastDB mappables sur GTEx
(moelle osseuse et placenta exclus, absents de GTEx ; lymphoïde approché
par rate). Familles : RBFOX1/2/3, MBNL1/2, PTBP1/2, QKI, CELF1/2, NOVA1/2,
HNRNPA1/F/H1/H2 (somme TPM des paralogues, log1p). Cible stricte :
PSI **décentré par exon** (PSI tissu − PSI moyen de l'exon), donc uniquement
la variation intra-exon entre tissus ; prédicteurs : effets fixes tissu,
puis 21 interactions densité de motif (amont/exon/aval) × expression
centrée. Folds à chromosomes disjoints, exons complets sur 21 tissus.

| Population | n exons | Var. intra-exon | R² effets tissu | + motif×expr | gain [IC95 gène] |
|---|---|---|---|---|---|
| **ALTERNATIVE** | **13 141** | 0,0034 | 0,0069 | **0,0128** | **+0,0059 [+0,0042 ; +0,0077]** |
| Tous exons | 67 800 | 0,0007 | 0,0024 | 0,0039 | +0,0016 [+0,0012 ; +0,0019] |

- Permutation des motifs entre exons du même chromosome : gain moyen
  −0,0002 (ALTERNATIVE), ≈ 0 (tous). Le gain est réel mais petit en absolu :
  1,28 % de la variance intra-exon expliquée sur ALTERNATIVE.
- Par famille (gain en ajoutant la seule famille) : **PTBP +0,0043**,
  RBFOX +0,0011, NOVA +0,0003, QKI +0,0001, MBNL/CELF/hnRNP ≈ 0,0000.
  L'essentiel est PTBP, puis RBFOX : exactement les facteurs trans connus
  à expression tissu-spécifique. Somme des paralogues PTBP1 (ubiquitaire)
  + PTBP2 (neuronal) et RBFOX1/2/3 : les séparer est le raffinement évident.
- Lecture honnête : ce qui prédit un peu le « où », c'est l'interaction
  motif connu × expression connue. Cela valide le cadre d'interaction
  (cis × trans) et donne une base de comparaison chiffrée, mais n'apporte
  pas encore de signal propre à la grammaire de transitions : aucun terme
  dynamique × tissu n'a été testé ici, et les densités de motifs restent
  grossières (pas de position fine, pas d'affinité, expression GTEx médiane
  d'autres échantillons que les PSI VastDB).

Conclusion bilan 3 : frontière maintenue pour la dynamique générique ;
première prise positive, petite et biologiquement attendue, pour
motif × expression. La question ouverte devient précise : un terme
transitionnel (états-motifs, ordre/espacement des motifs) × expression
bat-il le motif × expression simple ci-dessus (+0,0059) ?

## Suite proposée, par ordre de valeur

1. **Paralogues séparés + motifs positionnels fins** dans motif × expression
   (PTBP1 contre PTBP2, RBFOX1/2/3, MBNL1/2 ; position relative à l'exon en
   bins plutôt que 3 zones) : coût faible, données déjà en cache, gain
   attendu sur le bilan 3.
2. **Transition × expression** : états = présence de motifs RBP le long du
   flanc, dynamique de transition entre états-motifs, interaction avec
   l'expression — le test au sens fort de la grammaire sur le bilan 3,
   critère pré-enregistré : battre +0,0059 (ALTERNATIVE, même protocole).
3. **Expression du gène hôte en covariable** (GTEx, même fichier) pour les
   bilans 2 et 3 : la quantification du PSI en dépend, jamais contrôlée.
4. Conservation phylogénétique en covariable du bilan 2 (le gain dynamique
   est-il un proxy de contrainte sélective ?) ; modèle non linéaire GBM en
   contrôle du ridge.
5. Ne pas publier l'axe gènes seul ; le présenter comme extension des
   protéines avec les trois bilans séparés tels quels. Pas de Lean génique
   nouveau tant que le bilan 3 transitionnel n'existe pas.

## Mise à jour proposée du registre des preuves (à valider, non appliquée)

> Genes — global inclusion replicated, tissue specificity boundary:
> junction recognition GC-dominated (AUC 0.726 vs 0.722 composition,
> 144,253 junctions). Mean exon inclusion PSI: dynamics gain R² +0.0236
> VastDB genome-wide, +0.0189 in the ALTERNATIVE population (28,245 exons),
> +0.0187 replicated on MAJIQlopedia reconstructed inclusion
> (16,710 exons, both junctions required). Tissue specificity: generic
> dynamics ≈ 0 (contrasts and inter-tissue sd, CIs include 0, both
> sources); motif × RBP expression (GTEx) +0.0059 within-exon R² on
> ALTERNATIVE, PTBP/RBFOX-driven — known splicing biology.
> Report: `genes_trois_bilans_suite.md`.

## Reproductibilité

`python3 genes_trois_bilans.py` (~11 min mesurées) : réutilise le cache
`.psi_cache/` de `psi_tissue.py` (dataset 130 836 × 76 variables, PSI
23 tissus, EVENT_METRICS/EVENT_INFO), télécharge MAJIQlopedia (250 Mo) et
GTEx median TPM (7 Mo) dans le même cache s'ils sont absents, écrit
`docs/genes_trois_bilans_results.json`. Mêmes folds chromosomes et ridge
λ = 10 que `psi_tissue.py` ; bootstrap par gène 500 tirages ; permutations
10 répétitions à chromosome constant. Aucun push.
