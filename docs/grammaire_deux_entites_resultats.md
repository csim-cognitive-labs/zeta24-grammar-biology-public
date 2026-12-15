# Grammaire deux entités — pilote interfaces, résultats (2026-12-14)

Verdict : **préliminaire, signal d'ordre réel mais petit**. Les
interfaces sont enrichies en jonctions au-delà des trois contrôles de
séquence ; les jonctions se font face légèrement plus que le hasard ;
les profils de transitions des partenaires se ressemblent plus que des
paires aléatoires. Rien de répliqué, un seul échantillon, à confirmer
sur assemblages biologiques et échantillon disjoint.

Script `ppi_two_entities.py`, journal
`docs/grammaire_deux_entites_run.log`, brut
`docs/grammaire_deux_entites_results.json`. Métriques M1-M4
pré-enregistrées dans `docs/grammaire_deux_entites.md` avant calcul.

## Échantillon

- RCSB : X-ray, résolution ≤ 2,5 Å, 2-4 entités protéiques, masse
  ≤ 400 kDa ; 24 521 éligibles, 10 000 récupérés, mélangés graine
  20261214. Fichiers RCSB inaccessibles ce soir (connexion fermée),
  repli PDBe PDB unité asymétrique.
- Hétérocomplexes seulement (séquences partenaires différentes),
  interface ≥ 30 contacts inter-chaînes CB < 8 Å, ≥ 12 résidus
  d'interface par chaîne, déduplication par ensemble de séquences.
- **600 complexes**, 82 217 résidus d'interface, 107 181 résidus de
  surface exposée non-interface, 116 612 contacts inter-chaînes.

## Résultats

- **M1 jonctions interface − surface : +0,0313**
  (84,7 % contre 81,6 %), bootstrap par complexe IC95
  [0,0251 ; 0,0373]. Jonction S↔H stricte : +0,0395
  (60,3 % contre 56,3 %).
- Contrôles M1 (50 tirages chacun) : permutation composition
  constante 0,0029 ± 0,0019 ; shuffle dwell 0,0040 ± 0,0029 ;
  Markov ordre 1 0,0035 ± 0,0021. Observé ≈ 8-10× les contrôles :
  l'ordre porte le signal, pas la seule composition.
- **M2 jonctions face à jonctions : +0,0052** au-dessus de
  l'indépendance (73,1 % de contacts double-jonction, marginales
  85,1 % / 85,3 %), IC95 [0,0038 ; 0,0066]. Contrôles ≈ 0,0005.
  Réel mais petit : la porte fait face à la porte, faiblement.
- M3 complémentarité : contacts H-H ×1,12, S-S ×1,10, B-B ×1,16
  contre indépendance ; H-S ×0,90. Charges opposées : 62,6 % des
  paires chargées. Même régime face à même régime, cohérent avec
  un langage partagé, descriptif.
- **M4 reproduction de profil : corrélation moyenne 0,882** entre
  profils de transitions interface des partenaires (1 165 paires),
  contre 0,844 ± 0,003 pour paires aléatoires de complexes
  différents. Écart +0,038, très au-delà du bruit d'appariement,
  mais les profils se ressemblent déjà beaucoup entre complexes
  quelconques (grammaire H/S/B universelle) : la part spécifique
  au partenaire est le +0,038, pas le 0,882.
- Prédicteur interface vs surface, validation groupée par complexe
  5 plis : AUC composition 0,643, composition + grammaire 0,647,
  gain **+0,004**. Petit, dans le sens de G2-1, pas un prédicteur
  d'interface compétitif.

## Composition (à ne pas confondre avec l'effet d'ordre)

Interface H 39,9 % / S 46,7 % / B 13,4 % ; surface exposée
H 22,4 % / S 64,0 % / B 13,6 %. L'interface est hydrophobe, connu.
L'apport nouveau est M1/M2 au-dessus des contrôles à composition,
dwell et Markov constants.

## Analogue Zeta24 tours / M(z), inventaire local

- Public/local accessible : Towers = mots d'écarts, équivalences
  compilées mot ↔ Tower, égalité mot zéros/miroir ↔ β = 1/2
  (`docs/prime_grammar_article_en.md` §3) ; alternance zéros/premiers
  durées (`docs/zeros_premiers_alternance.md`) ; premier partagé en
  somme de Tours, Q475/E526 ouverts. Aucune formule « M(z) » trouvée
  dans le local/public consulté ce soir : elle vit probablement dans
  le privé, non relu, rien publié du privé.
- Analogue formel retenu : deux entités, chacune sa grammaire de
  transitions, relation de contact entre elles ; reproduction =
  profil de l'une prédit profil de l'autre au contact (M4), comme
  grammaire des zéros / grammaire des premiers.
- Lean : `lean/TwoEntities.lean`, compilé sans erreur ni sorry
  (LEAN_OK). Excès face-à-face symétrique par échange des entités,
  complémentarité symétrique, profils de transitions. Prouve la
  cohérence des définitions, pas la biologie.

## Limites

- Unité asymétrique PDB, pas assemblage biologique : une part des
  interfaces peut être empilement cristallin malgré le seuil
  ≥ 30 contacts et l'hétérocomplexe. À refaire sur assemblages.
- Pas de déduplication par famille (séquences exactes seulement),
  bootstrap par complexe ne corrige pas l'homologie.
- Surface exposée définie par degré intra ≤ 2, pas SASA réelle.
- Taux de jonction de base très haut (82-85 %) : définition large
  (tout changement de famille voisin), effet M1 petit en absolu.
- Un seul échantillon, pas de réplication disjointe, pas de
  virus-hôte (G2-3) ni prédicteur de paire (expérience B) ce soir.

## Suite

1. Réplication assemblages biologiques + déduplication famille,
   échantillon disjoint. 2. Expérience B prédicteur de paire si
   réplication tient. 3. Virus-hôte G2-3. Critère d'arrêt inchangé :
   aucun gain après contrôles sur réplication = frontière négative.
