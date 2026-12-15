# CG01 · Protocol frozen before enumeration
Domain: total deterministic transition tables on n labelled states, k labelled inputs. All starting states are tested. State and input use separate one-hot codes. Output is one-hot next state. No training and no biological data.

H1. A hidden layer of n*k threshold gates suffices for exact execution at every length. Refute on any bit disagreement. Check all edges and every word of length 0 through 4 for (n,k) = (2,2),(3,2),(2,3).
H2. One additive threshold per target always suffices. Refute by a checkerboard in a target indicator. Count exact successes by construction and verify every rejected table has a certificate.
H3. For two inputs, absence of checkerboards is sufficient. Verify constructed weights bit by bit. For general k, test nested row supports by ranking columns by support cardinality. Also enumerate (3,3) on edges.
H4. Agreement of observed labels is enough to merge states. Test all binary observation maps for (3,2). Count right-stable partitions including trivial ones and check projected dynamics. Refute if equal labels can lead to different next labels under the same input.
Report exact counts, no sampling or inference to natural populations. Any disagreement halts the run.
