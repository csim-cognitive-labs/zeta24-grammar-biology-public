# A Grammar of Prime Transitions, Formalised in Lean 4

## What is proved, what is conditional, and what remains open in the Zeta24 project

*Charles Similia — independent researcher. December 2026.*
*Public repository: https://github.com/csim-cognitive-labs/zeta24-lean-public*

## Abstract

We do not classify the primes; they are already known. The Zeta24 project
studies the dynamics of movements between primes: the gaps between
consecutive primes, the transitions between residue classes, and the
junctions where one gap meets the next at a shared prime. This article
describes a Lean 4 formalisation of that transition grammar. It proves, with
no `sorry` in the main sources and only the standard axioms, a weighted
orientation identity for prime transitions modulo 6, a total-variation bound,
a dwell decomposition, a family of compiled equivalences for gap words and
"Towers", and an exact local identity for the chord defect at a shared prime,
expressed as a weighted tent sum. It does **not** prove the Riemann
hypothesis. The terminal theorem of the project is conditional on a
hypothesis, `ExpectedFrequencyRises`, which the formalisation itself proves
equivalent to RH. One arithmetic constraint at the shared prime, called Q475,
remains open. We state plainly what is unconditional, what is conditional,
and what is missing, and we invite critical review of the formalisation.

## 1. The point of view: transitions, not objects

Most elementary descriptions of the primes list the objects themselves.
Zeta24 takes the opposite view. The objects — the primes — are known. What
carries structure is the movement from one prime to the next: the gap, its
size, its residue class, and above all the junction where two consecutive
gaps meet at a shared prime. The method is to classify transitions first,
group them into patterns and families of patterns, then study transitions
between patterns and their repetitions. The same transition grammar has since
been transposed to biological sequences, where junctions between regimes
turned out to be measurable places of decision; the arithmetic origin is
documented here.

Two warnings belong at the front. First, transitions between residue classes
of consecutive primes are a studied subject — Lemke Oliver and Soundararajan
showed striking biases there — and this project does not claim to discover
them. Second, nothing in this formalisation is a proof of the Riemann
hypothesis, and the repository README says so explicitly. The contribution
claimed is narrower: a precise, machine-checked grammar of prime transitions,
exact local identities at the shared prime, compiled equivalences that locate
exactly where the difficulty sits, and an honest map of the remaining gap.

## 2. The modulo-6 grammar

Every prime larger than 3 is congruent to 1 or 5 modulo 6. A sequence of
primes therefore induces a walk on two states, 1 and 5, and every step is one
of four transitions: 1→1, 1→5, 5→1, 5→5. The formalisation develops this
two-state grammar with weights. Its central exact statement is a weighted
orientation identity relating the 1→5 and 5→1 transitions: suitably weighted
by the gaps, the two orientations balance in a precise telescoping way. This
is the arithmetic analogue of a birth/rupture balance: what one orientation
gains, the other returns, up to explicit boundary terms.

Around the identity, the project proves a total-variation bound controlling
how far the weighted orientation can drift, and a dwell decomposition that
splits a trajectory into runs — consecutive stays in one state — and
transitions between runs, so that persistence and switching can be measured
separately. These are exact identities and bounds, compiled in Lean. Their
scope should not be overstated: telescoping and Abel-summation identities
constrain bookkeeping, not the location of zeta zeros. They impose no direct
constraint on β, the real part of a hypothetical off-line zero. What they
provide is a clean, verified language in which stronger statements can be
posed without ambiguity.

## 3. Gap words and Towers

A second layer encodes blocks of consecutive gaps as words. To each such word
the project associates a "Tower", a structured object built from the gap
sequence, and proves compiled equivalences between properties of the word and
properties of the Tower: the word determines the Tower, and symmetry
conditions on the word correspond to symmetry conditions on the Tower. In
particular, equality of the zero word and its mirror image is proved
equivalent to β = 1/2 in the relevant parametrisation.

These equivalences are, in our view, the most elegant part of the
formalisation, and also the easiest to misread. An equivalence with β = 1/2
is a reformulation of the difficulty, not a resolution of it. What the
compilation buys is certainty about the reformulation: the chain of
equivalences has no hidden gap, because Lean checked every link. The open
content is thereby isolated in one place, which is the subject of the next
sections.

## 4. The shared prime and the chord defect

Where two consecutive gaps meet, they share a prime. Zeta24 singles out this
junction and studies a local quantity there, the chord defect: a measure of
how the two adjacent gaps deviate from a straight, evenly spaced
configuration. The formalisation proves an exact identity for this defect at
the shared prime, as a weighted tent sum — weights rising then falling across
the junction, like a tent — together with its Mellin transform and a vertical
integral representation. This is the sharpest unconditional local result in
the project: a closed form, not an estimate, at exactly the point where the
transition grammar says the decision should live.

Its limits are equally clear. No contradiction is derived from the identity.
The explicit-formula side, relating such local quantities to sums over zeta
zeros, is not established; the contour shift that would connect the integral
representation to the zeros is missing; a local limit without a rate is not
enough; and no independent power-saving ceiling is proved. The identity is a
handle, not yet a lever.

## 5. What is conditional, and the open constraint Q475

The terminal theorem of Zeta24 is conditional. It assumes
`ExpectedFrequencyRises`, a statement about the expected frequency behaviour
of the transition grammar, and the formalisation proves this hypothesis
equivalent to the Riemann hypothesis. A conditional theorem whose hypothesis
is equivalent to the goal does not advance the goal; it certifies that the
formalisation has located the difficulty exactly, and it prevents any honest
reader — starting with the author — from mistaking the architecture for a
proof.

Between the unconditional identities and that conditional summit sits the
open problem of the project, Q475: an arithmetic constraint at the shared
prime that the grammar needs and does not yet have. The obligations derived
from it so far are also satisfied by the off-line pair, so they do not yet
exclude β ≠ 1/2. Q475 is where a future idea would have to enter. We name it,
we state it, and we leave it open.

For completeness: combined with the prime-error bound of Alpöge (announced
November 2026, with Claude), the local consequence at the shared prime closes
inside a single kernel and the equivalences close with it — but that closure
is theirs, not ours, and the remaining core inequality is still the point at
issue. We claim no priority over that work and present no evidence that it
used ours; the methods are different (Stepanov-type arguments, theta lifts,
automorphic forms on their side; transition grammar and junction identities
on ours).

## 6. The formalisation as an artefact

The public repository, https://github.com/csim-cognitive-labs/zeta24-lean-public,
contains the Lean 4 sources. The public build was reproduced on 15 November
2026; the main sources contain no `sorry`, and the axiom check reports only
the standard axioms. Additions followed on 30 November and 1 December 2026,
including the local consequence of the Alpöge prime-error bound at the shared
prime, with its explicit contribution to the chord defect and a quadratic
interpolation estimate, without any bound on prime gaps. According to the
author, the work was deposited with the French INPI on 15 November 2026 and
the public repository shared the following day. Lean proves the identities
and equivalences stated above; it does not prove the empirical or analytic
claims one might wish to build on them, and it certainly does not prove RH.

## 7. What we ask of the community

Three things. First, critical review of the formalisation itself: are the
definitions the right ones, are the identities stated in their strongest
honest form, is anything proved weaker than it looks or assumed stronger than
it reads? Second, mathematical judgement on Q475 and on the chord-defect
identity: is there a known route from a tent-weighted local identity to the
explicit formula, or a known obstruction? Third, guidance on presentation:
which parts of this grammar deserve a short, clean note — the local defect
identity, the formalised grammar, the conditional equivalences, Q475 as an
open question — and in what venue an independent researcher should put them.

What is decided at the junction, in the primes as in proteins, deserves a
close look. What is not yet decided, we have tried to label as such.

*Charles Similia — Zeta24 project, December 2026.*
*Repository: https://github.com/csim-cognitive-labs/zeta24-lean-public*
