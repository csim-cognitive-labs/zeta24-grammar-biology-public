# What Is Decided at the Junction: A Grammar of Transitions for Protein Interactions

*Charles Similia — Zeta24 / Grammar Biology, December 2026*

## Abstract

We do not classify the protein; it is already known. We study the dynamics of
movement along its sequence — transitions between hydrophobic, surface and
breaker states — and their relation to interactions between objects, namely the
spatial contacts in AlphaFold structures. In a pilot sample of 249 proteins and
98,926 residues, the combined junction metric is **0.323**. In an independent
replication on 1,991 disjoint proteins and 796,413 residues, it is **0.292**.
Three controls — permutation at constant composition, run-length shuffle and
first-order Markov shuffle — give approximately 0 at both scales. The dominant
trajectory S→H→S shows a near-symmetric birth and rupture of interaction:
**+0.71 / −0.72** in the pilot and **+0.65 / −0.66** in the replication, over
115,738 S→H→S trajectories. Transition dynamics improves prediction of
interaction degree beyond composition alone (AUC **0.701 vs 0.694** in the
replication), but gives no gain for AlphaFold confidence. A preliminary gene
study over 144,253 exon/intron junctions finds a regime change at the junction,
but the signal is dominated by GC composition (AUC **0.726 vs 0.722**). The
identities of the formalism are formalised in Lean 4 and compile with no
`sorry`; Lean proves the identities, not the biology. We claim neither the
discovery of a general grammar of sequences nor a competitor to AlphaFold. We
present the method, the audited numbers, the limits, and a call for critical
replication.

## 1. Introduction

That biological sequences have a grammar is known: hidden Markov models,
protein language models and the syntax of regulatory motifs are established
fields. Our starting point is different. It comes from Zeta24, a formalisation
project around the Riemann hypothesis, where the objects — the primes — are
known, and the structure is carried by the gaps between them, their transitions,
and a privileged meeting point, the prime shared between two consecutive gaps.

Transposed to proteins, the question becomes: the objects are the residues,
already known; the movements are the state transitions along the chain; the
interactions are the contacts that folding creates between objects far apart in
the sequence. How does the dynamics of movement produce the interaction graph?
And is there an analogue of the shared prime — a place where the interaction is
decided?

The framing matters. This is not a classification of the protein, the gene or
the residue. It is a study of the dynamics of movements and interactions
between known objects: first classify transitions into patterns, then patterns
into families, then analyse transitions between patterns and families and detect
repetitions at each level.

## 2. Method

### 2.1 States, patterns, families, meta-patterns

Each residue is reduced to one state: **H** hydrophobic, **S** surface (polar or
charged), **B** breaker (glycine, proline). We first classify transition
patterns (words of length 3 to 5 over the human proteome, 11.4 million
transitions), then families of patterns, then meta-patterns as triples of runs,
and repetitions.

### 2.2 Interaction degree and junction metrics

For each residue we measure its interaction degree: the number of spatial
contacts with Cβ atoms closer than 8 Å at sequence separation at least 12, in
AlphaFold structures. We then measure the change in degree at each regime
junction, and complete trajectories: birth on entry into an H run, persistence
during the dwell, rupture on exit.

Three quantities must not be conflated:

- the **entry change** at S→H junctions;
- the **exit change** at H→S junctions;
- the **combined junction metric**, defined as entry change minus exit change.

Separately, the **trajectory birth/rupture** values describe the dominant
S→H→S trajectory as a whole. They are different quantities from the junction
metric and are reported under their own names throughout.

### 2.3 Controls

Validation uses permutation at constant composition, shuffle at constant run
lengths, first-order Markov shuffle, bootstrap by protein (the independent
unit, not the residue), split-half replication, and a negative control on
surface runs. The junction metric was pre-registered before the controls were
run.

## 3. Results: proteins

### 3.1 The junction decides

Entering state H gives birth to interaction; leaving it ruptures it. In the
pilot (249 proteins, 98,926 residues):

- entry change S→H: **+0.106** (B→H: +0.176);
- exit change H→S: **−0.217**;
- combined junction metric: **0.323**, bootstrap-by-protein 95% CI
  [0.293, 0.357]; split halves give 0.322 and 0.324.

In the independent replication (1,991 disjoint proteins, 796,413 residues):

- entry change S→H: **+0.091** over 140,166 junctions, with interaction birth
  at 30.9% of junctions;
- exit change H→S: **−0.201** over 140,643 junctions;
- combined junction metric: **0.292**, bootstrap-by-protein 95% CI
  [0.280, 0.304].

All three controls give approximately 0, in the pilot and at large scale. The
effect is therefore not explained by composition, by dwell lengths, or by
first-order Markov transition statistics.

### 3.2 The dominant trajectory is symmetric

The S→H→S trajectory, present in all 249 pilot proteins, has birth **+0.71**
and rupture **−0.72** in the pilot, and birth **+0.65** and rupture **−0.66**
in the replication, over 115,738 S→H→S trajectories. Framed by breakers,
B→H→B, the trajectory does not take off: mean degree 1.95 in the replication,
birth +0.23.

### 3.3 Persistence amplifies, then saturates

Mean interaction degree by H-run length in the replication: length 1 → 2.53,
2 → 2.80, 3 → 3.26, **4 → 3.84**, 5+ → 3.32. The persistence optimum at run
length 4 replicates. The negative control goes the other way: the degree of
surface runs decreases with length.

### 3.4 Dynamics speaks about interactions, not model confidence

Predicting a high interaction degree in the replication: composition alone AUC
**0.694**, dynamics alone 0.624, combined **0.701** — a modest but replicated
gain beyond composition. Predicting low AlphaFold confidence (pLDDT < 50):
composition 0.762, combined 0.761 — **no gain**. This is consistent with the
framing: we study movements and their interactions, not the object and not the
model.

## 4. Results: genes (preliminary)

The same grid was applied to exon/intron junctions on chromosomes 17, 19, 21,
22 and X (GENCODE protein-coding annotations): **144,253 junctions** and as
many control positions. The absolute GC regime change at the junction is 0.093
against 0.0875 at controls, and 0.072–0.080 under permutation at constant
composition; bootstrap by gene (4,192 genes) gives a positive gap, 95% CI
[0.0045, 0.0059]. The junction is a place of regime change above permutation.

But prediction is dominated by composition. Distinguishing true junctions from
controls, validated by chromosome: composition alone AUC **0.722**, dynamics
alone 0.560, combined **0.726** — a gain of only +0.004. Local GC content is
0.533 at junctions against 0.434 at controls, and heterogeneity across
chromosomes is real (chromosomes 21 and 22 strong, 19 negative, 17 near zero).
With coarse GC/AT states, gene dynamics adds very little beyond composition,
unlike proteins. This result is **preliminary** and should not be published as
a validated extension; the protein result is the strong one.

## 5. Formalisation in Lean

Two Lean 4 files, `JunctionDynamics.lean` (proteins) and `GeneJunction.lean`
(genes), compile with no errors and no `sorry` (Lean 4.15.0). They formalise
orientation of transitions, birth and rupture of regime, the telescoping
identity along a trajectory, cancellation of birth and rupture when the level
returns to its starting value, alternating balance, and the junction defect
bounded by the dwells. Lean proves the coherence of the definitions and
identities under stated assumptions. It does not prove the empirical laws; the
biology is measured, not proved.

## 6. Limits

Structures are predicted, not experimental, for the most part. States are
coarse, with three families. The effect is statistical, not a theorem: biology
is not arithmetic. The independent replication is done; what remains is
comparison with experimental PDB structures, exon-inclusion prediction for
genes, and stratification by protein family. We claim neither the discovery of
a grammar of sequences nor a predictive tool competing with AlphaFold. The
proposed contribution is a formalism — weighted transitions, junctions, local
defect, birth/persistence/rupture trajectories — validated by controls, plus
its Lean formalisation.

## 7. Call to the community

We are looking for three things. First, critical replication: the protocol and
code are open to review, and a clean negative result interests us as much as a
confirmation. Second, biologists' views on the proposed extensions — splice
junctions, enhancer syntax, junction mutations and pathogenicity — and on the
controls that are still missing. Third, formalisers' views: the balance and
trajectory identities deserve to be stated cleanly, as the grammar of primes
was in Zeta24, separating what is proved from what is measured.

What is decided at the junction, in numbers as in proteins, deserves a close
look.

*Charles Similia — Zeta24 / Grammar Biology, December 2026.*
