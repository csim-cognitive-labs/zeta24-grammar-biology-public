# Zeta24 Grammar Biology — public

**What is decided at the junction.** We do not classify the protein, it is
already known. We study the dynamics of movements along its sequence —
transitions between hydrophobic, surface and breaker states — and their
relations with interactions between objects, the spatial contacts predicted
by AlphaFold.

This public repository shares the validated part of the work for critical
review. A private repository holds ongoing experiments.

Preprint: https://doi.org/10.5281/zenodo.25146113

## Main results (proteins)

- Pilot: 249 proteins, 98,926 residues. Dominant trajectory S→H→S:
  birth of interaction at entry +0.71, rupture at exit −0.72.
- Independent replication: 1,991 disjoint proteins, 796,413 residues.
  Junction metric 0.292 (pilot 0.323); S→H→S birth +0.65 / rupture −0.66
  over 115,738 trajectories; persistence optimum at run length 4.
- Controls (permutation at constant composition, run-length shuffle,
  Markov shuffle) give ≈ 0 at both scales.
- Dynamics improves prediction of interaction degree beyond composition
  (AUC 0.701 vs 0.694 in replication), but not AlphaFold confidence.

## Genes (preliminary)

Chromosomes 17, 19, 21, 22, X: 144,253 exon/intron junctions. The junction
is a place of regime change above permutation controls, but with coarse
GC/AT states the dynamics adds little beyond composition (AUC 0.726 vs
0.722). Reported honestly; not yet a strong predictive gain.

## Contents

**English is the primary language of this repository.** French versions are
kept as secondary material.

- `docs/article_en.md` — detailed publishable article (English, primary)
- `docs/pedagogical_en.md` — pedagogical explanation (English)
- `docs/infographics_en.md` — infographic specifications (English)
- `docs/notebooklm/blog_en.md` — blog article (English)
- French secondary: `docs/article_communaute.md`,
  `docs/notebooklm/article_fr_brut.md`, `docs/notebooklm/pedagogique_fr.md`

- `docs/article_communaute.md` — community article (French)
- `docs/texte_court.md` — short announcement text
- `docs/hypotheses.md`, `docs/genes_hypotheses.md` — falsifiable hypotheses
- `docs/experiences.md` — experiment variants
- `docs/replication_A_resultats.md`, `docs/genes_rapport_matin.md` — results
- `lean/JunctionDynamics.lean`, `lean/GeneJunction.lean` — formal identities,
  compiled with Lean 4.15.0, no sorry. Lean proves the identities; the
  biology is measured, not proved.
- Python scripts for pilots, replication, controls, trajectories, genes.

## Limits

Predicted structures, coarse three-family states, statistical effects.
We claim neither the discovery of a sequence grammar nor a competitor to
AlphaFold. The proposed contribution is a formalism — weighted transitions,
junctions, local defect, birth/persistence/rupture trajectories — validated
by controls, plus its Lean formalization.

Critical replication is welcome, including negative results.

*Charles Similia — Zeta24 / Grammar Biology, December 2026.*

## Evidence registry and two-entity replication (2026-12-15)

- `docs/evidence_registry_en.md` — claim-by-claim status: replicated,
  preliminary, boundary or open, with report links.
- Two entities, pre-registered replication v2: 627 fresh capped biological
  assemblies, junction enrichment M1 +0.0277 vs controls 5.5-9.4x lower,
  door-to-door M2 +0.0041, partner profiles M4 +0.0650. Ordinary-sized
  heterocomplexes only; pair predictor, causal and virus-host claims not
  established.
- Break point titration: no threshold or ceiling, near-linear erosion.
- Genes PSI: global exon inclusion R2 +0.0236, preliminary, no tissue
  specificity.
