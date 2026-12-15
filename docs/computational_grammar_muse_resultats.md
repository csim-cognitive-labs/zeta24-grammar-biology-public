# ZETA24 Computational Grammar — Muse complementary results (2026-12-15)

Namespace: Muse only (`computational_grammar_muse_*`,
`lean/ComputationalGrammarClaude.lean`, namespace
`ComputationalGrammarClaude`). ChatGPT's CG01 / `Grammar.lean` untouched.
Nothing published, posted, or sent to video/Flow.

## Verdict first, by level

1. **Statistical regularities** — documented previously (junction 0.292,
   two-entity M1/M2/M4 replicated v2).
2. **Computational representation** — supported predictively: message
   passing over the intra-chain contact graph adds real out-of-sample
   signal for interface residues (below), and the Lean core proves the
   representation conditions/limits. This is representation, not mechanism.
3. **Equivalence to a specific neural architecture** — proved only under
   explicit factorisation conditions (aggregation → update → readout,
   Gilmer et al. 2017 form; Lean CG006/CG007 in Muse namespace).
   Unconditional equivalence is false: constant activation merges states,
   composition does not commute (CG010).
4. **Biological mechanism realising that architecture** — **not
   established**. No temporal or interventional data here. Sequence order
   ≠ propagation order; a protein does not consult its DNA each step;
   parameters are constrained by sequence/genome and context.

## Biological experiment CG-H4 (pre-registered criterion)

Capped two-entity v2 assemblies, 627 assemblies, 164,675 residues
(interface 69,274; per-chain cap 160 residues disclosed, memory limit;
train cap 30,000 balanced), grouped-by-assembly CV 3×5 folds.
Embeddings propagated 2 rounds over **intra-chain** contact graph only
(no inter-chain edges, no interface features, no label leakage).
Predict interface vs exposed non-interface (intra degree ≤2).

| model | AUC |
|---|---|
| composition/local baseline | 0.7033 |
| + grammar transitions | 0.7045 |
| + MPNN message passing | **0.7502** |
| control shuffled edges | 0.7353 |
| control permuted residue identities | 0.7342 |

Gain MPNN over stronger baseline **+0.0456**, assembly-bootstrap 95% CI
[+0.0395, +0.0535]: pre-registered criterion (≥+0.01, CI excludes 0) met.
Honest decomposition: shuffled/permuted controls already reach ~0.735, so
much of the gain is graph/degree smoothing of local composition; the
specific real-graph, real-identity component is ≈ +0.015 over controls.
That specific component is the message-passing signal; the rest must not
be credited to grammar. Logloss 0.603 → 0.576 (controls 0.585).
Script `computational_grammar_muse_experiment.py`, raw
`docs/computational_grammar_muse_results.json`.

Abstract checks: random integer operators non-commute in 99.7% of 2,000
draws (order matters, CG-H3); memoryless update collapses 1,000 histories
to 1 output vs 25 for state-dependent (CG-H2/CG008).

## Pathogenic scrambled message CG-H6 — frontier

Charles's precision: at the junction each structure decodes the incoming
embedding, the message traverses its own matrix/grammar, reaction follows;
a pathogenic defect may scramble the message versus the intact structure.
Tested distinct from the earlier junction-defect negative (AUC 0.491):
distortion = WT vs mutant propagated embedding (2 rounds sequence-graph
aggregation, physicochemical vectors), ClinVar cache subsample 59,684
variants (19,031 pathogenic, 10,929 genes), grouped-by-gene CV, baseline
exact ref→alt + local composition + junction defect + context.

Baseline AUC 0.7882, +distortion 0.7880, gain **−0.0002**
CI [−0.0005, +0.00002]; permuted-position control identical.
**Frontier**: this operationalisation of operator distortion adds nothing
beyond exact amino-acid change and local context. It does not refute
scrambled-message mechanisms in general (no structure, dynamics, or
partner context; sequence-graph propagation only), but the burden is now
on a richer operator (3D contact graph, partner-aware, dynamics) to beat
the same baseline. Script `computational_grammar_muse_clinvar.py`, raw
`docs/computational_grammar_muse_clinvar_results.json`.

## Lean core (Muse namespace, support for CG02 minimal memory)

`lean/ComputationalGrammarClaude.lean`, Lean 4.15.0, compiles, no sorry,
`#print axioms`: no axioms for all checked theorems.
CG001 grammar (state/message/parameters distinct), CG002 operator,
CG003 composition associativity, CG004 invariant preservation,
CG005 matrix representation, CG006 neural layer as grammar operator,
CG007 behavioural equivalence (equivalence relation) + MPNN factorisation
sufficient condition, CG008 memory necessity (memoryless collapse;
state dependence necessary for history separation — direct support for a
CG02 minimal-memory claim, without duplicating ChatGPT CG01),
CG009 reversibility under injectivity, CG010 limits (constant activation
not injective; composition non-commutative, concrete counterexample).

## Literature audit (automata / threshold / computation)

- McCulloch & Pitts (1943), *Bulletin of Mathematical Biophysics* 5,
  115–133: threshold units, discrete time, networks with circles later
  clarified by Kleene as finite automata. Lesson: threshold+recurrence
  already gives automata; claiming novelty requires beating this baseline,
  and memory = state, exactly CG008.
- Bray (1995), *Nature* 376, 307–312, doi:10.1038/376307a0: proteins as
  computational elements, allosteric circuits, amplification/integration/
  storage, neural-net-like protein pathways — with Bray's own caveat that
  diffusion-limited wiring differs from conventional neural networks.
  Supports level 2 plausibility, not level 4 equivalence.
- Gilmer et al. (2017), ICML PMLR 70, arXiv:1704.01212: MPNN factorisation
  message/update/readout; our CG007 condition mirrors it. A model fitting
  MPNN form is a representation theorem, not evidence the cell runs it.
- Ribosome nervous-like circuits (2019, *Int J Mol Sci* 20, 2911):
  analogy explicitly preliminary; persistent vs transient interaction
  networks distinguished — useful warning for interface (persistent) vs
  signalling (transient) messages.

## Next steps

1. Richer operator for CG-H6: 3D intra-chain graph + partner context,
   same baseline/criterion; stop if frontier again.
2. CG02 minimal memory: lower bound on state size from persistence/dwell
   distributions, building on CG008, coordinated with ChatGPT CG01.
3. Temporal data design (level 4): perturbation/response time series where
   propagation order is observed, not inferred from sequence order.
