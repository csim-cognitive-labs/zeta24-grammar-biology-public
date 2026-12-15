# Prédicteur de paire deux entités — expérience 2 (2026-12-14)

Statut au moment de l'écriture de cette section : **protocole et
critère fixés avant calcul, aucun résultat**. Section résultats
ajoutée après exécution du script `pair_predictor.py`, sans modifier
le critère ci-dessous.

## Contexte

Pilote deux entités (`grammaire_deux_entites_resultats.md`) : 600
hétérocomplexes PDB, unité asymétrique, M1 +0,0313 (contrôles
~0,003), M2 +0,0052, M4 0,882 contre 0,844, prédicteur interface
AUC 0,643 composition / 0,647 + grammaire. Préliminaire, un seul
échantillon, rien de répliqué. La réplication sur assemblages
biologiques (protocole
`two_entities_replication_protocol_en.md`) tourne en parallèle,
résultat inconnu au moment de cette expérience : toute
interprétation ci-dessous est **conditionnelle** à cette
réplication. Si M1 ne réplique pas, un éventuel gain ici ne
sauverait pas l'hypothèse deux entités ; si M1 réplique, ce
prédicteur dit seulement si la grammaire ajoute une valeur
prédictive de paire au-delà de la composition, sur l'échantillon
pilote lui-même.

## Question

La grammaire des transitions des deux chaînes entières (profils
H/S/B, jonctions, dwell) et leur compatibilité deux entités
(corrélation / distance de profils, produits croisés) prédisent-elles
qu'une paire de protéines interagit, au-delà d'une baseline forte de
composition seule (ordre-free) des deux chaînes ?

Aucune feature d'interface : l'interface n'existe que pour les
positives, l'utiliser serait une fuite d'étiquette. Chaînes entières
uniquement, définitions de familles identiques au pilote
(H = AILMFVWY, S = STNQKRHDEC, B = GP).

## Données et paires

- Positives : paires de chaînes des 600 complexes du pilote
  (IDs dans `grammaire_deux_entites_results.json`, fichiers PDBe
  unité asymétrique re-téléchargés, même parsing que
  `ppi_two_entities.py`), séquences différentes, ≥ 30 contacts
  inter-chaînes CB/CA < 8 Å. Déduplication par paire de clusters
  de séquence (voir ci-dessous) : une positive par paire de
  clusters.
- Négatives : pour chaque positive (A, B), tirages appariés
  (A, B′) et (A′, B), B′/A′ tirés d'un autre complexe, appariés
  autant que possible à la chaîne remplacée sur longueur,
  composition en acides aminés et organisme (SOURCE du fichier
  PDB) ; exclusions : même complexe, même cluster que A ou que la
  chaîne remplacée, paire de clusters connue positive ailleurs.
  Cible 2 négatives par positive (une de chaque côté). Qualité
  d'appariement rapportée (organisme, ratio de longueur, distance
  de composition) contre tirage aléatoire non apparié.
  Limite connue : une négative peut être une interaction réelle
  non observée dans le pilote (bruit d'étiquette), et partager un
  partenaire avec la positive rend la tâche « quel partenaire pour
  A » plutôt que « paire quelconque » : c'est le choix dur et
  honnête, il bloque le raccourci de propension d'une protéine
  seule.

## Validation sans fuite

- Clusters de séquence à ~30 % d'identité : candidats par
  3-mères partagés, identité par alignement global
  (Needleman-Wunsch, code C embarqué dans le script), union-find
  à identité ≥ 30 % sur la longueur alignée, couverture ≥ 70 %
  de la plus courte. Approximation documentée, pas MMseqs2 :
  le préfiltre 3-mères peut manquer des homologues lointains,
  donc fuite résiduelle possible, plutôt conservatrice si le
  seuil fusionne largement.
- Plis par cluster : les clusters sont assignés à 5 plis
  (répété 5 fois, graines différentes). Une paire n'est en test
  d'un pli que si les clusters de ses deux chaînes sont dans ce
  pli ; l'entraînement d'un pli n'utilise que des paires dont
  aucun cluster n'est dans le pli test. Aucune protéine ni aucun
  cluster ne peut donc apparaître des deux côtés. Prix : seules
  les paires internes à un pli sont testées (~1/5 des positives
  par répétition), d'où les répétitions.
- Modèle : régression logistique L2 (numpy, comme le pilote),
  features standardisées sur l'entraînement. Baseline composition
  forte : composition AA des deux chaînes (moyenne et écart
  absolu), longueurs, charges, hydrophobicité moyenne, produits
  de compatibilité compositionnels (charge×charge, H×H, S×S,
  B×B, H×S croisé). Modèle grammaire : baseline + profils de
  transitions 9 H/S/B→H/S/B des deux chaînes (moyenne, écart,
  produits élément par élément), taux de jonction et jonction
  S↔H, statistiques de dwell (runs), corrélation et distance L1
  des profils, produits jonction×jonction.
- Métriques hors échantillon : AUC et logloss par répétition,
  gain grammaire − composition ; IC95 par bootstrap groupé
  (rééchantillonnage des clusters, paires internes aux clusters
  tirés) sur les prédictions hors échantillon poolées.

## Critère pré-écrit (avant résultats)

- **Signal prédictif** : gain d'AUC moyen ≥ +0,01 **et** IC95
  bootstrap groupé du gain excluant 0.
- Sinon : **frontière** — la grammaire deux entités, telle que
  définie, n'ajoute pas de valeur prédictive de paire démontrée
  au-delà de la composition sur cet échantillon, quel que soit le
  signe du gain ponctuel. Un gain positif sous le seuil ou avec IC
  couvrant 0 sera rapporté comme tel, pas comme un signal.
- Le logloss est rapporté en appui, il ne renverse pas le critère.
- Étiquette maximale : préliminaire (échantillon pilote, unité
  asymétrique, négatives construites). Rien n'est revendiqué
  comme répliqué ; interprétation conditionnelle à la réplication
  assemblages en cours.

## Résultats (ajoutés après exécution, critère inchangé)

Verdict : **frontière**. Gain d'AUC grammaire+compatibilité
**+0,008**, sous le seuil pré-écrit de +0,01, IC95 bootstrap
groupé **[−0,048 ; +0,068]** couvrant largement 0. Aucune valeur
prédictive de paire démontrée au-delà de la composition sur cet
échantillon, dans ce dispositif dur. Préliminaire, rien de
répliqué, interprétation conditionnelle ci-dessous.

Script `pair_predictor.py`, journal `docs/pair_predictor_run.log`,
brut `docs/pair_predictor_results.json`, cache séquences
`docs/pair_predictor_cache.json` (600/600 complexes re-téléchargés,
380 920 résidus, identique au pilote).

### Échantillon effectif

- 1 387 séquences uniques, **528 clusters** ~30 % (plus grand 92),
  **299 positives** dédupliquées par paire de clusters sur 1 165
  paires brutes : le pilote est très redondant en familles, c'est
  la limite de puissance principale. 598 négatives appariées.
- Appariement des négatives : même organisme 71 % (aléatoire
  18 %), |Δlog longueur| moyen 0,050 (aléatoire 0,700), distance
  de composition L1 0,350 (aléatoire 0,510).
- Validation : 5 répétitions × 5 plis par cluster, aucun cluster
  commun train/test (asserté dans le script) ; 155–190 paires
  testées par répétition, dont 47–70 positives.

### Chiffres (moyennes sur 5 répétitions)

- AUC composition seule : **0,505**. L'appariement longueur /
  composition / organisme et le partenaire partagé rendent la
  tâche dure : la composition ne sépare presque plus, ce qui ne
  dit rien sur son pouvoir en paires non appariées.
- AUC composition + grammaire (sans compatibilité) : 0,502,
  gain **−0,003**, IC95 [−0,057 ; +0,051].
- AUC composition + grammaire + compatibilité deux entités :
  **0,513**, gain **+0,008**, IC95 [−0,048 ; +0,068]. Le gain
  ponctuel vient des features de compatibilité (corrélations et
  produits de profils), pas des profils seuls ; gains par
  répétition +0,013 / +0,030 / −0,021 / −0,011 / +0,029,
  instables.
- Logloss : composition 0,659, modèle complet 0,667, différence
  +0,009 en défaveur de la grammaire, IC95 [−0,018 ; +0,035].
  En appui, pas de renversement du critère.

### Correction de clustering en cours de route (divulguée)

Le protocole ci-dessus prévoyait union-find. Premier run ainsi
(alignement global linéaire simple) : cluster géant de 253
séquences par chaînage single-linkage, identité d'alignement
~20 % entre paires aléatoires, 273 positives, gain **−0,012**,
IC95 [−0,067 ; +0,038]. Diagnostic fait après ce premier run :
alignement affine avec scoring par famille H/S/B (identité
aléatoire médiane ~0,15, homologues simulés à 30 % récupérés
~79 %) et clustering glouton par représentant type CD-HIT
(528 clusters, max 92, 299 positives) = run principal ci-dessus.
Le critère n'a pas bougé, les deux runs concluent frontière ;
le choix du run principal repose sur le diagnostic de clustering,
pas sur le signe du gain, mais il a été fait après avoir vu le
premier résultat, donc à lire comme sensibilité, pas comme
confirmation indépendante.

### Limites

- Puissance : ~300 paires de familles, IC de gain large de
  ±0,06 ; un vrai gain de +0,01–0,02 serait indétectable ici.
  Frontière = pas de signal démontré, pas preuve d'absence.
- Négatives construites : interactions réelles non observées
  possibles (bruit d'étiquette), partenaire partagé = tâche
  « quel partenaire », plus dure que paires quelconques.
- Clusters approchés : préfiltre 3-mères (sensibilité simulée
  ~63–90 % à exactement 30 % selon indels), alignement maison
  pas MMseqs2/BLOSUM, fuite d'homologie résiduelle possible,
  plutôt en faveur d'un gain, donc pas l'explication du négatif.
- Chaînes entières seulement (obligé, sinon fuite d'interface) :
  le signal pilote M1/M2/M4 est local à l'interface, dilué ici
  dans toute la séquence. Modèle logistique linéaire, pas de
  modèle non linéaire testé.
- Unité asymétrique, empilement cristallin possible, un seul
  échantillon, celui du pilote.

### Interprétation conditionnelle

La réplication assemblages biologiques tourne en parallèle,
résultat inconnu à l'écriture. Si M1/M2 ne répliquent pas, cette
frontière s'ajoute : pas d'enrichissement d'interface confirmé,
pas de valeur prédictive de paire. Si M1/M2 répliquent, la
conclusion tient quand même dans son périmètre : l'enrichissement
local aux interfaces ne se convertit pas, avec ces features de
chaînes entières et ~300 familles, en prédicteur de paire
au-delà de la composition appariée. La suite utile serait alors
un échantillon de familles beaucoup plus grand (assemblages
répliqués) avant de retester, pas un modèle plus compliqué sur
le même échantillon. Rien publié, rien poussé.
