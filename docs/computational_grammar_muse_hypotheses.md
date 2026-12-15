# ZETA24 Computational Grammar — hypotheses and protocol (2026-12-15)

Status at writing: protocol fixed before the biological experiment below;
no result yet. Nothing published, posted, or sent to Flow/video.

## Charles's intuition, formalised carefully

Each functional structure carries an embedding/state `h_i`, parameters
`theta_i` (in biology ultimately constrained by sequence/genome and
context — a protein does **not** consult its DNA at each step), receives a
message `m_i`, transforms it (forward), and transmits a new message to the
next structure. Identity `h_i`, transformation `F_i`, transmitted message
`m_i` are three distinct objects.

Two orders must never be conflated:
1. **Sequence order** — residues along a chain; all our junction results
   (0.292, +0.65/−0.66, two-entity M1/M2/M4) live here.
2. **Propagation order** — information moving in time between structures;
   Charles's intuition lives here. Bridging them is the open problem.

## Falsifiable hypotheses

- **CG-H1 (representation).** A grammar of interacting operators with
  state, parameters and messages is behaviourally equivalent to a
  message-passing neural network **iff** stated conditions hold (finite
  state embedding, aggregation over neighbours, update/message/readout
  factorisation). Falsifier: an operator grammar satisfying the conditions
  with no MPNN representation, or vice versa. Lean CG001–CG010.
- **CG-H2 (memory).** Persistence (optimum ~4, dwell) implies the operator
  update must depend on internal state; a memoryless update provably
  collapses distinct histories. Lean CG008; abstract experiment A2.
- **CG-H3 (order/composition).** Operator composition is non-commutative in
  general: sequence order determines the composed transformation, so
  permuting transitions at constant composition changes output — the
  abstract counterpart of controls collapsing to zero. Lean CG003/CG010;
  abstract experiment A1.
- **CG-H4 (biological message passing, predictive).** On the capped
  two-entity v2 assemblies, residue embeddings propagated by message
  passing over the **intra-chain** contact graph (no inter-chain edges, no
  interface features: no label leakage) predict interface residues better
  than (a) composition/local-window baseline and (b) grammar-transition
  features alone, out of sample grouped by assembly. Pre-registered
  criterion: mean AUC gain of MPNN over the stronger baseline ≥ +0.01
  **and** assembly-bootstrap 95% CI excluding 0; otherwise frontier.
  Controls: degree-preserving shuffled intra-chain edges, and permuted
  residue identities at constant composition; if shuffled edges match real
  edges, the graph/message claim fails even if AUC rises.
- **CG-H5 (limits).** Non-injective activation/update destroys information
  (distinct states merge), so exact reversibility (entry/exit symmetry
  +0.65/−0.66 as exact inverse) cannot hold for arbitrary operators; it is
  an empirical near-symmetry, not a theorem. Lean CG009/CG010.

## Levels of conclusion (never borrow credibility across levels)

1. Statistical regularities in structures — documented (junction results).
2. Computational representation of those regularities — to characterise
   (Lean core + abstract experiments; CG-H4 tests predictive value only).
3. Equivalence to a specific neural architecture — to demonstrate under
   explicit conditions (CG-H1), not assumed.
4. Biological mechanism actually realising that architecture — **not
   established** by anything here; would need temporal/interventional data.

## Bibliography (verified 2026-12-15)

- Bray, D. (1995). Protein molecules as computational elements in living
  cells. *Nature* 376(6538), 307–312. doi:10.1038/376307a0.
  Proteins integrating inputs and producing outputs; neural-net-like
  properties of protein pathways suggested, exact equivalence not claimed.
- Gilmer, J., Schoenholz, S. S., Riley, P. F., Vinyals, O., Dahl, G. E.
  (2017). Neural Message Passing for Quantum Chemistry. *ICML 2017*,
  PMLR 70; arXiv:1704.01212. MPNN = message, update, readout factorisation
  over a graph; our CG-H1 conditions mirror this factorisation.

## Charles precision (2026-12-15): encode/decode at the junction

Messages pass between entities at the junction; each structure decodes the
incoming embedding, the message traverses its own matrix/grammar, and the
reaction/activation/response follows the transformation. A pathogenic
structure may carry defects that scramble/transform the message, giving an
unexpected output versus the intact structure.

- **CG-H6 (operator defect, distinct from junction defect).** Pathogenic
  ClinVar missense variants distort the internal transformation operator /
  propagated embedding more than benign variants matched on exact ref→alt
  amino-acid change, gene context and local composition — even though the
  earlier junction-defect test was negative (AUC 0.491 among state changes).
  Operationalisation fixed before calculation: node embedding = amino-acid
  physicochemical vector; message propagation = two rounds of mean
  aggregation along the sequence graph; distortion = L2 distance between
  WT and mutant propagated embeddings at the mutated residue and its
  ±3 neighbours, plus transition-profile change in ±7 window.
  Criterion: grouped-by-gene CV AUC gain ≥ +0.01 over baseline
  (ref→alt identity + local composition + junction defect |ΔT| + context)
  with gene-bootstrap CI excluding 0; otherwise frontier. Controls:
  distortion computed at a permuted position in the same protein with the
  same ref→alt change must not show the gain.
