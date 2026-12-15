import Std
namespace Witness
def step (s a : Nat) : Nat × Nat × Nat :=
  let x := [3,0,3,2][2*(s/3)+a]?.getD 0
  let y := [4,5,0,2,3,0][2*(s%3)+x%2]?.getD 0
  (3*(x/2)+y/2,x%2,y%2)
def edge (s a : Nat) : Nat × Bool × Bool :=
  let x := step (s/6) (a/2)
  let y := step (s%6) (a%2)
  (6*x.1+y.1,x.2.1 == y.2.1,x.2.2 == y.2.2)
def cost (a : Nat) := if a/2 = a%2 then 0 else 1
def letters := [0,1,2,3]
def diag := [0,7,14,21,28,35]
def path : Nat → Nat → Nat → Bool
  | 0, _, _ => true
  | n+1, k, s => letters.any fun a =>
    let e := edge s a
    e.2.2 && decide (cost a ≤ k) && path n (k-cost a) e.1

theorem check : (diag.all fun s => letters.all fun a =>
    let e := edge s a
    !e.2.2 || (if e.2.1 then diag.contains e.1 else !(path 6 1 e.1))) = true := by
  set_option maxRecDepth 8192 in
    decide

inductive Before : Nat → Prop
 | start : Before 0
 | next {s a} : Before s → a ∈ letters → (edge s a).2.2 = true →
    (edge s a).2.1 = true → Before (edge s a).1

theorem invariant {s} (h : Before s) : s ∈ diag := by
  induction h with
  | start => decide
  | @next s a _ ha hv hx ih =>
    have H := List.all_eq_true.mp (List.all_eq_true.mp check s ih) a ha
    simp [hv,hx] at H
    exact H

theorem lower {s a} (h : Before s) (ha : a ∈ letters)
    (hv : (edge s a).2.2 = true) (hx : (edge s a).2.1 = false) :
    path 6 1 (edge s a).1 = false := by
  have H := List.all_eq_true.mp (List.all_eq_true.mp check s (invariant h)) a ha
  simp [hv,hx] at H
  exact H

theorem upper :
    edge 0 3 = (14,true,true) ∧ edge 14 3 = (7,true,true) ∧
    edge 7 2 = (4,false,true) ∧ edge 4 2 = (16,false,true) ∧
    edge 16 1 = (21,false,true) ∧ edge 21 3 = (35,true,true) ∧
    edge 35 3 = (28,true,true) ∧ edge 28 0 = (28,true,true) ∧
    cost 2 + cost 1 + cost 3 + cost 3 = 2 ∧ cost 0 = 0 := by decide

variable {S : Type}
def join (f g : S → List Bool × S) (s : S) :=
  ((f s).1 ++ (g (f s).2).1,(g (f s).2).2)
theorem assoc (f g h : S → List Bool × S) :
    join (join f g) h = join f (join g h) := by
  funext s
  simp [join,List.append_assoc]
theorem congr (f g u v : S → List Bool × S)
    (e : ∀ s, f s = g s) (d : ∀ s, u s = v s) :
    join f u = join g v := by rw [funext e,funext d]
end Witness
#print axioms Witness.check
#print axioms Witness.invariant
#print axioms Witness.lower
#print axioms Witness.upper
#print axioms Witness.assoc
#print axioms Witness.congr
namespace Witness
theorem liveFromLoop (n : Nat) : path n 0 28 = true := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [path]
    apply List.any_eq_true.mpr
    refine ⟨0, by decide, ?_⟩
    change (true && true && path n 0 28) = true
    exact ih
theorem extendPath (s a t k n : Nat) (ha : a ∈ letters)
    (h : (edge s a).1 = t) (v : (edge s a).2.2 = true)
    (b : cost a ≤ k) (p : path n (k-cost a) t = true) :
    path (n+1) k s = true := by
  rw [path]
  apply List.any_eq_true.mpr
  refine ⟨a,ha,?_⟩
  simp [h,v,b,p]
theorem unlimited (n : Nat) : path (n+4) 2 4 = true := by
  apply extendPath 4 2 16 _ _ (by decide) (by decide) (by decide) (by decide)
  apply extendPath 16 1 21 _ _ (by decide) (by decide) (by decide) (by decide)
  apply extendPath 21 3 35 _ _ (by decide) (by decide) (by decide) (by decide)
  apply extendPath 35 3 28 _ _ (by decide) (by decide) (by decide) (by decide)
  exact liveFromLoop n
end Witness
#print axioms Witness.liveFromLoop
#print axioms Witness.extendPath
#print axioms Witness.unlimited
