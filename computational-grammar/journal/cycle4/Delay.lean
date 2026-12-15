import Cycle27
namespace Delay
variable {V : Type}
def Live (e : V → V → Bool) (x : V) :=
  ∃ p : Nat → V, p 0 = x ∧ ∀ i, e (p i) (p (i+1)) = true

def Budget (d u : V → V → Bool) : Nat → Nat → V → Prop
  | 0, _, x => Live d x
  | n+1, k, x => ∃ y, (d x y = true ∧ Budget d u n k y) ∨
      (u x y = true ∧ ∃ j, k = j+1 ∧ Budget d u n j y)

def ToCore (d u : V → V → Bool) (size : Nat) : Nat → Nat → V → Prop
  | 0, _, x => CG.Walk d size x
  | n+1, k, x => ∃ y, (d x y = true ∧ ToCore d u size n k y) ∨
      (u x y = true ∧ ∃ j, k = j+1 ∧ ToCore d u size n j y)

theorem exactBudget (d u : V → V → Bool) (xs : List V) (cover : ∀ x, x ∈ xs)
    (n k : Nat) (x : V) :
    Budget d u n k x ↔ ToCore d u xs.length n k x := by
  induction n generalizing k x with
  | zero => exact (CG.finiteHorizon d xs cover x).symm
  | succ n ih => simp only [Budget, ToCore, ih]

theorem inclusion (d u : V → V → Bool) (x : V) (h : Live d x) :
    Live (fun a b => d a b || u a b) x := by
  obtain ⟨p,hp,e⟩ := h
  exact ⟨p,hp,fun i => by simp [e i]⟩

theorem repeated (d u : V → V → Bool) (p : Nat → V)
    (run : ∀ i, (d (p i) (p (i+1)) || u (p i) (p (i+1))) = true)
    (noCore : ∀ n, ¬ Live d (p n)) (n : Nat) :
    ∃ i, n ≤ i ∧ d (p i) (p (i+1)) = false ∧ u (p i) (p (i+1)) = true := by
  apply Classical.byContradiction
  intro h
  apply noCore n
  refine ⟨fun i => p (n+i), rfl, ?_⟩
  intro i
  change d (p (n+i)) (p (n+i+1)) = true
  cases hd : d (p (n+i)) (p (n+i+1)) with
  | true => rfl
  | false =>
    have hu := run (n+i)
    simp [hd] at hu
    exact False.elim (h ⟨n+i, by omega, hd, hu⟩)

theorem residual (m : V → List Bool → List Bool × V) (a b : List Bool)
    (eq : ∀ s, m s a = m s b) (s : V) (tail : V → List Bool) :
    (m s a).1 ++ tail (m s a).2 = (m s b).1 ++ tail (m s b).2 := by rw [eq s]
end Delay
#print axioms Delay.exactBudget
#print axioms Delay.inclusion
#print axioms Delay.repeated
#print axioms Delay.residual

namespace Delay
variable {V : Type}
theorem tailBound (p : Nat → V) (d : V → V → Bool)
    (noReturn : ∀ i j, i < j → d (p i) (p (i+1)) = true → p i ≠ p j)
    (xs : List V) :
    ∃ n, ∀ i, n ≤ i → p i ∈ xs → d (p i) (p (i+1)) = false := by
  induction xs with
  | nil => exact ⟨0, by simp⟩
  | cons a xs ih =>
    obtain ⟨n,h⟩ := ih
    by_cases occ : ∃ k, p k = a ∧ d (p k) (p (k+1)) = true
    · obtain ⟨k,hk,hd⟩ := occ
      refine ⟨n+k+1, ?_⟩
      intro i hi hm
      rcases List.mem_cons.mp hm with e|e
      · exact False.elim (noReturn k i (by omega) hd (hk.trans e.symm))
      · exact h i (by omega) e
    · refine ⟨n, ?_⟩
      intro i hi hm
      rcases List.mem_cons.mp hm with e|e
      · cases hd : d (p i) (p (i+1)) with
        | false => rfl
        | true => exact False.elim (occ ⟨i,e,hd⟩)
      · exact h i hi e

theorem eventualDifference (p : Nat → V) (d : V → V → Bool)
    (xs : List V) (cover : ∀ v, v ∈ xs)
    (noReturn : ∀ i j, i < j → d (p i) (p (i+1)) = true → p i ≠ p j)
    (a b : Nat → Bool)
    (same : ∀ i, a i = b i → d (p i) (p (i+1)) = true) :
    ∃ n, ∀ i, n ≤ i → a i ≠ b i := by
  obtain ⟨n,h⟩ := tailBound p d noReturn xs
  refine ⟨n, ?_⟩
  intro i hi e
  have he := same i e
  rw [h i hi (cover _)] at he
  contradiction
end Delay
#print axioms Delay.tailBound
#print axioms Delay.eventualDifference
namespace Delay
variable {V : Type}
theorem everyDifference (e d : V → V → Bool) (xs : List V) (cover : ∀ x, x ∈ xs)
    (p : Nat → V) (a b : Nat → Bool)
    (run : ∀ i, e (p i) (p (i+1)) = true)
    (same : ∀ i, a i = b i → d (p i) (p (i+1)) = true)
    (dead : ∀ i y, d (p i) y = true → ¬ CG.Walk e xs.length y) :
    ∀ i, a i ≠ b i := by
  intro i h
  apply dead i _ (same i h)
  apply (CG.finiteHorizon e xs cover _).mpr
  exact ⟨fun j => p (i+1+j), rfl, fun j => run (i+1+j)⟩
end Delay
#print axioms Delay.everyDifference
