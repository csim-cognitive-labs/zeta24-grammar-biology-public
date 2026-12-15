# Computational Grammar · CG01
15 December 2026 · Abstract finite transducers · Lean 4.19.0 + Std

**Result.** An onto observation of a deterministic state machine admits an exact recurrent implementation with one additive integer threshold per observed target iff observations are transition-stable and, for each target, the input columns have nested supports. See CG.observedNetwork. The word quantifier includes the empty word and arbitrary finite lengths. This is a representability theorem, with no claim of novelty or biological identity.

Run `bash verify.sh` with Lean 4.19.0, Lake, Python 3.9+, Bash and GNU coreutils. No Mathlib or Python packages required. The script builds, rejects warnings and proof escapes in Grammar.lean, checks each theorem's printed axioms against the standard allowlist, and reproduces both JSON files. The protocol hash checks content integrity, not an external timestamp. See Bilan_CG01.md for the French report and limitations.
