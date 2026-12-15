import Axes
namespace CG
variable {S T A O B V : Type}

def parallel (f : Machine S A O) (g : Machine T A B) : Machine (S × T) A (O × B) :=
  ⟨fun p a => (f.step p.1 a, g.step p.2 a), fun p a => (f.emit p.1 a, g.emit p.2 a)⟩

def Faith (m : Machine S A O) (s : S) :=
  ∀ x y, trace m s x = trace m s y → x = y

inductive Seen (m : Machine S A O) (s : S) : S → Prop where
  | start : Seen m s s
  | next {t} (h : Seen m s t) (a : A) : Seen m s (m.step t a)

theorem faithNext (m : Machine S A O) (s : S) (h : Faith m s) (a : A) :
    Faith m (m.step s a) := by
  intro x y he
  have hc : trace m s (a :: x) = trace m s (a :: y) := by simp only [trace,he]
  exact (List.cons.inj (h _ _ hc)).2

theorem onlineCriterion (m : Machine S A O) (s : S) :
    Faith m s ↔ ∀ t, Seen m s t → ∀ a b, m.emit t a = m.emit t b → a = b := by
  constructor
  · intro h t ht
    have hh : Faith m t := by
      induction ht with
      | start => exact h
      | next _ a ih => exact faithNext m _ ih a
    intro a b eq
    exact (List.cons.inj (hh [a] [b] (by simp only [trace,eq]))).1
  · intro loc
    have aux (x : List A) : ∀ t, Seen m s t → ∀ y, trace m t x = trace m t y → x = y := by
      induction x with
      | nil =>
        intro t _ y he
        cases y with
        | nil => rfl
        | cons a y => simp [trace] at he
      | cons a x ih =>
        intro t ht y he
        cases y with
        | nil => simp [trace] at he
        | cons b y =>
          simp only [trace, List.cons.injEq] at he
          have e := loc t ht a b he.1
          subst b
          rw [ih _ (.next ht a) y he.2]
    exact fun x => aux x s .start

theorem jointCriterion (f : Machine S A O) (g : Machine T A B) (s : S) (t : T) :
    Faith (parallel f g) (s,t) ↔
    ∀ p, Seen (parallel f g) (s,t) p → ∀ a b,
    f.emit p.1 a = f.emit p.1 b → g.emit p.2 a = g.emit p.2 b → a = b := by
  rw [onlineCriterion]
  simp only [parallel, Prod.mk.injEq, and_imp]

theorem parallelTrace (f : Machine S A O) (g : Machine T A B) (s : S) (t : T) (w : List A) :
    trace (parallel f g) (s,t) w = (trace f s w).zip (trace g t w) := by
  induction w generalizing s t with
  | nil => rfl
  | cons a w ih => simp only [trace,parallel,List.zip] at *; rw [ih]; rfl

-- Observed score differences. A column potential is the negative column weight.
inductive Linked (E : V → V → Prop) (r : V) : V → Prop where
  | root : Linked E r r
  | extend {x y} (h : Linked E r x) (edge : E x y ∨ E y x) : Linked E r y

theorem partialScores (E : V → V → Prop) (r : V) :
    (∀ x, Linked E r x) ↔
    ∀ p q : V → Int, p r = q r →
      (∀ x y, E x y → p x - p y = q x - q y) → p = q := by
  classical
  constructor
  · intro h p q hr he
    funext x
    have hx := h x
    induction hx with
    | root => exact hr
    | @extend i j _ edge ih =>
      rcases edge with l | l
      · have := he i j l
        omega
      · have := he j i l
        omega
  · intro unique
    let q : V → Int := fun x => if Linked E r x then 0 else 1
    have eq : (fun _ : V => (0 : Int)) = q := by
      apply unique
      · simp [q,Linked.root]
      · intro x y e
        have h : Linked E r x ↔ Linked E r y :=
          ⟨fun hx => .extend hx (.inl e), fun hy => .extend hy (.inr e)⟩
        simp [q,h]
    intro x
    have hx := congrFun eq x
    by_cases h : Linked E r x
    · exact h
    · simp [q,h] at hx

def projection (h : A → O) : Machine Unit A O := ⟨fun _ _ => (),fun _ => h⟩

theorem complementary (X Y : Type) (x x' : X) (y y' : Y) (hx : x ≠ x') (hy : y ≠ y') :
    ∃ (f : Machine Unit (X × Y) X) (g : Machine Unit (X × Y) Y),
      ¬ Faith f () ∧ ¬ Faith g () ∧ Faith (parallel f g) ((),()) := by
  refine ⟨projection Prod.fst, projection Prod.snd, ?_, ?_, ?_⟩
  · intro h
    exact hy (congrArg Prod.snd (List.cons.inj (h [(x,y)] [(x,y')] rfl)).1)
  · intro h
    exact hx (congrArg Prod.fst (List.cons.inj (h [(x,y)] [(x',y)] rfl)).1)
  · apply (jointCriterion _ _ _ _).mpr
    intro p _ a b ha hb
    exact Prod.ext ha hb
end CG
