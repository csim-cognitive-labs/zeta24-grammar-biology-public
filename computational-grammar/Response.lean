import Grammar
namespace CG

structure Machine (S A O : Type) where
  step : S → A → S
  emit : S → A → O

variable {S A O T B : Type}

def trace (m : Machine S A O) (s : S) : List A → List O
  | [] => []
  | a :: w => m.emit s a :: trace m (m.step s a) w

def Exact (m : Machine S A O) (e : S → B) :=
  ∃ g : Machine B A O, ∀ s w, trace g (e s) w = trace m s w

def Future (m : Machine S A O) (s : S) := trace m s

theorem residual (m : Machine S A O) (s t : S) :
    Future m s = Future m t ↔
      ∀ a, m.emit s a = m.emit t a ∧
        Future m (m.step s a) = Future m (m.step t a) := by
  constructor
  · intro h a
    constructor
    · exact (List.cons.inj (congrFun h [a])).1
    · funext w
      exact (List.cons.inj (congrFun h (a :: w))).2
  · intro h
    funext w
    cases w with
    | nil => rfl
    | cons a w =>
      simp only [Future, trace, (h a).1, show trace m (m.step s a) w = trace m (m.step t a) w from congrFun (h a).2 w]

theorem futureStable (m : Machine S A O) : Stable m.step (Future m) :=
  fun s t h a => ((residual m s t).mp h a).2

theorem exactOfStable (m : Machine S A O) (e : S → B) (o : O)
    (st : Stable m.step e)
    (out : ∀ s t, e s = e t → ∀ a, m.emit s a = m.emit t a) : Exact m e := by
  classical
  obtain ⟨g,hg⟩ := (compression m.step e).mp st
  let r : B → A → O := fun b a =>
    if h : ∃ s, e s = b then m.emit h.choose a else o
  have hr (s : S) (a : A) : r (e s) a = m.emit s a := by
    have h : ∃ t, e t = e s := ⟨s,rfl⟩
    simp only [r, dif_pos h]
    exact out _ _ h.choose_spec a
  refine ⟨⟨g,r⟩, ?_⟩
  intro s w
  induction w generalizing s with
  | nil => rfl
  | cons a w ih =>
    have step : g (e s) a = e (m.step s a) := hg s [a]
    simp only [trace,hr,step,ih]

theorem canonicalExact (m : Machine S A O) (o : O) : Exact m (Future m) :=
  exactOfStable m _ o (futureStable m) (fun s t h a => ((residual m s t).mp h a).1)

theorem minimumMemory (m : Machine S A O) (e : S → B) (he : Exact m e) :
    ∃ read : B → List A → List O, ∀ s, Future m s = read (e s) := by
  obtain ⟨g,h⟩ := he
  exact ⟨trace g, fun s => funext (fun w => (h s w).symm)⟩

theorem separator (m : Machine S A O) (e : S → B) (s t : S) (same : e s = e t)
    (w : List A) (diff : trace m s w ≠ trace m t w) : ¬ Exact m e := by
  rintro ⟨g,h⟩
  apply diff
  rw [← h, ← h, same]

def cascade (m : Machine S A O) (n : Machine T O B) : Machine (S × T) A B :=
  ⟨fun p a => (m.step p.1 a, n.step p.2 (m.emit p.1 a)),
   fun p a => n.emit p.2 (m.emit p.1 a)⟩

theorem cascadeTrace (m : Machine S A O) (n : Machine T O B) (s : S) (t : T)
    (w : List A) :
    trace (cascade m n) (s,t) w = trace n t (trace m s w) := by
  induction w generalizing s t with
  | nil => rfl
  | cons a w ih => simp only [trace,cascade] at *; exact congrArg _ (ih _ _)

theorem downstreamWitness (m m' : Machine S A O) (n : Machine T O B)
    (s s' : S) (t : T) (w : List A)
    (h : trace (cascade m n) (s,t) w ≠ trace (cascade m' n) (s',t) w) :
    trace m s w ≠ trace m' s' w := by
  intro eq
  apply h
  rw [cascadeTrace, cascadeTrace, eq]

theorem faithfulReader (m m' : Machine S A O) (n : Machine T O B)
    (s s' : S) (t : T) (w : List A)
    (inj : ∀ x y, trace n t x = trace n t y → x = y) :
    trace (cascade m n) (s,t) w = trace (cascade m' n) (s',t) w ↔
    trace m s w = trace m' s' w := by
  rw [cascadeTrace,cascadeTrace]
  exact ⟨inj _ _,congrArg _⟩

def encodeInput (m : Machine S B O) (c : A → B) : Machine S A O :=
  ⟨fun s a => m.step s (c a), fun s a => m.emit s (c a)⟩

theorem encodedTrace (m : Machine S B O) (c : A → B) (s : S) (w : List A) :
    trace (encodeInput m c) s w = trace m s (w.map c) := by
  induction w generalizing s with
  | nil => rfl
  | cons a w ih => simp only [trace, List.map_cons, encodeInput] at *; rw [ih]

theorem mergedMessages (m : Machine S B O) (c : A → B) (s : S) (a b : A)
    (h : c a = c b) (w : List A) :
    trace (encodeInput m c) s (a :: w) = trace (encodeInput m c) s (b :: w) := by
  rw [encodedTrace, encodedTrace]
  simp only [List.map_cons,h]
end CG
