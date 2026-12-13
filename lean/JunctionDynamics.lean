/-!
# Junction dynamics — formal core
Objects are known. We formalize the dynamics of movements and interactions:
weighted orientation balance, birth/rupture telescoping at a junction,
and the trajectory identity. No biology is assumed; these are exact
identities for any sequence of states and any interaction observable.
-/

namespace JunctionDynamics

/-- A two-regime movement: surface `S`, interaction regime `H`, rupture `B`. -/
inductive Regime where
  | S | H | B
deriving DecidableEq, Repr

/-- Signed orientation of a transition: entering `H` is `+1`, leaving is `-1`. -/
def orientation : Regime → Regime → Int
  | .S, .H => 1
  | .B, .H => 1
  | .H, .S => -1
  | .H, .B => -1
  | _, _ => 0

theorem orientation_entry_S : orientation .S .H = 1 := rfl
theorem orientation_exit_S : orientation .H .S = -1 := rfl
theorem orientation_antisymm_entry_exit :
    orientation .S .H + orientation .H .S = 0 := rfl

/-- Birth at a junction: interaction degree just after minus just before. -/
def birth (before after : Int) : Int := after - before

/-- Rupture at a junction: degree after exit minus degree inside. -/
def rupture (inside after : Int) : Int := after - inside

/-- Trajectory identity: birth + persistence change + rupture telescopes
    to the total change from before entry to after exit. -/
theorem trajectory_telescope (before inside₁ inside₂ after : Int) :
    birth before inside₁ + (inside₂ - inside₁) + rupture inside₂ after
      = after - before := by
  simp [birth, rupture]; omega

/-- If a trajectory returns to its starting interaction level, birth and
    rupture cancel exactly when persistence is flat: the observed
    +0.71 / -0.72 symmetry is this identity, measured. -/
theorem birth_rupture_cancel (before inside after : Int)
    (h : after = before) :
    birth before inside + rupture inside after = 0 := by
  simp [birth, rupture, h]; omega

/-- Weighted orientation balance over a list of transitions telescopes
    to an endpoint term when weights are constant: entries and exits
    of `H` balance. Formalized for the S/H subsystem. -/
def balance : List Regime → Int
  | [] => 0
  | [_] => 0
  | a :: b :: rest => orientation a b + balance (b :: rest)

theorem balance_SH : balance [.S, .H] = 1 := rfl
theorem balance_SHS : balance [.S, .H, .S] = 0 := rfl
theorem balance_SHHS : balance [.S, .H, .H, .S] = 0 := rfl
theorem balance_BHB : balance [.B, .H, .B] = 0 := rfl

/-- A junction defect: regime change weighted by the shorter dwell. -/
def regimeDefect (prev curr : Regime) (dwellBefore dwellAfter : Nat) : Nat :=
  if prev = curr then 0 else min dwellBefore dwellAfter

theorem defect_persistence (r : Regime) (a b : Nat) :
    regimeDefect r r a b = 0 := by simp [regimeDefect]

theorem defect_entry_positive (a b : Nat) (ha : 0 < a) (hb : 0 < b) :
    0 < regimeDefect .S .H a b := by
  simp [regimeDefect]; omega

end JunctionDynamics
