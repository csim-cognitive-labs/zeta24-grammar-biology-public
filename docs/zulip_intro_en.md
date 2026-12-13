Hi everyone, I'm Charles Similia, a computer scientist (Microsoft, SAP, then
12 years at TCS France working on AI/LLMs), not a mathematician by training.
For the past year I've been formalising in Lean a transition-based approach
to prime gaps (Zeta24), and I recently transposed the method to biology:
instead of classifying the object, which is already known, I study the
dynamics of movements and interactions along the sequence — transition
patterns, families of patterns, junctions, and birth/persistence/rupture
trajectories.

On proteins (AlphaFold contacts), the dominant S→H→S trajectory shows a
birth/rupture symmetry (+0.71/−0.72 in a 249-protein pilot, +0.65/−0.66 in
an independent replication on 1,991 proteins), with permutation controls
collapsing to ≈0. The junction identities are formalised in Lean 4
(JunctionDynamics.lean, compiled, no sorry) — Lean proves the identities,
the biology is measured, not proved. Gene splice junctions look preliminary
and composition-dominated, and I say so in the write-up.

Public repo: https://github.com/csim-cognitive-labs/zeta24-grammar-biology-public
I'm looking for critical review, replication, and advice on formalising this
properly — and, longer term, a mentor. Happy to be told where it's wrong.
