import Response
namespace CG
variable {X Y S A O T B U C : Type}

-- A point gate is specified by the unique input pair where it fires.
def cost [DecidableEq Y] (f : X → Y) (d : Y) (xs : List X) :=
  (xs.filter fun x => !decide (f x = d)).length

theorem pointBudget [DecidableEq Y] (f : X → Y) (d : Y) (xs : List X) :
    cost f d xs + (xs.filter fun x => decide (f x = d)).length = xs.length := by
  unfold cost
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    by_cases h : f x = d <;> simp [List.filter,h] <;> omega

theorem pointLower [DecidableEq Y] (f : X → Y) (d : Y) (xs : List X)
    (selected : X → Bool) (ok : ∀ x, selected x = false → f x = d) :
    cost f d xs ≤ (xs.filter selected).length := by
  unfold cost
  induction xs with
  | nil => exact Nat.le_refl _
  | cons x xs ih =>
    cases h : selected x with
    | false => simp [List.filter,h,ok x h,ih]
    | true => by_cases e : f x = d <;> simp [List.filter,h,e] <;> omega

theorem pointAttain [DecidableEq Y] (f : X → Y) (d : Y) :
    ∀ x, (if decide (f x ≠ d) then f x else d) = f x := by
  intro x
  by_cases h : f x = d <;> simp [h]

theorem additiveGauge (u u' : X → Int) (v v' : Y → Int) (x₀ : X) (y₀ : Y) :
    (∀ x y, u x + v y = u' x + v' y) ↔
    ∃ k : Int, (∀ x, u' x = u x + k) ∧ (∀ y, v' y = v y - k) := by
  constructor
  · intro h
    refine ⟨u' x₀ - u x₀, ?_, ?_⟩
    · intro x
      have := h x y₀
      have hh := h x₀ y₀
      omega
    · intro y
      have := h x₀ y
      omega
  · rintro ⟨k,hu,hv⟩ x y
    rw [hu,hv]
    omega

theorem anchoredUnique (u u' : X → Int) (v v' : Y → Int) (x₀ : X) (y₀ : Y)
    (anchor : u x₀ = u' x₀) (h : ∀ x y, u x + v y = u' x + v' y) :
    u = u' ∧ v = v' := by
  obtain ⟨k,hu,hv⟩ := (additiveGauge u u' v v' x₀ y₀).mp h
  have hh := hu x₀
  constructor
  · funext x
    rw [hu]
    omega
  · funext y
    rw [hv]
    omega

theorem thresholdAmbiguity (z : Int) :
    (0 ≤ z ↔ 0 ≤ 2*z) := by omega

theorem cascadeAssoc (f : Machine S A O) (g : Machine T O B) (h : Machine U B C)
    (s : S) (t : T) (u : U) (w : List A) :
    trace (cascade (cascade f g) h) ((s,t),u) w =
    trace (cascade f (cascade g h)) (s,t,u) w := by
  simp only [cascadeTrace]

theorem knownCriterion (code : X → Y) (known : X → Bool) :
    (∃ d : Y → Bool, ∀ x, d (code x) = known x) ↔
    ∀ x y, code x = code y → known x = known y := by
  classical
  constructor
  · rintro ⟨d,h⟩ x y eq
    rw [← h, ← h, eq]
  · intro h
    refine ⟨fun b => if hb : ∃ x, code x = b then known hb.choose else false, ?_⟩
    intro x
    have hex : ∃ y, code y = code x := ⟨x,rfl⟩
    simp only [dif_pos hex]
    exact h _ _ hex.choose_spec

theorem localReader (f : Machine S A O) (g : Machine T O B) (s : S) (t : T) :
    (∀ w v, trace (cascade f g) (s,t) w = trace (cascade f g) (s,t) v →
      trace f s w = trace f s v) ↔
    (∀ x y, (∃ w, trace f s w = x) → (∃ v, trace f s v = y) →
      trace g t x = trace g t y → x = y) := by
  constructor
  · rintro h _ _ ⟨w,rfl⟩ ⟨v,rfl⟩ eq
    apply h
    rwa [cascadeTrace,cascadeTrace]
  · intro h w v eq
    rw [cascadeTrace,cascadeTrace] at eq
    exact h _ _ ⟨w,rfl⟩ ⟨v,rfl⟩ eq
end CG

namespace CG
variable {X Y : Type}
theorem crossReconstruction (u : X → Int) (v : Y → Int) (x₀ x : X) (y₀ y : Y) :
    u x + v y = (u x + v y₀) + (u x₀ + v y) - (u x₀ + v y₀) := by omega

theorem pointOptimal [DecidableEq Y] (f : X → Y) (xs : List X) (d : Y)
    (mode : ∀ c : Y, (xs.filter fun x => decide (f x = c)).length ≤
       (xs.filter fun x => decide (f x = d)).length)
    (c : Y) (selected : X → Bool) (ok : ∀ x, selected x = false → f x = c) :
    cost f d xs ≤ (xs.filter selected).length := by
  have hc := pointBudget f c xs
  have hd := pointBudget f d xs
  have hl := pointLower f c xs selected ok
  specialize mode c
  omega

theorem anchoredThresholdCollision :
    ∃ (v v' : Bool → Int), v ≠ v' ∧ ∀ y, (0 ≤ 0 + v y ↔ 0 ≤ 0 + v' y) := by
  refine ⟨fun y => if y then 1 else -1, fun y => if y then 2 else -2, ?_, ?_⟩
  · intro h
    have := congrFun h true
    simp at this
  · intro y
    cases y <;> decide
end CG
