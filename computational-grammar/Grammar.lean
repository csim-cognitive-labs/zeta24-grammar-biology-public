import Std
namespace CG

variable {S A B : Type}

def run (f : S → A → S) (s : S) : List A → S
  | [] => s
  | a :: w => run f (f s a) w

theorem simulation (f : S → A → S) (g : B → A → B) (e : S → B)
    (step : ∀ s a, g (e s) a = e (f s a)) (s : S) (w : List A) :
    run g (e s) w = e (run f s w) := by
  induction w generalizing s with
  | nil => rfl
  | cons a w ih => simp only [run, step, ih]

def bit (p : Prop) [Decidable p] : Nat := if p then 1 else 0

def hot [DecidableEq S] (s t : S) := bit (s = t)

def hidden (x : S → Nat) (y : A → Nat) (p : S × A) :=
  bit (2 ≤ x p.1 + y p.2)

variable [DecidableEq S] [DecidableEq A]

def net (f : S → A → S) (pairs : List (S × A))
    (x : S → Nat) (y : A → Nat) (t : S) : Nat :=
  bit (pairs.any fun p => decide (f p.1 p.2 = t ∧ hidden x y p ≥ 1) = true)

theorem coincidence (s : S) (a : A) (p : S × A) :
    hidden (hot s) (hot a) p ≥ 1 ↔ (s,a) = p := by
  rcases p with ⟨u,v⟩
  by_cases h : s = u <;> by_cases k : a = v <;>
    simp [hidden, hot, bit, h, k]

theorem exactStep (f : S → A → S) (pairs : List (S × A))
    (cover : ∀ p, p ∈ pairs) (s : S) (a : A) :
    net f pairs (hot s) (hot a) = hot (f s a) := by
  funext t
  simp [net, List.any_eq_true, coincidence, cover, hot, bit]

theorem exactWords (f : S → A → S) (pairs : List (S × A))
    (cover : ∀ p, p ∈ pairs) (s : S) (w : List A) :
    run (fun x a => net f pairs x (hot a)) (hot s) w = hot (run f s w) :=
  simulation f _ hot (exactStep f pairs cover) s w

section Threshold
variable {X Y : Type}
def Additive (P : X → Y → Prop) :=
  ∃ (u : X → Int) (v : Y → Int), ∀ x y, P x y ↔ 0 ≤ u x + v y

def Nested (P : X → Y → Prop) :=
  ∀ a b, (∀ x, P x a → P x b) ∨ (∀ x, P x b → P x a)

theorem necessary (P : X → Y → Prop) (h : Additive P) : Nested P := by
  obtain ⟨u,v,hv⟩ := h
  intro a b
  simp only [hv]
  by_cases h : v a ≤ v b
  · left; intro x; omega
  · right; intro x; omega

theorem twoInputs (P : X → Bool → Prop) : Additive P ↔ Nested P := by
  classical
  refine ⟨necessary P, fun h => ?_⟩
  rcases h false true with h | h
  · refine ⟨fun x => if P x false then 0 else if P x true then -1 else -2,
      fun b => if b then 1 else 0, ?_⟩
    intro x b
    specialize h x
    cases b <;> by_cases k : P x true <;> by_cases l : P x false <;> simp_all
  · refine ⟨fun x => if P x true then 0 else if P x false then -1 else -2,
      fun b => if b then 0 else 1, ?_⟩
    intro x b
    specialize h x
    cases b <;> by_cases k : P x true <;> by_cases l : P x false <;> simp_all

theorem obstruction : ¬ Additive (fun x y : Bool => x ≠ y) := by
  intro h
  have hn := necessary _ h false true
  rcases hn with h | h
  · simpa using h true
  · simpa using h false
end Threshold
end CG

namespace CG
variable {X Y : Type}
open Classical in
noncomputable def score (P : X → Y → Prop) : List X → Y → Int
  | [], _ => 0
  | x :: xs, a => (if P x a then 1 else 0) + score P xs a

theorem monoScore (P : X → Y → Prop) (a b : Y) (h : ∀ x, P x a → P x b)
    (xs : List X) : score P xs a ≤ score P xs b := by
  induction xs with
  | nil => simp [score]
  | cons x xs ih =>
    simp only [score]
    specialize h x
    split <;> split <;> first | omega | contradiction | exact False.elim (by solve_by_elim)

theorem strictScore (P : X → Y → Prop) (a b : Y) (h : ∀ x, P x a → P x b)
    (x : X) (ha : ¬ P x a) (hb : P x b) (xs : List X) (mem : x ∈ xs) :
    score P xs a < score P xs b := by
  induction xs with
  | nil => simp at mem
  | cons y ys ih =>
    rcases List.mem_cons.mp mem with e | m
    · subst y
      have hh := monoScore P a b h ys
      simp only [score, if_neg ha, if_pos hb]
      omega
    · specialize ih m
      specialize h y
      simp only [score]
      split <;> split <;> first | omega | exact False.elim (by solve_by_elim)

theorem cut (p : Y → Prop) (v : Y → Int)
    (sep : ∀ a b, ¬ p a → p b → v a < v b) (ys : List Y) :
    ∃ c : Int, ∀ y ∈ ys, p y ↔ c ≤ v y := by
  classical
  induction ys with
  | nil => exact ⟨0, by simp⟩
  | cons a ys ih =>
    obtain ⟨c,h⟩ := ih
    by_cases pa : p a
    · refine ⟨min c (v a), ?_⟩
      intro b mb
      rcases List.mem_cons.mp mb with rfl | m
      · simp [pa]; omega
      specialize h b m
      by_cases pb : p b
      · have := h.mp pb
        exact iff_of_true pb (by omega)
      · have := sep b a pb pa
        have hn := mt h.mpr pb
        exact iff_of_false pb (by omega)
    · refine ⟨max c (v a + 1), ?_⟩
      intro b mb
      rcases List.mem_cons.mp mb with rfl | m
      · simp [pa]; omega
      specialize h b m
      by_cases pb : p b
      · have := h.mp pb
        have hh := sep a b pa pb
        exact iff_of_true pb (by omega)
      · have hn := mt h.mpr pb
        exact iff_of_false pb (by omega)

theorem finiteCriterion (P : X → Y → Prop) (xs : List X) (ys : List Y)
    (cx : ∀ x, x ∈ xs) (cy : ∀ y, y ∈ ys) : Additive P ↔ Nested P := by
  refine ⟨necessary P, fun hn => ?_⟩
  have cuts : ∀ x, ∃ c : Int, ∀ y ∈ ys, P x y ↔ c ≤ score P xs y := by
    intro x
    apply cut
    intro a b ha hb
    rcases hn a b with h | h
    · exact strictScore P a b h x ha hb xs (cx x)
    · exact False.elim (ha (h x hb))
  refine ⟨fun x => -Classical.choose (cuts x), score P xs, ?_⟩
  intro x y
  rw [Classical.choose_spec (cuts x) y (cy y)]
  dsimp only
  omega
end CG

namespace CG
variable {S A B : Type}

def Stable (f : S → A → S) (e : S → B) :=
  ∀ s r, e s = e r → ∀ a, e (f s a) = e (f r a)

theorem compression (f : S → A → S) (e : S → B) :
    Stable f e ↔ ∃ g : B → A → B, ∀ s w, run g (e s) w = e (run f s w) := by
  classical
  constructor
  · intro h
    let g : B → A → B := fun b a =>
      if hb : ∃ s, e s = b then e (f (Classical.choose hb) a) else b
    refine ⟨g, simulation f g e ?_⟩
    intro s a
    have hex : ∃ r, e r = e s := ⟨s,rfl⟩
    simp only [g, dif_pos hex]
    exact h _ _ (Classical.choose_spec hex) a
  · rintro ⟨g,h⟩ s r he a
    have hs : g (e s) a = e (f s a) := h s [a]
    have hr : g (e r) a = e (f r a) := h r [a]
    rw [← hs, ← hr, he]

def Direct (f : S → A → S) :=
  ∃ (u : S → S → Int) (v : S → A → Int),
    ∀ t s a, f s a = t ↔ 0 ≤ u t s + v t a

theorem networkCriterion (f : S → A → S) (xs : List S) (ys : List A)
    (cx : ∀ x, x ∈ xs) (cy : ∀ y, y ∈ ys) :
    Direct f ↔ ∀ t, Nested (fun s a => f s a = t) := by
  constructor
  · rintro ⟨u,v,h⟩ t
    exact necessary _ ⟨u t,v t,h t⟩
  · intro h
    have he := fun t => (finiteCriterion _ xs ys cx cy).mpr (h t)
    exact ⟨fun t => (he t).choose, fun t => (he t).choose_spec.choose,
      fun t => (he t).choose_spec.choose_spec⟩
end CG

namespace CG
variable {S A B : Type}

/-- Exact direct implementation on the observed alphabet, for all words. -/
theorem observedNetwork (f : S → A → S) (e : S → B)
    (onto : ∀ b, ∃ s, e s = b)
    (bs : List B) (as_ : List A) (cb : ∀ b, b ∈ bs) (ca : ∀ a, a ∈ as_) :
    (∃ g : B → A → B, Direct g ∧ ∀ s w, run g (e s) w = e (run f s w)) ↔
      Stable f e ∧ ∀ t, Nested (fun s a => e (f s a) = t) := by
  constructor
  · rintro ⟨g,d,h⟩
    refine ⟨(compression f e).mpr ⟨g,h⟩, ?_⟩
    intro t a b
    have step : ∀ s a, e (f s a) = g (e s) a := fun s a => (h s [a]).symm
    simp only [step]
    rcases (networkCriterion g bs as_ cb ca).mp d t a b with l | r
    · exact Or.inl (fun s => l (e s))
    · exact Or.inr (fun s => r (e s))
  · rintro ⟨st,n⟩
    obtain ⟨g,h⟩ := (compression f e).mp st
    refine ⟨g, (networkCriterion g bs as_ cb ca).mpr ?_, h⟩
    intro t a b
    have step : ∀ s a, g (e s) a = e (f s a) := fun s a => h s [a]
    rcases n t a b with l | r
    · left
      intro z
      obtain ⟨s,rfl⟩ := onto z
      simp only [step]
      exact l s
    · right
      intro z
      obtain ⟨s,rfl⟩ := onto z
      simp only [step]
      exact r s
end CG
