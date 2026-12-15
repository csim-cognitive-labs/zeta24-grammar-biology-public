# Two-entity grammar — replication v2 results (2026-12-14)

Verdict, under the pre-registered v2 criteria exactly as written
(`two_entities_replication_v2_protocol_en.md`, written before any v2
calculation): **replicated**. On a fresh sample of 627 preferred
biological assemblies, disjoint by id and by 30%-identity cluster
from both the 600-complex pilot and the 822-complex replication v1,
with the cap fixed in advance (≤8 protein chains ≥40 aa and estimated
mass ≤400 kDa): M1 +0.0277 [0.0215; 0.0342], 5.5–9.4× every sequence
control; M2 +0.0041 [0.0026; 0.0057]; M4 excess +0.0650. Every fixed
criterion passes. The v1 post-hoc hypothesis — mega-assemblies drove
the v1 failure — is confirmed on fresh data under a pre-registered
cap; the v1 verdict itself stands as written for its sample frame.

Scope, said plainly: this replicates junction enrichment at
interfaces and weak door-facing-door alignment in ordinary-size
heterocomplexes. It does not by itself establish a pair predictor
(the earlier pair-predictor test was a boundary), a causal claim, or
anything about virus-host entry. Effects are small in absolute terms
(junction base rate ~82–85%).

Script `ppi_two_entities_replication_v2.py`, raw results
`docs/two_entities_replication_v2_results.json`, log
`docs/two_entities_replication_v2_run.log`. Nothing published, posted
or pushed.

## Sample and funnel

Preferred biological assemblies only (PDBe preferred flag, RCSB
assembly mmCIF). X-ray ≤2.5 Å, 2–4 protein entities. Cap: ≤8 chains
≥40 aa and estimated mass ≤400 kDa (110 Da/residue), fixed before
calculation; exceeding either excludes. Reference exclusion set:
pilot chains + v1 kept chains (3,442 unique sequences); MMseqs2
30% identity, 80% bidirectional coverage, at entity prefilter and
again on observed kept chains. Deduplication one complex per sorted
cluster-tuple. Shuffle seed 20261216. Interface ≥30 inter-chain CB
contacts <8 Å, ≥12 interface residues per chain, hetero = different
observed sequences. Definitions identical to pilot and v1.

| Step | n |
|---|---:|
| Eligible X-ray ≤2.5 Å, 2–4 protein entities | 24,706 |
| Pilot (600) and v1 (822) ids excluded, pool | 23,284 |
| Candidates considered (waves of 2,000) | 16,000 |
| Fewer than 2 protein entities ≥40 aa | 6,016 |
| Excluded, entity cluster shared with pilot or v1 | 8,845 |
| Entity-prefilter survivors (final wave set) | 1,139 |
| Assemblies processed (cumulative across waves) | 1,228 |
| Fewer than 2 chains ≥40 in preferred assembly | 229 |
| Cap exceeded, >8 chains | 27 |
| Cap exceeded, mass >400 kDa | 2 |
| No pair ≥20 contacts | 28 |
| No qualifying interface ≥30 / ≥12 per chain | 55 |
| Homo-only interface | 39 |
| Hetero ≥30 records | 848 |
| Excluded at final selection, pilot/v1 cluster | 120 |
| Dropped, cluster-tuple duplicate | 101 |
| **Final sample** | **627** |

Target ≥600 reached, no criterion relaxed. Final sample: 74,911
interface residues, 111,737 exposed non-interface residues, 107,749
inter-chain contacts. Chain counts: 2 chains 405, 3: 49, 4: 126,
5: 3, 6: 29, 8: 15; max estimated mass 341.9 kDa. Composition
interface H 40.9% / S 47.1% / B 12.0%; exposed H 24.0% / S 64.2% /
B 11.8%.

## Primary results vs pilot, v1 and fixed criteria

| Metric | Pilot (600) | V1 (822, no cap) | V2 (627, cap) | Criterion | Pass |
|---|---|---|---|---|---|
| M1 junction interface − exposed | +0.0313 | +0.0328 | **+0.0277 [0.0215; 0.0342]** (84.6% vs 81.9%) | ≥+0.015, CI excl. 0 | yes |
| M1 controls (50 draws) | ~0.003–0.004 | 0.0105–0.0146 | perm 0.0030, dwell 0.0047, Markov 0.0050 | M1 ≥3× each (ratios 9.4 / 5.8 / 5.5) | yes |
| M1 strict S↔H | +0.0395 | +0.0195 | +0.0206 | secondary | — |
| M2 junction-facing-junction | +0.0052 | −0.0016 | **+0.0041 [0.0026; 0.0057]** (double 73.0%, marginals 85.1% / 85.2%) | >0, CI excl. 0 | yes |
| M4 profile excess | +0.038 | +0.0222 | **+0.0650 [0.0565; 0.0733]**, 0.913 vs 0.848, 1,134 pairs | ≥+0.015 supporting | yes |

Control M2 means 0.0008–0.0014, well below observed M2. Per-complex
unweighted secondary: M1 mean +0.0301, median +0.0321 (n=626);
M2 mean +0.0016, median 0.0000 (n=625) — residue-weighted M2 is the
pre-registered endpoint; the unweighted median shows the
door-facing-door effect is concentrated in larger interfaces, not
uniform across complexes. Said separately: M1 replicates robustly;
M2 replicates at the pre-registered residue-weighted endpoint and
is weak per-complex.

## Sensitivities (beside the main numbers, never instead)

- **Real SASA exposed surface** (125,722 exposed residues, junction
  rate 82.0%): M1_SASA **+0.0262 [0.0202; 0.0322]**, strict S↔H
  +0.0329. Same direction and size.
- **Interface threshold 20 contacts** (627 complexes): M1 +0.0274
  [0.0210; 0.0336], M2 +0.0043 [0.0028; 0.0057], M4 excess +0.0634.
- **Interface threshold 50 contacts** (522 complexes): M1 +0.0286
  [0.0214; 0.0353], M2 +0.0036 [0.0020; 0.0053], M4 excess +0.0645.

## Limits

- Sample frame is ordinary-size heterocomplexes by design (cap);
  nothing is claimed about capsid-like mega-assemblies, where v1
  showed the controls inflate and M2 vanishes.
- Cluster definition is one choice (30% identity, 80% bidirectional
  coverage); domain-level sharing below coverage can leak. Entity
  prefilter can falsely exclude (conservative direction).
- Preferred assembly is the PDBe-flagged assembly; some may not be
  the physiological state. Hetero rule is sequence-based, as in
  pilot/v1.
- Junction base rate is high; M1/M2 are small absolute effects even
  where they clear controls by 5–9×.
- M4 profile correlation is supporting only; partner profiles share
  composition-driven structure, random-pair baseline notwithstanding.

## Next step, if Charles wants one

Two-entity junction enrichment and door-facing-door now have a
pre-registered replication in the capped frame. Rational next steps:
pair predictor rebuilt only on capped-frame features with
cluster-grouped validation (previous attempt: boundary, gain +0.008
under threshold), or virus-host with annotated entry receptors and a
composition-standardised M1 criterion (previous attempt: fragile).
Publication decision is Charles's; nothing published here.

---

## Résumé français

Verdict aux critères v2 pré-enregistrés avant tout calcul :
**répliqué**. Échantillon frais n = 627 assemblages biologiques
préférés, disjoint par id et par cluster 30 % du pilote 600 et de la
réplication v1 822, plafond fixé d'avance ≤8 chaînes ≥40 aa et masse
estimée ≤400 kDa (27 exclusions chaînes, 2 masse). M1 +0,0277
[0,0215 ; 0,0342], 5,5 à 9,4× chaque contrôle (permutation 0,0030,
dwell 0,0047, Markov 0,0050) ; M2 porte face à porte +0,0041
[0,0026 ; 0,0057] ; M4 +0,0650. Tous les critères passent.
Sensibilités : SASA réelle M1 +0,0262 ; seuils 20/50 inchangés ;
M1 par complexe moyenne +0,0301 médiane +0,0321, M2 par complexe
médiane 0, effet concentré dans les grandes interfaces. L'hypothèse
post-hoc v1, les méga-assemblages ont fait échouer v1, est confirmée
sur données fraîches ; le verdict v1 reste tel quel pour son cadre.
Portée : enrichissement en jonctions et alignement porte-à-porte
faible dans les hétérocomplexes de taille ordinaire ; ni prédicteur
de paire, ni causal, ni virus-hôte établis par ceci. Rien publié.
