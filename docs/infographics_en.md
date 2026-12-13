# Infographic specifications (English) — Zeta24 Grammar Biology

Audited numbers only. Three quantities are kept distinct in every panel:
entry change at S→H, exit change at H→S, and the combined junction metric
(entry minus exit). Trajectory birth/rupture for S→H→S is a fourth, separate
quantity. Never display the combined metric as an entry value.

Reference numbers:

| Quantity | Pilot (249 proteins, 98,926 residues) | Replication (1,991 proteins, 796,413 residues) |
| --- | --- | --- |
| Entry change S→H | +0.106 | +0.091 |
| Exit change H→S | −0.217 | −0.201 |
| Combined junction metric | 0.323 | 0.292 |
| Trajectory birth / rupture (S→H→S) | +0.71 / −0.72 | +0.65 / −0.66 (115,738 trajectories) |
| Controls (permutation, run shuffle, Markov) | ≈ 0 | ≈ 0 |
| AUC high interaction degree, composition → combined | 0.674 → 0.688 | 0.694 → 0.701 |
| AUC low AlphaFold confidence (pLDDT < 50) | no gain | 0.762 → 0.761, no gain |
| Genes: junctions / AUC composition → combined | — | 144,253 junctions / 0.722 → 0.726, preliminary |

---

## Infographic 1 — The approach: do not classify the object, follow what moves

**Title:** Do Not Classify the Object — Follow What Moves: The Dynamics of
Transitions (Zeta24)

**Main message:** The protein, the gene and the residue are already known. The
structure is carried by transitions between regimes and by the junctions where
interaction is decided.

**Layout:** four panels, one horizontal sequence strip running across the top,
simplifying from amino acids to three coloured states. Palette: deep blue
(surface S), green (hydrophobic H), red/orange (breaker B and junctions).

**Panel 1 — The paradigm shift.** Left: classical inventory (protein with
classification labels). Right: trajectory along the sequence, junctions lit.
Figure: 11.4 million transitions analysed over the human proteome.
Caption: "Classifying the protein teaches nothing new: it is already
catalogued. The key is in the transition rules along the sequence."

**Panel 2 — From Zeta24 to biology.** A strip of primes (2, 3, 5, 7, 11…) whose
gaps light up as the numbers fade, morphing into a biological sequence; the
shared prime becomes the junction.
Caption: "In Zeta24, structure lives in the gaps and transitions between
primes. In proteins, it lives in transitions between physical regimes."

**Panel 3 — Simplify to reveal.** Funnel: 20 amino acids → 3 states
(H hydrophobic, S surface, B breaker = glycine, proline). Contact definition:
Cβ < 8 Å, sequence separation ≥ 12.
Caption: "Patterns first, then families of patterns, then meta-patterns:
the grammar is built bottom-up from movements."

**Panel 4 — Everything is decided at the junction.** Zoom on an S→H junction;
contact arcs deploy toward distant residues as the boundary is crossed.
Caption: "The junction is not a passive border: it is where interaction is
born — and, on exit, where it is ruptured."

---

## Infographic 2 — The dominant trajectory: birth, persistence, rupture

**Title:** The Hydrophobic Dive: Birth, Persistence and Rupture of Interaction

**Main message:** The S→H→S trajectory shows a near-symmetric birth/rupture at
entry and exit of the hydrophobic core, amplified by persistence up to an
optimum dwell of 4.

**Layout:** left-to-right flow, blue (S) → green (H) → blue (S), with an orange
contact-degree curve above the sequence strip.

**Panel 1 — Entry junction: birth.** Sequence crossing S→H, upward arrow.
Exact figures: entry change **+0.106** (pilot), **+0.091** (replication,
140,166 junctions, interaction birth at 30.9% of junctions). Trajectory birth
**+0.71** pilot, **+0.65** replication.
Caption: "As soon as the chain crosses into the hydrophobic core, interaction
is born at the junction."

**Panel 2 — Persistence and the optimum at 4.** Bar chart of mean degree by
H-run length, replication: 1 → 2.53, 2 → 2.80, 3 → 3.26, **4 → 3.84**,
5+ → 3.32. Dashed declining line: surface-run negative control.
Caption: "Persistence builds interaction up to an optimum dwell of 4; a long
surface dwell builds nothing."

**Panel 3 — Exit junction: rupture.** Sequence crossing H→S, downward arrow.
Exact figures: exit change **−0.217** (pilot), **−0.201** (replication,
140,643 junctions). Trajectory rupture **−0.72** pilot, **−0.66** replication,
over 115,738 S→H→S trajectories.
Caption: "On exit, contacts rupture almost exactly by what entry granted:
+0.65 / −0.66 in the replication."

**Panel 4 — Combined metric and meta-patterns.** Balance graphic.
Exact figures: combined junction metric **0.323** pilot (95% CI
[0.293, 0.357]), **0.292** replication (95% CI [0.280, 0.304]) — labelled
explicitly as entry minus exit, not as an entry value. B→H→B trajectory: mean
degree 1.95, birth +0.23 — framed by breakers, interaction never takes off.
Caption: "The complete shape of the trajectory carries its own information."

---

## Infographic 3 — Validation, controls, and the protein/gene boundary

**Title:** What the Dynamics Explains — and What It Does Not

**Main message:** The protein signal survives strict controls and independent
replication; the gene signal is preliminary and dominated by composition.
Honest limits are part of the result.

**Layout:** three columns (controls, prediction, gene boundary) plus a Lean
banner at the bottom.

**Panel 1 — The controls crash-test.** Three gauges collapsing to zero:
permutation at constant composition ≈ 0, run-length shuffle ≈ 0, first-order
Markov shuffle ≈ 0, against observed combined metric 0.323 pilot / 0.292
replication. Bootstrap by protein, split-half 0.322 / 0.324.
Caption: "Destroy the order, keep the composition: the signal disappears.
Order, not ingredients, carries the effect."

**Panel 2 — Targeted prediction.** AUC bars, replication: high interaction
degree, composition **0.694** → combined **0.701** (modest, replicated gain);
low AlphaFold confidence, **0.762 → 0.761** (no gain).
Caption: "Dynamics speaks about interactions, not about the model's
confidence. Not a competitor to AlphaFold."

**Panel 3 — The gene boundary.** Splice junction diagram, GC bar.
Exact figures: **144,253** exon/intron junctions (chromosomes 17, 19, 21, 22,
X); GC regime change 0.093 vs 0.0875 control, 0.072–0.080 under permutation;
local GC 0.533 at junctions vs 0.434 at controls; AUC composition **0.722** →
combined **0.726** (+0.004 only).
Caption: "At gene junctions the regime change is real but composition
dominates: preliminary, not a validated extension."

**Panel 4 — Lean 4: what is proved vs what is measured.** Certification badge,
telescoping balance Σ(Δ).
Exact figures: `JunctionDynamics.lean` and `GeneJunction.lean`, Lean 4.15.0,
compiled with no errors and no `sorry`.
Caption: "Lean proves the identities and the coherence of the definitions.
The biology remains measured, not proved. No general grammar of life is
claimed."
