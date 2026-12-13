/-!
# Gene junction dynamics — formal core
Objects are known (exons, introns, motifs). We formalize movements:
regime transitions along the sequence, birth/rupture of a GC regime at a
splice junction, orientation balance, and the junction defect.
Exact identities only; biology is measured, not proved.
-/
namespace GeneJunction

/-- Sequence regime: `H` GC-rich, `S` AT-rich, `B` canonical splice motif. -/
inductive Regime where
  | H | S | B
deriving DecidableEq, Repr

/-- Orientation of a regime transition at a junction. -/
def orientation : Regime → Regime → Int
  | .S, .H => 1
  | .B, .H => 1
  | .H, .S => -1
  | .H, .B => -1
  | _, _ => 0

theorem orientation_entry : orientation .S .H = 1 := rfl
theorem orientation_exit : orientation .H .S = -1 := rfl
theorem entry_exit_cancel : orientation .S .H + orientation .H .S = 0 := rfl

/-- Birth of a regime at a junction: observable after minus before
    (e.g. GC fraction after minus before, scaled to integers). -/
def birth (before after : Int) : Int := after - before

/-- Rupture at the exit junction. -/
def rupture (inside after : Int) : Int := after - inside

/-- Exon trajectory identity: entry birth + internal change + exit rupture
    telescopes to the total change across the exon. -/
theorem exon_trajectory_telescope (before inside₁ inside₂ after : Int) :
    birth before inside₁ + (inside₂ - inside₁) + rupture inside₂ after
      = after - before := by
  simp [birth, rupture]; omega

/-- If the regime returns to its starting level after the exon,
    birth and rupture cancel exactly (flat interior). -/
theorem birth_rupture_cancel (before inside after : Int) (h : after = before) :
    birth before inside + rupture inside after = 0 := by
  simp [birth, rupture, h]; omega

/-- Absolute regime change is symmetric: entering and leaving a regime
    have the same defect magnitude. -/
theorem abs_birth_eq_abs_rupture (a b : Int) :
    Int.natAbs (birth a b) = Int.natAbs (rupture b a) := by
  have h : rupture b a = -(birth a b) := by simp [birth, rupture]; omega
  rw [h]; simp

/-- Weighted balance of orientations along a regime word. -/
def balance : List Regime → Int
  | [] => 0
  | [_] => 0
  | a :: b :: rest => orientation a b + balance (b :: rest)

theorem balance_SH : balance [.S, .H] = 1 := rfl
theorem balance_SHS : balance [.S, .H, .S] = 0 := rfl
theorem balance_alternating : balance [.H, .S, .H, .S] = -1 := rfl
theorem balance_alternating' : balance [.S, .H, .S, .H] = 1 := rfl
theorem balance_BHB : balance [.B, .H, .B] = 0 := rfl

/-- Junction defect: regime change weighted by the shorter dwell. -/
def junctionDefect (prev curr : Regime) (dwellBefore dwellAfter : Nat) : Nat :=
  if prev = curr then 0 else min dwellBefore dwellAfter

theorem defect_no_change (r : Regime) (a b : Nat) :
    junctionDefect r r a b = 0 := by simp [junctionDefect]

theorem defect_change_positive (a b : Nat) (ha : 0 < a) (hb : 0 < b) :
    0 < junctionDefect .S .H a b := by
  simp [junctionDefect]; omega

/-- The defect is bounded by each dwell: a junction cannot carry more
    than the shorter regime that meets there. -/
theorem defect_le_dwellBefore (prev curr : Regime) (a b : Nat) :
    junctionDefect prev curr a b ≤ a := by
  simp [junctionDefect]; split <;> omega

theorem defect_le_dwellAfter (prev curr : Regime) (a b : Nat) :
    junctionDefect prev curr a b ≤ b := by
  simp [junctionDefect]; split <;> omega

end GeneJunction
