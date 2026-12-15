# Virus-hôte récepteurs d'entrée annotés — résultats (2026-12-15)

## Pré-enregistrement (écrit avant tout calcul de métrique de ce run)

Contexte : run précédent `docs/virus_host_resultats.md`, n=217
dédupliqué, M1_hôte brut +0,0167 mais M1 standardisé composition
+0,0013 (~92 % composition), M2 ≈ 0, bootstrap groupe large incluant
0, hôtes = cibles variées pas seulement récepteurs d'entrée.
Deux entités v2 répliquée dans le cadre plafonné (M1 +0,0277,
M2 +0,0041, n=627) : ne dit rien du virus-hôte.

Question stricte G2-3 : aux interfaces virus–récepteur d'entrée
humain **annotées comme telles pour ce virus**, l'enrichissement en
jonctions côté hôte dépasse-t-il la seule composition H/S/B ?

Annotation publique retenue, indépendante des métriques :
**KEGG Virus Entry, table br03220** « Viral entry protein – human
receptor protein interactions » (virus, taxid, protéine d'entrée,
récepteur humain en symboles de gènes, PMID), table protéique
seulement (la table récepteurs non protéiques glycanes/compounds est
exclue). C'est une annotation **par paire** (taxid viral × gène
hôte), plus stricte qu'une liste d'hôtes. Limites connues d'avance :
couverture partielle (~une centaine de virus), récepteurs
d'attachement et co-récepteurs mélangés aux récepteurs principaux,
pas de distinction entrée productive / attachement, taxids parfois
au niveau espèce/groupe. L'alternative GO:0001618 « virus receptor
activity » (UniProt, humain revu) ne donne que 36 protéines et omet
des récepteurs canoniques : trop incomplète comme source primaire,
non retenue.

Définitions identiques aux runs précédents : familles H (AILMFVWY),
S (STNQKRHDEC), B (GP) ; résidu « à la jonction » si famille
différente du voisin précédent ou suivant consécutif ; interface =
contact inter-chaînes CB (CA si absent) < 8 Å ; surface exposée
non-interface = degré intra-chaîne (CB < 8 Å, séparation ≥ 12) ≤ 2
et aucun contact inter-chaînes < 8 Å vers quelque chaîne que ce
soit. Unité asymétrique PDB, premier modèle.

Échantillon primaire (strict, paire annotée) :
- Même cadre RCSB que le run précédent : entrées expérimentales,
  lignée « Homo sapiens » ET « Viruses », résolution combinée
  ≤ 3,5 Å, 2-6 entités protéiques, masse ≤ 800 kDa.
- Gène récepteur KEGG → UniProt humain revu par `gene_primary`
  exact ; gène sans mapping unique exclu et journalisé.
- Chaîne hôte : source unique taxid 9606, non anticorps (regex
  élargi du run précédent), UniProt = récepteur KEGG.
- Chaîne virale : lignée taxonomique RCSB contenant le taxid KEGG
  annoté pour ce gène (le taxid KEGG peut être l'ancêtre espèce/
  groupe du taxid souche de la structure).
- Paire qualifiante : chaînes observées ≥ 40 résidus, ≥ 30 contacts
  CB < 8 Å, ≥ 12 résidus d'interface de chaque côté ; complexe
  retenu si ≥ 1 paire qualifiante et ≥ 20 résidus hôte exposés
  non-interface. Seules les chaînes des paires qualifiantes entrent
  dans les métriques (l'exposition reste disqualifiée par les
  contacts vers toutes les chaînes).
- Déduplication : exacte par séquences observées, puis une voix par
  paire de clusters de séquences (containment 4-mères ≥ 0,70,
  ~90 % identité), meilleure résolution gardée, comme avant.

Métrique principale, fixée d'avance :
- **M1_hôte standardisé composition** = Σ_f w_f · (jonction
  interface − jonction exposée | famille f), f ∈ {H,S,B},
  w_f = part de f à l'interface hôte. C'est le critère principal,
  pas le brut.
- Secondaires : M1_hôte brut, M1_virus brut et standardisé, M2
  porte face à porte, M4 profils de transitions contre paires
  aléatoires, composition interface vs exposée.
- Contrôles de séquence, 100 tirages, chaînes hôte+virus :
  permutation à composition constante par chaîne, shuffle des runs
  (dwell), Markov ordre 1 ; plus permutation stratifiée préservant
  la composition de chaque strate (interface/exposée/autre) par
  chaîne, diagnostic composition. M1 standardisé recalculé à chaque
  tirage.
- Bootstrap 2 000 tirages : par complexe, et **par groupe**
  (gène hôte × taxid KEGG viral), unité d'indépendance biologique.
  Leave-one-group-out rapporté.

Critère (fixé avant calcul) : **soutenu** seulement si
(1) n dédupliqué ≥ 30 et ≥ 10 groupes gène×virus,
(2) M1 standardisé ≥ +0,010,
(3) IC95 bootstrap par groupe excluant 0,
(4) M1 standardisé ≥ 3× la moyenne de chacun des contrôles
permutation/dwell/Markov (moyenne ≤ 0 : contrôle passé si le seuil
est atteint),
(5) M1 standardisé > 0 après retrait du plus gros groupe.
Si (1) échoue : verdict **faisabilité insuffisante**, métriques
descriptives seulement, aucune revendication. Sinon, si un autre
point échoue : négatif/préliminaire selon les chiffres.
Sensibilité large (secondaire, jamais à la place) : hôte = gène
récepteur KEGG quel que soit le virus (annotation hôte seule).
Étiquette maximale : préliminaire/soutenu sur cet échantillon,
pas répliqué (recouvrement avec le run précédent attendu :
ACE2, CD4, CXADR…).

Script : `virus_host_receptors.py`, brut
`docs/virus_host_receptors_results.json`, journal
`docs/virus_host_receptors_run.log`. Rien publié, posté ni poussé.

## Résultats

Verdict : **non soutenu — les données annotées existent, mais
l'effet standardisé est quasi nul et l'hétérogénéité entre groupes
rend l'échantillon impuissant pour un effet de l'ordre de +0,010.**
Primaire strict : n=38 complexes dédupliqués, 21 groupes
gène×virus, M1_hôte brut +0,0164, **M1 standardisé +0,0021**
(seuil +0,010 non atteint), IC95 bootstrap par groupe
[−0,0662 ; +0,0872], retrait du plus gros groupe (CD4×VIH-1) :
−0,0420. Trois des six conditions échouent. Comme dans le run
précédent, ~87 % du brut disparaît à la standardisation
composition. Le signal restant est porté par un seul groupe,
CD4–VIH-1 (M1 standardisé de groupe +0,25, petit domaine CD4),
contre ACE2–SARS-CoV-2 négatif (−0,054) : pas un effet général
des récepteurs d'entrée.

### Entonnoir et faisabilité

- KEGG br03220 table protéique : 190 paires (taxid viral × gène),
  76 taxids, 91 symboles ; 1 ligne ambiguë exclue (HTLV-2, pas de
  récepteur explicite). Mapping UniProt humain revu
  `gene_primary` exact : 87/89 gènes ; exclus HLA-DR (pas un gène
  unique), HSPA1 (primaire HSPA1A) et NCL (primaire NUCLEOLIN) —
  perte documentée, règle pré-enregistrée non modifiée après coup.
- RCSB même cadre que le run précédent : 3 388 entrées filtrées ;
  311 avec hôte récepteur KEGG + virus (large), **251 avec paire
  strictement annotée** ; construits 243 strict / 296 large
  (rejets : aucune paire qualifiante 8/14, exposée hôte < 20 : 0/1).
- Déduplication exacte 217 strict, puis paire de clusters :
  **38 strict** (25 X-ray, 13 cryo-EM), 63 large. C'est
  l'effondrement par pseudo-réplication (ACE2–coronavirus,
  CD4–VIH répétés) qui limite la puissance, pas l'absence de
  structures : 1 776 résidus hôte d'interface, 6 543 exposés,
  4 554 contacts, mais seulement 21 groupes indépendants, dont
  15 à un seul complexe. Groupes : CD4×11676 (VIH-1) 10,
  ACE2×2697049 (SARS-CoV-2) 5, ANPEP, DPP4, CD46 (adénovirus B),
  SLC10A1 2 chacun, 15 groupes à 1.
- Puissance, dite précisément : IC95 groupe de largeur 0,15 ;
  détecter +0,010 demanderait, à hétérogénéité égale, un ordre de
  grandeur de groupes en plus. Les structures PDB annotées
  récepteur d'entrée ne le fourniront pas à court terme : la
  faisabilité d'un test décisif au seuil +0,010 est donc
  **insuffisante en l'état des données publiques**, même si le
  test descriptif ci-dessous est faisable et fait.

### Métriques

| ensemble | n / groupes | M1_hôte brut [IC groupe] | M1_hôte std [IC groupe] | M1_virus std | M2 [IC groupe] |
|---|---|---|---|---|---|
| strict paire annotée | 38 / 21 | +0,0164 [−0,0486 ; 0,1027] | **+0,0021 [−0,0662 ; 0,0872]** | +0,0082 | +0,0049 [−0,0094 ; 0,0121] |
| large hôte seul (sensibilité) | 63 / 35 | +0,0272 [−0,0244 ; 0,0844] | +0,0106 [−0,0390 ; 0,0656] | +0,0202 | +0,0014 [−0,0067 ; 0,0076] |

IC bootstrap par complexe strict, M1 std : [−0,0368 ; +0,0519],
aussi large — l'hétérogénéité est entre complexes, pas seulement
entre groupes. Composition hôte strict : interface H 33,6 % /
S 52,5 % / B 13,9 % contre exposée H 21,9 % / S 64,9 % / B 13,2 %
(biais hydrophobe connu). M1 par famille : H −0,0612, S +0,0393,
B +0,0145. M4 strict : corrélation 0,820 contre 0,817 ± 0,010
paires aléatoires, excès +0,0033 (75 paires) — négligeable,
contrairement au +0,0650 de la réplication deux entités v2.
M2 strict +0,0049 mais IC groupe incluant 0 ; large +0,0014.

Contrôles strict (100 tirages, M1 std moyen) : permutation
−0,0010, dwell −0,0085, Markov −0,0079 — condition 3× formellement
passée car moyennes ≤ 0, mais l'observé +0,0021 est dans le bruit
des tirages (sd ≈ 0,011–0,015). Permutation stratifiée préservant
la composition par strate : +0,0057, au-dessus de l'observé —
compatible avec la seule localisation de composition, comme au
run précédent (+0,0301 stratifié contre +0,0167 brut observé).

Hétérogénéité par groupe (diagnostic descriptif, M1 std) :
CD4×VIH-1 +0,2515 (n=10, interface hôte 464 résidus, exposée 553 :
petit domaine, effet de bord de domaine possible), SLC10A1×HBV
+0,0319, NECTIN4 +0,1086 (n=1) ; à l'inverse CD46×adénovirus B
−0,1304, PDGFRA −0,1421 (n=1), ACE2×SARS-CoV-2 −0,0542,
ANPEP −0,0655, MXRA8 −0,0640. Leave-one-group-out : de −0,0420
(sans CD4×VIH-1) à +0,0227 (sans CD46×adénovirus B) ; sans
ACE2×SARS-CoV-2 : +0,0162. Le signe dépend du groupe retiré :
aucune lecture « les virus ciblent les jonctions du récepteur »
n'est défendable sur ces données.

Sensibilité large (hôte récepteur KEGG, virus quelconque,
n=63) : M1 std +0,0106 atteint le seuil en point, mais IC groupe
[−0,0390 ; +0,0656] et −0,0105 sans CD4×VIH-1 ; elle inclut des
paires non annotées (ACE2×autres coronavirus, EFNB2×henipavirus
non apparié au taxid KEGG…) et ne peut pas remplacer le primaire.

### Limites

- KEGG : couverture partielle, attachement/co-récepteurs mélangés,
  taxid parfois groupe (adénovirus) ; appariement par lignée
  RCSB, donc un taxid KEGG ancêtre peut apparier une souche
  voisine. NCL/HSPA1/HLA-DR perdus au mapping.
- Unité asymétrique, surface exposée par degré (pas SASA),
  déduplication par containment 4-mères, définitions héritées.
- Recouvrement avec le run précédent (ACE2, CD4, CXADR…) :
  pas une réplication indépendante, un sous-ensemble annoté.
- Groupes à n=1 majoritaires ; bootstrap groupe honnête mais
  très large ; effet CD4 possiblement lié au petit domaine
  tronqué cristallisé, non testé ici.

### Suite proposée

1. Ne pas relancer virus-hôte en l'état : ni le brut ni le
   standardisé ne soutiennent G2-3, en échantillon large comme
   en récepteurs annotés. Le résultat deux entités v2 reste un
   résultat d'hétérocomplexes ordinaires, sans extension
   virus-hôte établie.
2. Si reprise un jour : annotation plus large et datée
   (ViralZone/UniProt « microbial infection » curé à la main,
   mapping NCL corrigé d'avance), assemblages biologiques, et
   critère sur l'hétérogénéité entre groupes plutôt que sur la
   moyenne poolée — ou test par groupe pré-enregistré CD4 vs
   ACE2, assumé comme tel.
3. Publier ce négatif avec le reste : il borne la portée de la
   grammaire deux entités, ce qui renforce le dossier.
