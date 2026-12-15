# Virus-hôte deux entités (G2-3) — résultats (2026-12-14)

## Pré-enregistrement (écrit avant tout calcul de métrique)

Exploration préalable limitée aux comptes d'éligibilité RCSB (aucune
métrique calculée) : 4 904 entrées expérimentales avec lignée
« Homo sapiens » et lignée « Viruses » ; 3 388 avec résolution
combinée ≤ 3,5 Å, 2-6 entités protéiques, masse ≤ 800 kDa.

Hypothèse G2-3 (porte d'entrée) : les virus ciblent des jonctions de
régime de l'hôte. Définitions identiques au pilote PPI
(`ppi_two_entities.py`) : familles H (AILMFVWY), S (STNQKRHDEC),
B (GP) ; résidu « à la jonction » si famille différente du voisin
précédent ou suivant consécutif dans la séquence observée ;
interface = contact inter-chaînes CB (CA si absent) < 8 Å ;
surface exposée non-interface = degré intra-chaîne (CB < 8 Å,
séparation ≥ 12) ≤ 2 et aucun contact inter-chaînes < 8 Å vers
quelque chaîne que ce soit.

Échantillon primaire :
- RCSB, entrées expérimentales, lignée source « Homo sapiens » ET
  lignée « Viruses », résolution combinée ≤ 3,5 Å, 2-6 entités
  protéiques, masse ≤ 800 kDa. X-ray et cryo-EM inclus (méthode
  rapportée, sensibilité X-ray seul et ≤ 2,5 Å).
- Mapping chaîne → organisme par RCSB GraphQL (auth_asym_ids,
  taxid source, lignée). Chaîne hôte : source unique taxid 9606.
  Chaîne virale : lignée contenant 10239 (Viruses). Chaînes
  chimériques/multi-sources ou autre organisme : exclues des paires,
  mais leurs contacts disqualifient la surface exposée.
- Hôtes anticorps exclus du primaire (description : antibody,
  immunoglobulin, Fab, nanobody, VHH, scFv, heavy/light chain,
  T-cell receptor/TCR) : un anticorps humain anti-antigène viral
  n'est pas la porte d'entrée naturelle. Sensibilité avec anticorps
  inclus rapportée séparément.
- Chaînes observées ≥ 40 résidus ; paire hôte-virus qualifiante :
  ≥ 30 contacts CB < 8 Å et ≥ 12 résidus d'interface de chaque côté ;
  complexe retenu si ≥ 1 paire qualifiante, ≥ 20 résidus hôte
  exposés non-interface. Unité asymétrique PDB (pas assemblage
  biologique), premier modèle seulement.
- Déduplication : (1) exacte par ensemble de séquences observées
  hôte+virus ; (2) primaire dédupliqué par paire de clusters de
  séquences ~90 % identité (containment de 4-mères ≥ 0,70, glouton),
  un complexe par (clusters hôte, clusters virus), meilleure
  résolution gardée. Bootstrap par complexe sur l'ensemble
  dédupliqué ; sensibilité bootstrap par groupe large (cluster hôte
  containment ≥ 0,30 × taxid viral).

Métriques :
- **M1_hôte** (primaire) = part de résidus hôte à la jonction,
  interface virus-hôte moins surface exposée non-interface hôte.
- M1_virus (secondaire, même définition côté viral).
- M2 = jonctions face à jonctions : part des contacts hôte-virus
  double-jonction moins produit des marginales.
- M4 = corrélation des profils de transitions (9 fréquences,
  segments interface ±5) hôte vs virus, contre paires aléatoires
  de complexes différents.
- Descriptif : composition H/S/B interface vs exposée (biais
  hydrophobe d'interface connu, à ne pas confondre avec l'effet
  d'ordre), M1 stratifié par famille et M1 standardisé composition.

Contrôles de séquence (100 tirages, chaînes hôte+virus) :
permutation à composition constante par chaîne, shuffle des runs
(dwell constant), Markov ordre 1 par chaîne. Paires aléatoires
pour M4. Bootstrap 2 000 tirages.

Critère (fixé par la tâche, avant calcul) : **soutenu** seulement si
sur l'ensemble primaire dédupliqué M1_hôte ≥ +0,015, IC95 bootstrap
excluant 0, et M1_hôte ≥ 3× la moyenne de chacun des trois
contrôles (si une moyenne de contrôle ≤ 0, ce contrôle est passé
dès que M1 ≥ +0,015). Sinon verdict négatif ou préliminaire.
Garde-fou SARS-CoV-2 (taxid 2697049, surreprésenté attendu) :
stratification SARS-CoV-2 seul / hors SARS-CoV-2 ; si le primaire
passe mais que le hors-SARS-CoV-2 s'effondre (< +0,015 ou IC
incluant 0), verdict ramené à préliminaire dominé SARS-CoV-2.
Étiquette maximale : préliminaire/soutenu sur cet échantillon,
pas répliqué (un seul échantillon, unité asymétrique).

Script : `virus_host_two_entities.py`, brut
`docs/virus_host_results.json`, journal
`docs/virus_host_run.log`. Rien publié, posté ni poussé.

## Résultats

Verdict : **critère pré-enregistré formellement atteint de justesse,
mais préliminaire fragile — pas un effet d'ordre robuste.**
M1_hôte primaire +0,0167 (seuil +0,015), IC95 bootstrap par complexe
[+0,0015 ; +0,0315], contrôles ≈ −0,001, hors SARS-CoV-2 +0,0235 :
les trois conditions et le garde-fou SARS-CoV-2 sont remplis.
Mais (1) le bootstrap par groupe large inclut 0
[−0,0021 ; +0,0375] ; (2) M1 standardisé composition tombe à
+0,0013 : ~92 % du signal brut est la localisation de composition
(interface hydrophobe connue), pas l'ordre dans la séquence ;
(3) sans déduplication par paire de clusters, M1_hôte devient
−0,0103, dominé par les doublons ACE2–coronavirus, paire réelle
fortement négative ; (4) M2 face-à-face ≈ 0. À comparer au pilote
PPI : M1 +0,0313, M2 +0,0052 sur 600 complexes. Ici l'enrichissement
hôte est plus petit, hétérogène, et non séparé de la composition.
Le côté viral est plus régulier (M1_virus +0,0288, positif dans
toutes les sensibilités), avec le même caveat composition.

Correction d'audit (transparence) : le premier run, avec le regex
anticorps initial, donnait 284 complexes et M1_hôte +0,0230.
L'audit des descriptions hôtes a montré des anticorps/nanocorps
échappant au regex (H/L chain, VH/VL, Fv, noms courts type NC2,
NN2, D5, Sb92), des liants ingénierés (UbV) et deux erreurs
d'annotation (gp41, glycoprotéine D étiquetées humaines).
Regex élargi + liste manuelle dans le script, 274 chaînes
reclassées, run refait : ce sont les chiffres ci-dessous qui font
foi. Une contamination résiduelle par descriptions ambiguës reste
possible.

### Entonnoir

- 4 904 entrées humain+virus ; 3 388 après filtres (résolution
  ≤ 3,5 Å, 2-6 entités protéiques, ≤ 800 kDa), métadonnées 3 388.
- Sans chaîne virale 84, sans chaîne humaine 147, hôte anticorps
  seul 1 630 (regex initial), hôte non-anticorps + virus 1 527 ;
  3 157 structures tentées, 0 échec de téléchargement.
- Construits 1 667 ; rejetés : aucune paire qualifiante 1 442,
  nombre de chaînes 36, surface hôte exposée < 20 résidus 12.
- Déduplication exacte : 1 636, dont virus-hôte non-anticorps 494
  et anticorps-seul 1 142. Clusters ~90 % identité (containment
  4-mères ≥ 0,70) : 2 936 séquences humaines uniques → 981 clusters,
  2 200 virales → 368.
- **Primaire dédupliqué par paire de clusters : 217 complexes**
  (134 X-ray, 83 cryo-EM ; SARS-CoV-2 sensu stricto 14, hors
  SARS-CoV-2 203), 10 196 résidus hôte d'interface, 39 116 exposés,
  10 160 résidus viraux d'interface, 30 690 exposés,
  26 309 contacts hôte-virus. Hôtes fréquents (chaînes) :
  bêta-2-microglobuline 25, ACE2 23, ubiquitine 19, CD4 19,
  membrane cofactor protein 17, p53 15. Ce ne sont pas que des
  récepteurs d'entrée : cibles intracellulaires incluses
  (ubiquitine, p53, élongines), donc « porte d'entrée » au sens
  large de ciblage de l'hôte.

### Métriques

| ensemble | n | M1_hôte [IC95] | M1_virus [IC95] | M2 [IC95] |
|---|---|---|---|---|
| primaire dédupliqué | 217 | +0,0167 [0,0015 ; 0,0315] | +0,0288 [0,0111 ; 0,0463] | +0,0003 [−0,0026 ; 0,0033] |
| hors SARS-CoV-2 | 203 | +0,0235 [0,0080 ; 0,0390] | +0,0277 [0,0089 ; 0,0464] | −0,0000 [−0,0030 ; 0,0032] |
| SARS-CoV-2 seul | 14 | −0,0302 [−0,0778 ; 0,0107] | +0,1014 [0,0681 ; 0,1425] | +0,0064 [0,0000 ; 0,0128] |
| X-ray seul | 134 | +0,0199 [−0,0000 ; 0,0397] | +0,0224 [−0,0013 ; 0,0448] | +0,0012 [−0,0024 ; 0,0051] |
| résolution ≤ 2,5 Å | 66 | +0,0141 [−0,0152 ; 0,0407] | +0,0339 [0,0057 ; 0,0628] | −0,0012 [−0,0065 ; 0,0041] |
| exact, sans dédup paire | 494 | −0,0103 [−0,0200 ; −0,0007] | +0,0475 [0,0362 ; 0,0581] | +0,0009 [−0,0010 ; 0,0028] |
| anticorps inclus, dédup | 1 132 | −0,0134 [−0,0230 ; −0,0038] | +0,0316 [0,0249 ; 0,0383] | +0,0026 [0,0008 ; 0,0043] |

- Jonctions hôte : interface 82,7 % contre exposée 81,0 % ;
  virus : 82,5 % contre 79,7 %. M2 : double-jonction 69,8 %,
  marginales 84,0 % / 83,0 % — pas de porte face à porte ici,
  contrairement au petit M2 du pilote PPI.
- M4 reproduction de profil : corrélation hôte-virus 0,820
  (432 paires) contre 0,804 ± 0,005 paires aléatoires, écart
  +0,016, plus petit que le +0,038 du pilote PPI ; anticorps
  inclus : 0,757 contre 0,759, écart nul.
- Contrôles primaire (100 tirages) M1_hôte : permutation −0,0016
  ± 0,0049, dwell −0,0013 ± 0,0057, Markov1 −0,0012 ± 0,0044 ;
  M1_virus ≈ +0,003 ; M2 ≈ +0,0002 à +0,0005. Hors SARS-CoV-2 :
  M1_hôte contrôles −0,0000 / +0,0023 / +0,0014. Ces contrôles
  détruisent aussi la localisation de composition à l'interface :
  ils montrent que le signal n'est pas un artefact de composition
  globale des chaînes, pas qu'il dépasse la composition locale.

### Composition : l'essentiel du signal

Interface hôte H 33,2 % / S 54,3 % / B 12,5 % contre exposée
H 22,7 % / S 65,4 % / B 11,9 % (virus : H 34,3 % contre 24,5 %) :
le biais hydrophobe d'interface connu. M1_hôte par famille :
H −0,0523, S +0,0330, B +0,0065 ; standardisé sur la composition
d'interface : **+0,0013** primaire, +0,0045 hors SARS-CoV-2,
−0,0191 en exact. Diagnostic post-hoc : une permutation stratifiée
préservant exactement la composition de chaque strate
(interface/exposée/autre) donne M1_hôte moyen +0,0301, au-dessus de
l'observé +0,0167 — mais elle détruit aussi les runs, donc c'est
une borne « composition seule en ordre iid », pas un test d'ordre
propre. Conclusion composition : l'enrichissement en jonctions
côté hôte est compatible avec la seule localisation des familles
à l'interface ; un effet d'ordre résiduel, s'il existe, est
≤ ~+0,005, sous le seuil de +0,015.

### Hétérogénéité et pondération

Le signe de M1_hôte dépend de l'unité d'analyse. En exact
(494 complexes), 189 sont des complexes ACE2 (M1 poolé −0,0455) ;
les trois plus gros clusters de paires dupliquées sont ACE2–
coronavirus (123, 41 et 8 complexes, M1 poolés −0,0538, −0,0421,
−0,0455), puis CD4–VIH (13 complexes, +0,3208, petit domaine CD4).
La déduplication par paire (une voix par paire hôte-virus) est
l'unité défendable contre la pseudo-réplication, mais elle masque
que la paire la mieux documentée va dans l'autre sens. La
stratification SARS-CoV-2 par taxid exact 2697049 laisse d'autres
coronavirus ACE2 dans le « hors SARS-CoV-2 ». Anticorps inclus :
M1_hôte négatif (−0,0134), ce qui confirme que mélanger anticorps
et hôtes naturels inverse le signe — l'exclusion était nécessaire,
et montre aussi la fragilité du signe selon la définition de
« hôte ».

### Limites

- Unité asymétrique PDB, pas assemblage biologique ; interfaces
  d'empilement possibles malgré ≥ 30 contacts.
- Surface exposée par degré intra ≤ 2, pas SASA réelle ; taux de
  jonction de base ~81-83 %, définition large.
- Déduplication par containment de 4-mères, proxy d'identité, pas
  alignement ; homologie lointaine non corrigée (bootstrap par
  groupe large : IC M1_hôte inclut 0).
- Exclusion anticorps sur descriptions, contamination résiduelle
  possible ; hôtes = cibles variées, pas seulement récepteurs
  d'entrée ; taxids viraux multi-sources parfois absents.
- Un seul échantillon, pas de réplication disjointe ; X-ray et
  cryo-EM mélangés (sensibilités séparées ci-dessus, IC incluant
  souvent 0 par perte d'effectif).

### Suite proposée

1. Réplication disjointe pré-enregistrée avec critère sur M1
   standardisé composition (pas seulement brut) et bootstrap par
   groupe large — recommandé avant toute extension.
2. Restreindre aux récepteurs d'entrée annotés (ACE2, CD4, DPP4,
   éphrines…) contre cibles intracellulaires, pour tester G2-3
   au sens strict.
3. Assemblages biologiques + déduplication par alignement/famille,
   comme pour la réplication PPI.
