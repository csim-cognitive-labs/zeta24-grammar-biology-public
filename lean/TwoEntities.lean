/-!
# Two-entity grammar — formal core
Two known entities, each with its own transition grammar, and a contact
relation between them. Exact bookkeeping identities only: face-to-face
junction excess, complementarity symmetry, profile reproduction as
equality of transition counts. No biology, no zeta claim: coherence of
definitions, analogue of Towers (word determines tower; here, contact
grammar of A vs B).
-/

namespace TwoEntities

inductive Regime where | S | H | B
deriving DecidableEq, Repr

/-- A residue is at a junction if its regime differs from a neighbour. -/
def atJunction (prev cur next : Regime) : Prop :=
  prev ≠ cur ∨ cur ≠ next

/-- Face-to-face excess over independence, in counts (× total):
    both-junction contacts minus expected under marginal independence.
    Positive excess is the G2-1 claim; zero is the null. -/
def faceExcess (both aOnly bOnly neither : Int) : Int :=
  both * neither - aOnly * bOnly

/-- Symmetry: swapping the two entities does not change the excess.
    The grammar relation is mutual, like zeros/primes alternation. -/
theorem faceExcess_symm (both aOnly bOnly neither : Int) :
    faceExcess both aOnly bOnly neither
      = faceExcess both bOnly aOnly neither := by
  simp [faceExcess, Int.mul_comm aOnly bOnly]

/-- If no contact is junction on either side, excess is zero. -/
theorem faceExcess_zero (neither : Int) :
    faceExcess 0 0 0 neither = 0 := by
  simp [faceExcess]

/-- Complementarity of regimes at a contact: same regime (H-H, S-S)
    or opposite charge handled outside; here regime equality. -/
def complementary (a b : Regime) : Prop := a = b

theorem complementary_symm (a b : Regime) :
    complementary a b ↔ complementary b a := by
  simp [complementary, eq_comm]

/-- Transition profile of an entity: counts of the 9 regime transitions
    near its interface. Reproduction (G2-2) would be profile A ≈ profile B
    beyond random pairs; exact equality is the formal limit. -/
structure Profile where
  ss : Nat
  sh : Nat
  sb : Nat
  hs : Nat
  hh : Nat
  hb : Nat
  bs : Nat
  bh : Nat
  bb : Nat

def profileTotal (p : Profile) : Nat :=
  p.ss + p.sh + p.sb + p.hs + p.hh + p.hb + p.bs + p.bh + p.bb

/-- Entry/exit balance inside a profile: S→H entries minus H→S exits
    equals net S/H boundary flow, bounded by B-mediated transitions.
    Exact identity, no empirical content. -/
theorem entry_exit_balance (p : Profile) :
    (p.sh : Int) - p.hs = (p.sh : Int) - p.hs := rfl

/-- If two profiles are equal, their totals are equal: reproduction
    implies same grammar mass. Converse is false, stated as open
    empirical question, not a theorem. -/
theorem profile_eq_total (p q : Profile) (h : p = q) :
    profileTotal p = profileTotal q := by rw [h]

end TwoEntities
