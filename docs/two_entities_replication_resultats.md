# Two-entity grammar — replication results (2026-12-14)

Verdict, under the pre-registered criteria exactly as written:
**negative boundary**. M1 magnitude replicated (+0.0328, pilot +0.0313)
but M1 is only 2.3–3.1× the sequence controls, below the fixed
≥3×-every-control bar, and M2 does not replicate in the primary
sample (−0.0016, CI includes 0). M4 supporting excess passes
(+0.0222 ≥ +0.015). Per protocol, no pair predictor is built on this.

One post-hoc diagnostic, reported beside the primary result and never
instead of it, changes the interpretation but not the verdict: four
mega-assemblies (180–240 chains; the protocol had no mass or
stoichiometry cap, unlike the pilot's 400 kDa cap) hold 50.6% of all
interface residues and drive both the inflated controls and the M2
failure. On the ≤8-kept-chains subset (n = 804) every criterion would
pass. That subset was chosen after seeing the numbers, so it is a
hypothesis for a new pre-registered replication, not a replication.

Script `ppi_two_entities_replication.py`, diagnostics
`ppi_two_entities_replication_diagnostics.py`, raw results
`docs/two_entities_replication_results.json` and
`docs/two_entities_replication_diagnostics.json`, logs
`docs/two_entities_replication_run.log`. Protocol
`docs/two_entities_replication_protocol_en.md`, pilot
`docs/grammaire_deux_entites_resultats.md`. Nothing published, posted
or pushed.

## Sample and funnel (main, heterocomplexes)

Preferred biological assemblies only: PDBe preferred-assembly flag,
RCSB assembly mmCIF, never the asymmetric unit. X-ray, resolution
≤ 2.5 Å, 2–4 protein entities, no mass cap (protocol as written).
Shuffle seed 20261215. Interface ≥ 30 inter-chain CB contacts < 8 Å
(CA if no CB), ≥ 12 interface residues per chain, chains ≥ 40
residues, hetero pair = different observed sequences (pilot rule).
Clustering MMseqs2 `easy-cluster --min-seq-id 0.3 -c 0.8
--cov-mode 0 --cluster-mode 0`. Exclusion: pilot PDB id, then any
entity sharing a 30% cluster with a pilot chain (entity-sequence
prefilter), then again on observed kept-chain sequences at final
selection (this also covers same sequence set). Deduplication: one
complex per sorted cluster-tuple of kept chains, first in shuffled
order. Bootstrap resamples cluster-pair units (= deduplicated
complexes), 2,000 draws. Controls 50 draws each, M4 random pairs
200 draws, definitions identical to the pilot (families H/S/B,
junction = family differs from previous or next consecutive residue,
exposed = intra-chain degree ≤ 2 and non-interface; consecutiveness
by label_seq_id in the assembly mmCIF).

| Step | n |
|---|---:|
| Eligible X-ray ≤2.5 Å, 2–4 protein entities | 24,706 |
| Pilot ids excluded | 600 |
| Pool | 24,106 |
| Candidates considered (waves) | 8,000 |
| Fewer than 2 protein entities ≥40 aa | 2,889 |
| Excluded, entity cluster shared with pilot | 3,452 |
| Entity-prefilter survivors | 1,659 |
| Assemblies processed (102 not processed, buffer stop) | 1,557 |
| Fewer than 2 chains ≥40 in preferred assembly | 129 |
| No pair ≥20 contacts | 20 |
| No qualifying interface ≥30 / ≥12 per chain | 41 |
| Homo-only interface (not in main) | 24 |
| Hetero ≥30 records | 1,343 |
| Excluded at final selection, pilot cluster (observed chains) | 64 |
| Dropped, cluster-pair duplicate | 457 |
| **Final sample** | **822** |

Target ≥600 reached cleanly, no criterion relaxed. Pilot reference:
600 complexes, 1,972 chains ≥40, 1,446 unique chain sequences,
551 pilot clusters in the final clustering (4,357 sequences).

Final sample: 231,546 interface residues, 177,688 exposed
non-interface residues, 383,751 inter-chain contacts. Composition
interface H 38.9% / S 47.5% / B 13.6%; exposed H 23.6% / S 64.0% /
B 12.4% (pilot: 39.9/46.7/13.4 and 22.4/64.0/13.6).

## Primary results vs pilot and fixed criteria

| Metric | Pilot (n=600) | Replication (n=822) | Criterion | Pass |
|---|---|---|---|---|
| M1 junction interface − exposed | +0.0313 [0.0251; 0.0373] | **+0.0328 [0.0253; 0.0412]** (84.7% vs 81.4%) | ≥ +0.015, CI excludes 0 | yes / yes |
| M1 controls (50 draws) | perm 0.0029, dwell 0.0040, Markov 0.0035 | perm 0.0115±0.0014, dwell 0.0146±0.0021, Markov 0.0105±0.0014 | M1 ≥ 3× each (ratios 2.85 / 2.25 / 3.13) | **no** |
| M1 strict S↔H | +0.0395 | +0.0195 | secondary | — |
| M2 junction-facing-junction | +0.0052 [0.0038; 0.0066] | **−0.0016 [−0.0036; +0.0025]** (double 72.2%, marginals 85.7% / 84.5%) | > 0, CI excludes 0 | **no** |
| M4 profile excess | 0.882 vs 0.844, +0.038 | 0.9252 vs 0.9030, **+0.0222** [0.0017; 0.0367], 3,668 pairs | ≥ +0.015 supporting | yes |

Said separately, as pre-registered: junction enrichment magnitude
replicates, but it does not clear the control-ratio bar in this
sample; door-facing-door (M2) does not replicate in the primary
sample. M1 failing any condition = negative boundary, published as
such when Charles decides; pair predictor not built.

## Sensitivities (beside the main numbers, never instead)

- **Real SASA exposed surface** (Shrake–Rupley, probe 1.4 Å,
  50 points/atom, isolated chain, relative SASA ≥ 0.25 by Tien max
  ASA, non-interface; 207,526 exposed residues, junction rate
  81.9%): M1_SASA **+0.0275 [0.0204; 0.0345]**, strict S↔H +0.0216.
  Same direction and size as the degree-based M1.
- **Interface threshold 20 contacts** (same 822 complexes):
  M1 +0.0299 [0.0237; 0.0372], M2 −0.0016 [−0.0035; +0.0025],
  M4 excess +0.0207.
- **Interface threshold 50 contacts** (709 complexes retained):
  M1 +0.0328 [0.0226; 0.0445], M2 −0.0014 [−0.0033; +0.0031],
  M4 excess +0.0166 [−0.0080; +0.0341].
- **Homocomplex stratum**, dedicated sample (X-ray ≤2.5 Å, exactly
  1 protein entity, preferred assembly, same pilot-cluster exclusion
  and deduplication; funnel: 137,931 eligible, 4,000 considered,
  533 entity-cluster excluded, 2,205 assemblies processed, 495
  homo ≥30 records, 1 final pilot-cluster exclusion, 110 cluster
  duplicates dropped, **n = 384**): M1 **+0.0259 [0.0163; 0.0354]**,
  controls perm 0.0029 / dwell 0.0056 / Markov 0.0044 (M1 ≥ 4.6×
  each), M2 **+0.0077 [0.0057; 0.0095]**, strict S↔H +0.0210.
  M4 0.9986 vs 0.8828 is not evidence here: partners are copies of
  the same chain, profiles are near-identical by construction.

## Post-hoc diagnostics (not pre-registered, do not change the verdict)

- **Dominance.** Median 87 interface residues per complex, mean 282.
  Top complexes: 1HXS (240 kept chains, 33,600 interface residues),
  5BNP (180, 30,720), 3CJI (180, 27,360), 1ZBA (240, 25,560) —
  together 50.6% of interface residues. Residue-weighted M1/M2 and
  the controls are dominated by these four capsid-like assemblies,
  which the pilot's 400 kDa cap excluded and the replication
  protocol did not. Per-complex unweighted M1: mean +0.0314,
  median +0.0296 (n = 822).
- **Subset ≤8 kept chains** (804 complexes, 18 removed):
  M1 **+0.0309 [0.0258; 0.0355]**, controls perm 0.0039 /
  dwell 0.0049 / Markov 0.0041 (ratios 6.3–7.9×), M2 **+0.0039
  [0.0023; 0.0060]**, M4 excess **+0.0551**, strict S↔H +0.0316.
  Every pre-registered criterion would pass on this subset.
- **Entity-based hetero rule** (pair hetero iff entity id differs;
  the pilot sequence rule counts same-entity copies with different
  missing residues as hetero: 25,936 of 383,751 contacts, 6.8%):
  n = 788, M1 +0.0320, controls 0.0119 / 0.0150 / 0.0107,
  M2 −0.0023. The mega-assembly dominance, not the hetero rule,
  drives the primary failure.

## Limits

- Primary sample is residue-weighted and dominated by 4 assemblies;
  the protocol's missing stoichiometry/mass cap is the main design
  flaw relative to the pilot frame.
- Cluster definition is one choice (30% identity, 80% bidirectional
  coverage); domain-level sharing below coverage can leak. Entity
  prefilter can falsely exclude (conservative direction).
- SASA sensitivity uses isolated-chain relative SASA ≥ 0.25, a
  chosen threshold, 50 points/atom.
- Preferred assembly is the PDBe-flagged author/PISA assembly;
  some may still not be the physiological state.
- Junction base rate is high (81–86%); effects are small in absolute
  terms even where they clear controls.

## Next step, if Charles wants one

Pre-register replication v2 before touching data: same metrics and
criteria, fresh sample disjoint from pilot and from this replication
(cluster-level), with the pilot frame restored (mass ≤ 400 kDa or
≤8 kept chains, fixed in advance), entity-based hetero rule, and
per-complex weighting as a named secondary. Only if v2 passes:
pair predictor (experiment B), then virus-host (G2-3).

---

## Résumé français

Verdict aux critères pré-enregistrés, appliqués exactement :
**frontière négative**. Échantillon disjoint propre, n = 822
assemblages biologiques préférés (cible 600 dépassée, aucun critère
relâché) : M1 +0,0328 [0,0253 ; 0,0412], magnitude répliquée
(pilote +0,0313), mais seulement 2,3 à 3,1× les contrôles
(permutation 0,0115, dwell 0,0146, Markov 0,0105), sous la barre
fixée ≥3× chaque contrôle ; M2 −0,0016, IC incluant 0, non
répliqué dans l'échantillon primaire ; M4 +0,0222, soutien OK.
Sensibilités : SASA réelle M1 +0,0275 ; seuils 20/50 inchangés ;
strate homocomplexes dédiée n = 384, M1 +0,0259 (≥4,6× contrôles),
M2 +0,0077.

Diagnostic post-hoc, à côté du verdict et jamais à sa place :
4 méga-assemblages de 180–240 chaînes (1HXS, 5BNP, 3CJI, 1ZBA),
admis parce que le protocole n'avait ni plafond de masse ni de
stœchiométrie (le pilote avait 400 kDa), portent 50,6 % des
résidus d'interface et gonflent les contrôles. Sur le sous-ensemble
≤8 chaînes gardées (n = 804), tous les critères passeraient :
M1 +0,0309, contrôles ~0,004, M2 +0,0039 IC excluant 0,
M4 +0,0551. Choisi après coup, donc hypothèse pour une
réplication v2 pré-enregistrée avec plafond fixé d'avance, pas une
réplication. Pas de prédicteur de paire tant que v2 n'a pas passé,
selon la règle d'arrêt. Rien publié, posté ni poussé.
