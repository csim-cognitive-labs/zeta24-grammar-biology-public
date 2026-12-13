# The Grammar of Biological Junctions: Understanding the Dynamics of Movement and Interaction

*A pedagogical guide for the educated non-specialist reader*

## Introduction: from the object to the movement

Imagine observing a city. The classical approach draws up an inventory of its
buildings: a bakery here, an office block there, a station further on. Useful,
but it says nothing about the life of the city — the flows of people, the rush
hours, the junctions where everything is decided. Molecular biology has long
proceeded by inventory: cataloguing genes, classifying proteins into families,
labelling every molecule. Those objects are now largely catalogued; classifying
them again teaches little.

Grammar Biology proposes the reverse view: do not classify the known object;
follow the dynamics of movements and interactions along the sequence. A protein
is a chain of residues; travelling along it, one crosses different regimes —
zones that flee water, zones exposed at the surface, breaking points. The
question becomes: what happens at the boundaries between these regimes, at the
junctions? That, the data suggest, is where most of the interaction is decided.

## Where the idea comes from: a detour through the primes

The intuition comes from Zeta24, an arithmetic project on the prime numbers.
Rather than studying each prime in isolation, it looks at the gaps between
consecutive primes and the transitions between gap regimes: the structure seems
to be read in the passages, not in the elements. A privileged point, the prime
shared between two consecutive gaps, is where the regime changes. Transposed to
biology: the structure of a protein is read in the transitions between physical
regimes along its sequence, and the shared prime becomes the biological
junction.

## The method in four moves

**First move: simplify.** The twenty amino acids are reduced to three states:
**H** hydrophobic (residues that flee water and fold into the protein core),
**S** surface (polar or charged residues, exposed to solvent), **B** breaker
(glycine and proline, which break helices and sheets). A protein becomes a
sentence written in a three-letter alphabet: S S H H H S B S…

**Second move: classify transitions, not objects.** Transition patterns (words
of length 3 to 5) are classified first, then grouped into families of patterns,
then meta-patterns — triples of runs — and repetitions are analysed. The
grammar is built bottom-up from movements.

**Third move: measure at the junction.** Each residue has an interaction
degree: its number of spatial contacts with residues far away in the sequence
but close in space (Cβ closer than 8 Å, sequence separation at least 12, in
AlphaFold structures). We measure how this degree changes when a junction is
crossed, and follow complete trajectories: birth on entry into the hydrophobic
core, persistence during the dwell, rupture on exit.

**Fourth move: control.** Shuffle the sequences while keeping exactly the same
composition — same proportions of H, S and B, order destroyed — and check
whether the phenomenon survives. Also shuffle at constant run lengths, and
generate first-order Markov sequences. If the signal disappears under these
controls, it was the order of transitions that mattered, not the recipe.

## Worked example 1: the hydrophobic dive (proteins)

Follow a chain that goes from the surface into the hydrophobic core and back:
the dominant trajectory S→H→S.

- **Entry junction S→H.** The mean degree change at entry junctions is
  **+0.106** in the pilot (249 proteins) and **+0.091** in the replication
  (1,991 proteins). Interaction begins to be born at the junction.
- **Persistence.** During the dwell in H, contacts accumulate up to an optimum
  at **4 consecutive hydrophobic residues** (mean degree 3.84 in the
  replication), then decline slightly.
- **Exit junction H→S.** The mean degree change at exit is **−0.217** in the
  pilot and **−0.201** in the replication.
- **Combined junction metric** (entry change minus exit change): **0.323** in
  the pilot, **0.292** in the replication. This combined value is not itself an
  entry or exit value; keep the three quantities distinct.
- **Trajectory birth/rupture.** For the complete S→H→S trajectory, birth is
  **+0.71** and rupture **−0.72** in the pilot, and **+0.65 / −0.66** in the
  replication over 115,738 trajectories: a near-perfect symmetry. The junction
  grants, then takes back.

By contrast, a long surface dwell builds nothing: the degree of surface runs
decreases with length. And a trajectory framed by breakers, B→H→B, never takes
off (mean degree 1.95 in the replication). The complete shape of the journey —
the meta-pattern — matters as much as the isolated steps.

Prediction tells the same story with honest modesty: adding transition
dynamics to composition improves prediction of high interaction degree from AUC
**0.694 to 0.701** in the replication, and gives **no gain** for predicting low
AlphaFold confidence. The dynamics describes physical organisation, not the
algorithm's uncertainty.

## Worked example 2: gene junctions, and a boundary of the method

The same grid was tried on DNA, at the splice junctions where exons meet
introns: **144,253 junctions** on chromosomes 17, 19, 21, 22 and X. There is a
measurable regime change at the junction, above permutation controls. But here
almost everything is explained by composition: local GC content is 0.533 at
junctions against 0.434 at controls, and adding dynamics to composition moves
prediction only from AUC **0.722 to 0.726**. The lesson is double: the method
can also say where it is almost useless, and the boundary between proteins
(where order counts) and genes (where composition dominates) is itself a
result. The gene result is preliminary, not a validated extension.

## Glossary

- **Transition** — passage from one state to another along the sequence, for
  example S→H. The elementary movement the method studies, instead of the
  object.
- **Junction** — the exact point where a transition occurs, between two
  consecutive residues of different states. Where the change in interaction is
  measured.
- **Pattern / family / meta-pattern** — a recurrent local word of states; a
  group of patterns of similar shape; a triple of runs describing a complete
  trajectory shape, such as S→H→S.
- **Dwell** — the length of a stay in one state, for example four consecutive H
  residues. Hydrophobic persistence has an optimum at dwell 4.
- **Local defect** — a quantitative measure of regime change at a junction,
  weighted by the dwell of the shorter of the two segments meeting there.
- **Birth** — the gain in interaction measured on entry into the hydrophobic
  regime, either at entry junctions (+0.106 pilot, +0.091 replication) or for
  the complete S→H→S trajectory (+0.71 pilot, +0.65 replication). Say which
  one you mean.
- **Rupture** — the loss of interaction on exit (−0.217 / −0.201 at exit
  junctions; −0.72 / −0.66 for the complete trajectory). Not to be confused
  with state B, the "breaker" state (glycine, proline).
- **Combined junction metric** — entry change minus exit change: 0.323 pilot,
  0.292 replication. Never report it as an entry value.
- **Permutation control** — shuffle the sequence while preserving its exact
  composition. If the phenomenon disappears (here it falls to ≈ 0), it depended
  on order, not ingredients.

## Misreadings to avoid

1. **"They discovered the grammar of life."** No. A measurable, replicated,
   controlled regularity in proteins has been documented. "Grammar" names a
   reading grid, not a demonstrated universal law.
2. **Taking the method for a competitor to AlphaFold.** AlphaFold predicts
   structures; here its structures are the observation ground for measuring
   contacts. Dynamics gives no gain on AlphaFold confidence: it describes
   physical organisation, not the algorithm's limits.
3. **Confusing the combined metric with entry birth.** 0.323 and 0.292 are
   combined junction metrics. Entry changes are +0.106 and +0.091; trajectory
   births are +0.71 and +0.65. Conflating them is the classic audit failure.
4. **Confusing correlation at the junction with a causal mechanism.** The
   change is measured at the junction; that does not prove the junction causes
   it mechanically. Other physical explanations remain possible and must be
   tested.
5. **Reading the gene results as a validated extension.** They are preliminary,
   limited to five chromosomes, and dominated by GC composition. The
   protein/gene boundary is part of the result.
6. **Over-reading the Lean proof.** The Lean 4 files compile with no errors and
   no `sorry`, and prove that the definitions and identities are coherent. They
   do not prove that nature obeys these equations. What is proved and what is
   measured are two different things.
7. **Forgetting that three states are a choice.** Other state partitions are
   possible; robustness to that choice is among the tests still to run.

## Conclusion

Classifying objects built molecular biology; following their movements may
extend it. Reducing the sequence to three regimes and measuring what changes at
the junctions reveals a simple symmetry: interaction is born on entry into the
hydrophobic core and ruptured on exit, and the order of transitions carries
information that composition alone does not. It is a bounded, controlled,
replicated result — and precisely for that reason, it deserves to be
criticised, replicated again, and extended with caution.
