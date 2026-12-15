# Prédicteur de paire, cadre plafonné — plan 2/8 (2026-12-15)

Statut au moment de l'écriture de cette section : **protocole et
critère fixés avant tout calcul de ce prédicteur, aucun résultat**.
La section résultats sera ajoutée après exécution du script
`pair_predictor_capped.py`, sans modifier le critère ci-dessous.
Rien publié, posté ou poussé.

## Contexte

Deux entités, réplication v2 pré-enregistrée
(`two_entities_replication_v2_resultats.md`) : 627 assemblages
biologiques préférés frais, disjoints par id et par cluster 30 % du
pilote 600 et de la v1 822, plafond fixé d'avance ≤8 chaînes ≥40 aa
et masse estimée ≤400 kDa ; M1 +0,0277 [0,0215 ; 0,0342], 5,5 à 9,4×
les contrôles ; M2 porte face à porte +0,0041 [0,0026 ; 0,0057] ;
M4 profils partenaires +0,0650. Portée : enrichissement en jonctions
aux interfaces et alignement porte-à-porte faible dans les
hétérocomplexes de taille ordinaire ; ni prédicteur de paire, ni
causal, ni virus-hôte établis par la v2.

Prédicteur de paire précédent (`pair_predictor_resultats.md`, sur le
pilote 600, unité asymétrique, sans plafond) : verdict **frontière**,
gain d'AUC grammaire+compatibilité +0,008, sous le seuil pré-écrit
+0,01, IC95 bootstrap groupé [−0,048 ; +0,068] ; 299 positives
dédupliquées par paire de clusters, limite de puissance principale.
La suite annoncée alors et dans le rapport v2 : reconstruire le
prédicteur uniquement sur le cadre plafonné répliqué, avec validation
groupée par cluster. C'est cette expérience, rien d'autre : mêmes
définitions de features et même critère que l'expérience frontière,
pour que le verdict soit comparable ; seuls l'échantillon (cadre
plafonné v2), le clustering (MMseqs2, comme la v2, au lieu de
l'alignement maison du pilote) et le nombre de répétitions de
validation (10 au lieu de 5, fixé ici avant calcul, pour réduire le
bruit de découpage) changent.

## Question

La grammaire des transitions des deux chaînes entières (profils
H/S/B, jonctions, dwell) et leur compatibilité deux entités
(corrélation / distance de profils, produits croisés) prédisent-elles
qu'une paire de protéines interagit, au-delà d'une baseline forte de
composition seule (ordre-free) des deux chaînes, dans le cadre
plafonné où M1/M2/M4 ont répliqué ?

Aucune feature d'interface : l'interface n'existe que pour les
positives, l'utiliser serait une fuite d'étiquette. Chaînes entières
observées uniquement, familles identiques au pilote et à la v2
(H = AILMFVWY, S = STNQKRHDEC, B = GP).

## Données et paires (cadre plafonné, aucun nouvel échantillon)

- Source locale uniquement, aucun téléchargement : les 627 ids finaux
  de `docs/two_entities_replication_v2_results.json`, enregistrements
  correspondants de `cache_two_entities_replication_v2/records_v2.pkl`
  (assemblages biologiques préférés, chaînes ≥40 aa observées).
  Le script asserté : 627 enregistrements, chacun ≤8 chaînes et masse
  estimée ≤400 kDa, comme la v2.
- Chaînes retenues : même règle que la v2, chaînes participant à une
  interface hétéro ≥30 contacts inter-chaînes CB/CA <8 Å avec ≥12
  résidus d'interface par chaîne (`kept_chains`, seuil 30).
- Positives : paires de chaînes retenues, séquences observées
  différentes, ≥30 contacts ; déduplication par paire de clusters de
  séquence (une positive par paire de clusters, celle au plus grand
  nombre de contacts).
- Clusters : MMseqs2 `easy-cluster`, identité ≥30 %, couverture 80 %
  bidirectionnelle (`-c 0.8 --cov-mode 0 --cluster-mode 0`), exactement
  les paramètres de la v2, sur les séquences observées uniques des
  chaînes retenues. C'est plus propre que l'alignement maison du
  prédicteur pilote ; limite v2 conservée : un partage de domaine sous
  la couverture peut fuiter.
- Features de chaîne : définitions identiques à `pair_predictor.py`,
  avec une seule adaptation imposée par les données v2 : les
  transitions, jonctions et runs ne comptent que les résidus
  consécutifs en numérotation (`seqnums` différant de 1), car une
  chaîne observée peut avoir des résidus manquants ; compter une
  transition par-dessus un trou serait un artefact. Une séquence
  unique apparaissant dans plusieurs complexes prend les `seqnums` de
  sa première occurrence retenue (la composition, elle, ne dépend pas
  des trous).
- Négatives : pour chaque positive (A, B), tirages appariés (A, B′) et
  (A′, B), chaîne remplacée appariée sur longueur et composition en
  acides aminés (même score que le prédicteur pilote, sans le terme
  organisme : l'organisme n'est pas dans le cache v2 et aucun
  téléchargement n'est fait pour cette expérience ; différence
  divulguée, elle rend l'appariement un peu moins dur que le pilote) ;
  exclusions : même complexe que la positive, même cluster que le
  partenaire gardé ou que la chaîne remplacée, paire de clusters
  connue positive ou déjà négative, chaîne réutilisée plus de 4 fois.
  Cible 2 négatives par positive. Qualité d'appariement rapportée
  contre tirage aléatoire. Limites connues, comme le pilote : une
  négative peut être une interaction réelle non observée (bruit
  d'étiquette) ; le partenaire partagé fait de la tâche « quel
  partenaire pour A », choix dur qui bloque le raccourci de propension
  d'une protéine seule.

## Modèles comparés (identiques au prédicteur pilote)

Régression logistique L2 (λ = 0,01, features standardisées sur
l'entraînement), trois jeux de features de `pair_predictor.py` :

1. **composition** (baseline forte, ordre-free) : composition AA des
   deux chaînes (moyenne, écart absolu), fractions H/S/B, longueurs,
   charges, hydrophobicité, produits de compatibilité compositionnels
   (charge×charge, H×H, S×S, B×B, H×S croisé, hydrophobicité×).
2. **composition + grammaire** : + profils de transitions 9 H/S/B des
   deux chaînes (moyenne, écart), taux de jonction et jonction S↔H,
   dwell (runs), entropie du profil.
3. **complet** : + compatibilité deux entités (produits élément par
   élément des profils, corrélation, distance L1, cosinus des profils,
   jonction×jonction, S↔H×S↔H).

## Validation sans fuite

- Plis par cluster : clusters assignés à 5 plis équilibrés en taille,
  **10 répétitions**, graines différentes (base 20261215). Une paire
  n'est en test d'un pli que si les clusters de ses deux chaînes sont
  dans ce pli ; l'entraînement d'un pli n'utilise que des paires dont
  aucun cluster n'est dans le pli test. Aucune protéine ni aucun
  cluster des deux côtés ; asserté dans le script à chaque pli.
- Métriques hors échantillon : AUC et logloss par répétition, gains
  moyen grammaire − composition et complet − composition ; IC95 par
  bootstrap groupé (1 000 tirages, rééchantillonnage des clusters,
  poids de paire = produit des comptes de ses deux clusters, gain
  moyenné sur les répétitions), comme le prédicteur pilote.

## Critère pré-enregistré (avant résultats, inchangé du pilote)

- **Signal prédictif** : gain d'AUC moyen du modèle complet sur la
  composition **≥ +0,01** **et** IC95 bootstrap groupé du gain
  **excluant 0**.
- Sinon : **frontière** — la grammaire deux entités, telle que définie,
  n'ajoute pas de valeur prédictive de paire démontrée au-delà de la
  composition dans le cadre plafonné, quel que soit le signe du gain
  ponctuel. Un gain positif sous le seuil ou avec IC couvrant 0 sera
  rapporté comme tel, pas comme un signal.
- Le gain grammaire-sans-compatibilité et le logloss sont rapportés en
  appui ; ils ne renversent pas le critère.
- Étiquette maximale : ce cadre est celui de la réplication v2, mais
  les négatives restent construites et l'échantillon est celui de la
  v2 elle-même (pas un troisième échantillon frais) ; un signal ici
  serait « prédictif dans le cadre plafonné v2 », pas une réplication
  indépendante du prédicteur. Une frontière ici ne retire rien à
  M1/M2/M4 : l'enrichissement local aux interfaces et la prédiction de
  paire depuis les chaînes entières sont deux affirmations distinctes.

## Résultats (ajoutés après exécution, critère inchangé)

Verdict : **frontière**, nette cette fois. Gain d'AUC moyen du modèle
complet sur la composition **−0,0008**, IC95 bootstrap groupé
**[−0,0286 ; +0,0255]** couvrant 0 : les deux conditions du critère
pré-enregistré échouent (gain < +0,01 et IC couvrant 0). Dans le cadre
plafonné où M1/M2/M4 ont répliqué, la grammaire des chaînes entières
et la compatibilité deux entités n'ajoutent aucune valeur prédictive
de paire démontrée au-delà de la composition appariée. Ce n'est pas
un quasi-signal sous le seuil comme le pilote (+0,008) : le gain
ponctuel est nul.

Script `pair_predictor_capped.py`, journal
`docs/pair_predictor_capped_run.log`, brut
`docs/pair_predictor_capped_results.json`. Données locales
uniquement, aucun téléchargement, rien publié, posté ou poussé.

### Échantillon effectif

- 627 assemblages v2, plafond asserté dans le script (max 8 chaînes,
  max 341,9 kDa). 1 472 séquences observées uniques retenues,
  **1 088 clusters** MMseqs2 30 % (plus grand 6 : le cadre v2 est
  beaucoup moins redondant en familles que le pilote, 528 clusters
  dont un de 92).
- 1 134 paires brutes ≥30 contacts → **523 positives** dédupliquées
  par paire de clusters (contre 299 sur le pilote), **1 046 négatives**
  appariées (2 par positive, cible atteinte partout).
- Appariement des négatives : |Δlog longueur| moyen 0,027 (aléatoire
  0,817), distance de composition L1 0,326 (aléatoire 0,541).
  Organisme non apparié (absent du cache v2, divulgué au protocole).
- Validation : 10 répétitions × 5 plis par cluster, aucun cluster
  commun train/test (asserté) ; 283–333 paires testées par
  répétition, dont 92–121 positives.

### Chiffres (moyennes sur 10 répétitions)

- AUC composition seule : **0,556**. Plus haute que sur le pilote
  (0,505) : sans appariement organisme et sur assemblages biologiques
  plafonnés, la composition sépare davantage ; ce n'est pas comparable
  terme à terme, l'appariement diffère.
- AUC composition + grammaire (sans compatibilité) : 0,555, gain
  **−0,0014**, IC95 [−0,0258 ; +0,0234].
- AUC modèle complet (+ compatibilité deux entités) : **0,556**, gain
  **−0,0008**, IC95 [−0,0286 ; +0,0255]. Contrairement au pilote, la
  compatibilité ne produit même pas le petit gain ponctuel (+0,008
  alors) ; gains par répétition instables, de −0,020 à +0,041, 4
  positifs sur 10.
- Logloss : composition 0,640, modèle complet 0,644, différence
  +0,0036 en défaveur de la grammaire, IC95 [−0,0051 ; +0,0121].
  En appui, pas de renversement du critère.
- Puissance : l'IC du gain est environ deux fois plus étroit que sur
  le pilote (±0,027 contre ±0,06) grâce aux 523 positives et aux 10
  répétitions ; un vrai gain de +0,01 resterait compatible avec l'IC,
  un gain ≥ +0,03 est exclu. Frontière = pas de signal démontré, pas
  preuve d'absence d'un très petit effet.

### Limites

- Négatives construites : interactions réelles non observées possibles
  (bruit d'étiquette), partenaire partagé = tâche « quel partenaire »,
  plus dure que paires quelconques. Organisme non apparié : la
  baseline composition peut exploiter un signal d'organisme que le
  pilote bloquait, ce qui joue contre la grammaire dans la comparaison
  relative ; à l'inverse, un appariement organisme aurait pu relever
  le gain relatif, non testé ici faute de données locales.
- Chaînes entières seulement (obligé, sinon fuite d'interface) : le
  signal M1/M2/M4 est local à l'interface, dilué ici dans toute la
  séquence observée. Modèle logistique linéaire, pas de modèle non
  linéaire testé ; features identiques au pilote par choix de
  comparabilité, pas optimisées pour ce cadre.
- Même échantillon que la v2 (pas un troisième échantillon frais) ;
  clusters MMseqs2 30 %/80 % comme la v2, partage de domaine sous la
  couverture possible, plutôt en faveur d'un gain, donc pas
  l'explication du négatif.
- Séquences observées (résidus manquants possibles), transitions
  comptées entre résidus consécutifs seulement.

### Interprétation

Les deux affirmations restent distinctes et toutes deux tiennent dans
leur périmètre : (1) enrichissement en jonctions aux interfaces et
alignement porte-à-porte faible, répliqués en pré-enregistré dans le
cadre plafonné (M1 +0,0277, M2 +0,0041, M4 +0,0650) ; (2) pas de
conversion de ce signal local en prédicteur de paire depuis les
chaînes entières au-delà de la composition, ni sur le pilote
(+0,008, frontière) ni, plus nettement, sur le cadre plafonné
(−0,0008, frontière). La compatibilité de profils M4 mesurée sur les
interfaces réelles ne se retrouve pas, avec ces features, comme
pouvoir discriminant sur des paires construites. Retester exigerait
une autre hypothèse de features (par exemple des segments candidats
type porte plutôt que la chaîne entière, avec contrôle de fuite
explicite) ou un échantillon de familles bien plus grand ; empiler un
modèle plus compliqué sur les mêmes features n'est pas justifié par
ces chiffres. Rien publié, rien poussé ; registre des preuves non
modifié par cette expérience (à mettre à jour par le parent si voulu :
« pair predictor gain +0.008 below threshold » devient deux frontières,
pilote et cadre plafonné).
