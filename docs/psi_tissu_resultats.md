# PSI par tissu, genome-wide — dynamique de transition aux jonctions d'épissage

Date : 13 décembre 2026. Script : `psi_tissue.py` (local, rien poussé sur
GitHub ; données en cache dans `.psi_cache/`, ignoré par git).
Résultats machine : `docs/psi_tissu_results.json`.
Contexte : protéines, métrique de jonction répliquée 0,292 sur 1 991
protéines ; gènes, pilote préliminaire dominé par le GC (AUC combiné 0,726
contre 0,722 composition), puis pilote PSI 5 chromosomes (gain R² +0,0088
au-delà de GC + canonique, `docs/genes_psi_faisabilite.md`). Ici : PSI **par
tissu**, **genome-wide**, états plus riches, accepteur et donneur séparés.
Cadre inchangé : on classe les transitions et la dynamique des interactions,
pas l'objet déjà connu.

## Verdict d'abord

**Préliminaire renforcé pour le niveau d'inclusion global ; frontière pour
la régulation tissu-spécifique. Pas une extension validée au sens « par
tissu », et pas de formalisation Lean justifiée à ce stade.**

- Sur 130 836 exons cassette (chr1-22+X, 11 939 gènes), la dynamique de
  transition ajoute un gain **réel, contrôlé et répliqué par chromosome**
  au-delà de GC + canonique pour prédire le PSI : R² hors échantillon
  0,1878 → **0,2114** (gain **+0,0236**, IC95 bootstrap par gène
  [+0,0221 ; +0,0251] ; transitions pures seules +0,0165
  [+0,0152 ; +0,0178] ; permutation du bloc dynamique : gain moyen
  −0,0003 sur 20 permutations). Positif dans les 5 folds à chromosomes
  disjoints (+0,019 à +0,029) et dans les 23 tissus (gain médian +0,0248,
  min +0,0242, max +0,0269). L'accepteur porte plus que le donneur
  (+0,0140 contre +0,0116 en gain séparé).
- **Mais** ce gain porte presque entièrement sur la distinction
  constitutif / rarement inclus, pas sur la régulation entre tissus : la
  population retenue est très bimodale (72,6 % d'exons à PSI moyen ≥ 0,95,
  18,3 % à ≤ 0,05, seulement 4,8 % entre 0,1 et 0,9 ; corrélation du PSI
  cerveau–foie 0,987). Sur les exons intermédiaires (0,1–0,9, n = 6 277,
  réentraînés), le gain tombe à **+0,0044** (0,0450 → 0,0495).
- La variabilité inter-tissus elle-même est à peine prédite : R² de
  l'écart-type inter-tissus 0,0146 → 0,0179 (gain +0,0032
  [+0,0025 ; +0,0040]). Les contrastes directs entre tissus (ΔPSI
  cerveau−sang, muscle−foie, etc.) ont des R² de 0,002 à 0,006 et des
  gains dynamique de −0,0001 à +0,0011 : **la séquence locale, dans cette
  grammaire, ne prédit pratiquement pas quel tissu inclura plus l'exon.**
  Ce qui aide un peu la variabilité, ce sont les motifs RBP positionnels
  (gain total +0,0074 sur l'écart-type), c'est-à-dire de la biologie
  d'épissage connue, pas encore un apport propre de la grammaire.

En une phrase : la dynamique de jonction dit quelque chose de robuste sur
**si** un exon est inclus en général, au-delà du GC et des sites canoniques ;
elle ne dit presque rien sur **où** (dans quel tissu) il l'est davantage.

## Hypothèse falsifiable

La dynamique de transition côté accepteur (intron amont → exon) et côté
donneur (exon → intron aval), orientée dans le sens de transcription,
prédit (a) le PSI par tissu et (b) sa variabilité inter-tissus, au-delà de
la composition GC et des variables canoniques (scores de sites VastDB,
GT/AG, longueur, tractus polypyrimidinique, branch-point, ESE/ESS
grossiers). Falsification : gain R² hors échantillon ≈ 0 ou non répliqué
par chromosome, ou gain absorbé par la permutation / par les seuls motifs
RBP connus. Résultat : (a) soutenue pour le niveau global, (b) pratiquement
réfutée à cette échelle de variables.

## Données exactes (accès réel vérifié le 2026-12-13, sans compte)

| Source | URL | Accès vérifié | Usage ici |
|---|---|---|---|
| VastDB hg38 PSI_TABLE (746 Mo) | https://vastdb.crg.eu/downloads/hg38/PSI_TABLE-hg38.tab.gz | HTTP 200, téléchargé | PSI par groupe d'échantillons + qualité vast-tools |
| VastDB hg38 EVENT_INFO (459 Mo) | https://vastdb.crg.eu/downloads/hg38/EVENT_INFO-hg38.tab.gz | HTTP 200, téléchargé | coordonnées, brin, complexité des événements |
| VastDB hg38 SPLICE_SITE_SCORES | https://vastdb.crg.eu/downloads/hg38/SPLICE_SITE_SCORES-hg38.tab.gz | HTTP 200 (cache du pilote précédent) | scores accepteur 23-mer / donneur 9-mer |
| VastDB hg38 SAMPLE_INFO, EVENT_METRICS | https://vastdb.crg.eu/downloads/hg38/SAMPLE_INFO-hg38.tab.gz , …/EVENT_METRICS-hg38.tab.gz | HTTP 200 (cache) | composition des groupes ; audit croisé du PSI moyen |
| Ensembl GRCh38 release-112 | https://ftp.ensembl.org/pub/release-112/fasta/homo_sapiens/dna/Homo_sapiens.GRCh38.dna.chromosome.{chr}.fa.gz | téléchargé chr1-22+X | flancs introniques ±50 nt |
| MAJIQlopedia (normal) | https://majiq.biociphers.org/majiqlopedia/download_count.php?file=encyclopedia_normal_psi.tsv | HTTP 200 en HEAD, sans compte, **non utilisé** | réplication indépendante future : PSI médian par jonction LSV (86 tissus), pas par exon cassette — reconstruction nécessaire |

Qualité PSI : on ne garde que les sous-groupes dont le score 1 vast-tools
est OK ou SOK (couverture ≥ 20 reads, SOK ≥ 100 ; définition :
https://vastdb.crg.eu/wiki/FAQ). Agrégation en **23 tissus adultes**
(médiane des sous-groupes quantifiés ; lignées cellulaires, embryon,
ESC/iPS et types cellulaires isolés exclus) : cerveau (Cortex, Cerebellum,
Frontal_Gyrus, Sup_Temporal_Gyrus, Whole_Brain), muscle squelettique,
cœur, foie, poumon, rein, peau, tissu adipeux, sang WBC, lymphoïde
(rate, ganglions, thymus), moelle osseuse, côlon, intestin grêle, estomac,
pancréas (8 sous-groupes de types cellulaires — limite, voir ci-dessous),
prostate, ovaire, testis, thyroïde, surrénale, vessie, sein, placenta.
Mapping exact dans `psi_tissue.py` (`TISSUES`) et le JSON.

Audit : le PSI moyen sur les 23 tissus coïncide avec l'Average
d'EVENT_METRICS (écart absolu médian 0,001 sur les exons retenus) ; sites
canoniques retrouvés (AG accepteur 99,8 %, GT donneur 98,3 %) ; aucun
événement en double.

## Méthode

- **Événements** : cassette HsaEX, chr1-22+X, longueur 30–500 nt.
  EVENT_INFO : 720 625 lignes → 214 211 EX retenus → **130 836** quantifiés
  (qualité OK/SOK) dans ≥ 12 des 23 tissus (rejets : 83 208 < 12 tissus,
  167 sans ligne PSI_TABLE), 11 939 gènes, 66 751 complets sur les
  23 tissus, 63 584 de complexité S pure.
- **Jonctions séparées, orientées transcription** (reverse-complement sur
  brin −) : accepteur = 50 nt d'intron amont → début d'exon ; donneur =
  fin d'exon → 50 nt d'intron aval.
- **Blocs de variables** (78 au total) :
  - *Base GC + canonique* (13) : GC exon / intron amont / intron aval,
    scores de sites, log longueur, PPT, plus long run pyrimidinique,
    branch-point, ESE, ESS, indicateurs AG/GT.
  - *Dynamique pure* (12 par jonction, fenêtre ±25) : taux de transition,
    alternance et dwell pour trois encodages d'états — fort/faible
    (GC/AT), purine/pyrimidine (AG/CT), céto/amino (GT/AC) — plus
    entropie dinucléotidique, taux CpG et TpA.
  - *Régime* (10 par jonction) : changement signé et absolu de GC aux
    échelles 10/25/50 nt, changement de purines, gradient GC à travers la
    jonction, saut GC ±25.
  - *Motifs RBP positionnels* (21) : densités amont/exon/aval de RBFOX,
    MBNL (YGCY), PTBP, QKI, CELF, NOVA (YCAY), hnRNP G-rich.
- **Cibles** : PSI moyen sur les tissus, écart-type / IQR / range
  inter-tissus, PSI de chaque tissu (cas complets), ΔPSI entre paires de
  tissus, AUC inclusion haute (> 0,8) contre basse (< 0,2).
- **Validation** : ridge (λ = 10), **5 folds à chromosomes disjoints**
  ({1,6,11,16,21}, {2,7,12,17,22}, {3,8,13,18,X}, {4,9,14,19},
  {5,10,15,20}), standardisation et imputation médiane apprises sur le
  train. Contrôles : ablation par bloc, accepteur/donneur séparés,
  **permutation du bloc dynamique entre événements du même chromosome**
  (20 répétitions, réentraînement complet), **bootstrap par gène**
  (500 répétitions) du gain, sensibilités S pur / cas complets /
  sous-ensembles réentraînés.

## Chiffres

### Niveau d'inclusion (PSI moyen, n = 130 836)

| Modèle | R² | Spearman | Gain vs base |
|---|---|---|---|
| Dynamique pure seule | 0,0327 | 0,173 | — |
| Base GC + canonique | 0,1878 | 0,375 | — |
| Base + dynamique pure | 0,2043 | 0,395 | **+0,0165** [+0,0152 ; +0,0178] |
| Base + dynamique pure + régime | 0,2114 | 0,404 | **+0,0236** [+0,0221 ; +0,0251] |
| Base + dynamique + motifs RBP | 0,2197 | 0,414 | +0,0319 [+0,0299 ; +0,0336] |
| Base + motifs RBP seuls | 0,1978 | — | +0,0100 |
| Base + accepteur seul (pure+régime) | 0,2018 | — | +0,0140 |
| Base + donneur seul (pure+régime) | 0,1994 | — | +0,0116 |

- Gains par fold (dynamique complète) : +0,0189 / +0,0234 / +0,0288 /
  +0,0244 / +0,0248. Permutation : gain moyen −0,0003, max −0,0002
  (observé +0,0236). Le gain n'est ni un artefact de fold, ni de
  marginales, ni de chromosome.
- AUC haut (> 0,8, n = 99 969) contre bas (< 0,2) : 0,7896 → **0,8085**
  (+ dynamique) → 0,8136 (+ motifs). Par tissu : cerveau 0,7897 → 0,8087,
  muscle 0,7957 → 0,8137, foie 0,7920 → 0,8108, sang 0,7926 → 0,8114.
- Par tissu (cas complets, n = 66 751) : R² base ≈ 0,189–0,196 selon le
  tissu, gain dynamique +0,0242 à +0,0269 dans **les 23 tissus**, gain
  accepteur ≈ +0,015, donneur ≈ +0,011 partout. Cette uniformité même est
  le signe que le signal est global, pas tissu-spécifique.
- Sensibilités : S pur (n = 63 584) 0,2038 → 0,2272 (+0,0234) ; cas
  complets 0,1925 → 0,2177 (+0,0252). Cohérent avec le pilote
  5 chromosomes (+0,0088) mais plus grand — population plus bimodale
  (filtre qualité + ≥ 12 tissus), états plus riches, genome-wide :
  les deux chiffres ne sont pas directement comparables.
- Corrélations simples avec le PSI moyen : scores de sites ρ ≈ +0,22
  chacun, GC ρ ≈ +0,09 à +0,11 ; côté dynamique, aucun effet univarié
  fort (transitions HS accepteur +0,038, donneur +0,003 ; signés GC25
  −0,047 / +0,041) : le gain est multivarié et diffus, comme avant.

### Variabilité inter-tissus : la frontière

| Cible | Base | + dynamique pure | + dynamique complète | + motifs RBP |
|---|---|---|---|---|
| Écart-type inter-tissus | 0,0146 | 0,0160 (+0,0014) | 0,0179 (**+0,0032** [+0,0025 ; +0,0040]) | 0,0221 (+0,0074) |
| IQR inter-tissus | 0,0099 | 0,0110 | 0,0116 | 0,0137 |
| Range inter-tissus | 0,0148 | 0,0162 | 0,0182 | 0,0222 |

- Distribution : écart-type inter-tissus médian 0,004, 90e percentile
  0,044, 99e 0,168. La plupart des exons retenus ne varient presque pas
  entre tissus — c'est la population, pas seulement le modèle.
- Contrastes directs (cas complets) : ΔPSI cerveau−sang (sd 0,058)
  R² 0,0032 → 0,0040 ; cerveau−foie 0,0040 → 0,0044 ; muscle−foie
  0,0048 → 0,0055 ; muscle−cerveau 0,0023 → 0,0021 (gain −0,0001) ;
  testis−sang 0,0018 → 0,0022 ; foie−sang 0,0027 → 0,0038. Les motifs
  RBP montent ces R² à 0,003–0,011 : même la biologie connue prédit mal
  le contraste avec des densités grossières, mais elle fait mieux que la
  grammaire générique.
- Sous-ensembles réentraînés (sélection sur la cible, à lire comme
  sensibilité) : intermédiaires 0,1–0,9 (n = 6 277) PSI moyen
  0,0450 → 0,0495 (+0,0044 ; dynamique pure seule 0,0510), écart-type
  0,0188 → 0,0253 (+ motifs 0,0429) ; variables sd ≥ 0,05 (n = 11 273)
  PSI 0,1049 → 0,1140, écart-type 0,0195 → 0,0226 (+ motifs 0,0369) ;
  sd ≥ 0,10 (n = 4 221) PSI 0,0933 → 0,1008, écart-type 0,0236 → 0,0182
  (la dynamique complète y dégrade, la pure aussi : 0,0214). Sur les
  exons vraiment régulés, le signal dynamique s'amenuise ou disparaît ;
  les motifs RBP, eux, gardent un gain.

## Limites honnêtes

1. **Population bimodale** : le filtre qualité OK/SOK + ≥ 12 tissus
   sélectionne des exons bien quantifiés, massivement constitutifs ou
   rarement inclus. Le R² global mesure surtout cette distinction. Les
   exons intermédiaires, les plus intéressants biologiquement, ne sont
   que 6 277 et le gain y est cinq fois plus petit.
2. **Agrégation par tissu grossière** : médiane de sous-groupes issus
   d'études hétérogènes (profondeurs, protocoles, donneurs différents) ;
   le pancréas mélange des types cellulaires ; aucun contrôle
   d'expression du gène, alors que la quantification du PSI en dépend.
3. **Modèle linéaire, motifs grossiers** : densités de motifs sans
   position fine ni affinité, pas de conservation, pas de structure
   secondaire, pas d'interactions motif × tissu (les facteurs trans
   diffèrent par tissu, c'est précisément ce qu'un modèle de séquence
   seule ne peut pas capter sans les exprimer).
4. Événements multiples par gène (130 836 exons, 11 939 gènes) :
   validation par chromosome et bootstrap par gène atténuent, sans
   éliminer, la dépendance. Complexes d'événements mixtes inclus
   (S pur : 49 %) ; la sensibilité S pur donne le même gain.
5. **Une seule source** (VastDB / vast-tools). Pas encore de réplication
   MAJIQlopedia ou GTEx : le gain global est répliqué par chromosome et
   par tissu à l'intérieur de VastDB, ce qui n'est pas une réplication
   indépendante au sens des protéines (1 991 protéines disjointes).
6. Les sous-ensembles « intermédiaires / variables » sont sélectionnés
   sur la cible : leurs R² décrivent une autre population, pas une
   estimation du même effet.

## Suite, par ordre de valeur

1. **Réplication MAJIQlopedia** (accessible, vérifié) : reconstruire des
   exons cassette depuis les jonctions LSV ou prédire le PSI de jonction
   directement ; même protocole, source et quantification indépendantes
   (GTEx/BLUEPRINT). C'est le test qui ferait passer le gain global de
   « préliminaire renforcé » à « répliqué ».
2. **Population alternative propre** : restreindre aux événements
   ALTERNATIVE d'EVENT_METRICS et/ou PSI moyen 0,1–0,9 dès la conception,
   avec expression du gène en covariable ; accepter un n plus petit pour
   une question plus nette.
3. **Interactions motif × tissu** : exprimer les facteurs trans (RBFOX,
   MBNL, PTBP, QKI…) par tissu et tester motif × expression — c'est là
   que la variabilité tissu-spécifique a une chance d'apparaître, et là
   qu'une grammaire de transitions entre états-motifs deviendrait
   testable au sens fort.
4. Modèle non linéaire (GBM) en contrôle du ridge ; conservation
   phylogénétique en covariable pour vérifier que le gain dynamique n'est
   pas un proxy de contrainte sélective.
5. Ne pas publier l'axe gènes/PSI seul en l'état ; le présenter, si
   besoin, comme extension préliminaire du résultat protéines, avec la
   frontière tissu-spécifique dite explicitement. Pas de Lean tant que le
   signal tissu n'existe pas.

## Reproductibilité

`python3 psi_tissue.py` : télécharge les sources dans `.psi_cache/`
(~1,9 Go avec le génome), agrège le PSI par tissu, extrait les variables,
entraîne les modèles et écrit `docs/psi_tissu_results.json`. Avec le cache
présent, la partie analyse prend ~3 minutes. Aucun push GitHub.
