Hi everyone, I'm Charles Similia, a computer scientist (Microsoft, SAP, then
12 years at TCS France on AI/LLMs), not a mathematician by training. I'd like
critical feedback on a Lean 4 formalisation I've been building, Zeta24:
instead of classifying the primes, which are already known, it studies the
dynamics of transitions between them — gaps, residue-class transitions
modulo 6, and the junction where two consecutive gaps meet at a shared prime.

To be clear upfront: **this does not prove RH.** The terminal theorem is
conditional on a hypothesis (`ExpectedFrequencyRises`) that the formalisation
itself proves equivalent to RH. What is unconditional and compiled (no
`sorry` in the main sources, standard axioms only): a weighted orientation
identity for 1→5 / 5→1 transitions mod 6, a total-variation bound, a dwell
decomposition, compiled equivalences for gap words and "Towers" (zero word =
mirror word iff β = 1/2 in the relevant parametrisation), and an exact
identity for the chord defect at the shared prime as a weighted tent sum.
The open piece is an arithmetic constraint at the shared prime, Q475; the
obligations derived so far are also satisfied by the off-line pair, so
nothing yet excludes β ≠ 1/2.

Repo: https://github.com/csim-cognitive-labs/zeta24-lean-public

I'm looking for: (1) review of the formalisation — definitions, statement
strength, anything assumed stronger than it reads; (2) judgement on Q475 and
on whether the tent-weighted defect identity can connect to the explicit
formula; (3) advice on turning the clean parts into a short note, and where
an independent researcher should send it. Happy to be told where it's wrong.
