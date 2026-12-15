import Distributed
namespace CG
variable {V X Y A O S : Type}

-- CG07. A vertex represents an ambiguity that has already occurred.
def trim (e : V → V → Bool) (xs : List V) :=
  xs.filter (fun x => xs.any (e x))

def core (e : V → V → Bool) : Nat → List V → List V
  | 0, xs => xs
  | n+1, xs => core e n (trim e xs)

theorem trimmed (e : V → V → Bool) (xs : List V) (x : V) :
    x ∈ trim e xs ↔ x ∈ xs ∧ ∃ y ∈ xs, e x y = true := by
  simp [trim,List.any_eq_true]

theorem fixedCore (e : V → V → Bool) (n : Nat) (xs : List V)
    (bound : xs.length ≤ n) : trim e (core e n xs) = core e n xs := by
  induction n generalizing xs with
  | zero =>
    have : xs = [] := by simpa using bound
    simp [this,core,trim]
  | succ n ih =>
    by_cases h : trim e xs = xs
    · have stay : ∀ k, core e k xs = xs := by
        intro k
        induction k with
        | zero => rfl
        | succ k hk => rw [core,h,hk]
      rw [stay,h]
    · have sub : (trim e xs).Sublist xs := List.filter_sublist
      have lt := sub.length_le
      have ne : (trim e xs).length ≠ xs.length := fun eq => h (sub.eq_of_length eq)
      rw [core]
      exact ih _ (by omega)

theorem survives (e : V → V → Bool) (path : Nat → V)
    (edge : ∀ i, e (path i) (path (i+1)) = true) (n : Nat)
    (xs : List V) (inside : ∀ i, path i ∈ xs) :
    ∀ i, path i ∈ core e n xs := by
  induction n generalizing xs with
  | zero => exact inside
  | succ n ih =>
    rw [core]
    exact ih _ (fun i => (trimmed e xs _).mpr ⟨inside i, path (i+1), inside _,edge i⟩)

theorem perpetual (e : V → V → Bool) (xs : List V) (cover : ∀ x, x ∈ xs) (x : V) :
    x ∈ core e xs.length xs ↔
    ∃ p : Nat → V, p 0 = x ∧ ∀ i, e (p i) (p (i+1)) = true := by
  classical
  constructor
  · intro hx
    let L := core e xs.length xs
    have fix : trim e L = L := fixedCore e _ _ (Nat.le_refl _)
    have step : ∀ a : {z // z ∈ L}, ∃ b : {z // z ∈ L}, e a.val b.val = true := by
      intro a
      have h : a.val ∈ trim e L := by rw [fix]; exact a.property
      obtain ⟨_,b,hb,he⟩ := (trimmed e L _).mp h
      exact ⟨⟨b,hb⟩,he⟩
    let p : Nat → {z // z ∈ L} := Nat.rec ⟨x,hx⟩ (fun _ a => (step a).choose)
    exact ⟨fun i => (p i).val, rfl, fun i => (step (p i)).choose_spec⟩
  · rintro ⟨p,h,he⟩
    rw [← h]
    exact survives e p he xs.length xs (fun i => cover _) 0

-- CG04. Differences between solutions are constant on each observed component.
theorem componentFreedom (E : V → V → Prop) (p q : V → Int) :
    (∀ i j, E i j → p i - p j = q i - q j) ↔
    (∀ i j, Linked E i j → q i - p i = q j - p j) := by
  constructor
  · intro h i j hj
    induction hj with
    | root => rfl
    | @extend a b _ edge ih =>
      rcases edge with l | l
      · have := h a b l
        omega
      · have := h b a l
        omega
  · intro h i j e
    have := h i j (.extend .root (.inl e))
    omega

-- CG12. A single policy must satisfy all contexts sharing a code.
theorem admissible (c : X → Y) (ok : X → A → Prop) :
    (∃ d : Y → A, ∀ x, ok x (d (c x))) ↔
    ∀ y, ∃ a, ∀ x, c x = y → ok x a := by
  constructor
  · rintro ⟨d,h⟩ y
    exact ⟨d y,fun x e => e ▸ h x⟩
  · intro h
    exact ⟨fun y => (h y).choose,fun x => (h (c x)).choose_spec x rfl⟩

theorem translate (c : X → Y) (goal : X → A) (fallback : A) :
    (∃ d : Y → A, ∀ x, d (c x) = goal x) ↔
    ∀ x z, c x = c z → goal x = goal z := by
  classical
  constructor
  · rintro ⟨d,h⟩ x z e
    rw [← h, ← h, e]
  · intro h
    apply (admissible c (fun x a => a = goal x)).mpr
    intro y
    by_cases hy : ∃ z, c z = y
    · obtain ⟨z,hz⟩ := hy
      exact ⟨goal z,fun x hx => h _ _ (hz.trans hx.symm)⟩
    · exact ⟨fallback, fun x hx => (hy ⟨x,hx⟩).elim⟩

theorem traceSize (m : Machine S A O) (s : S) (w : List A) :
    (trace m s w).length = w.length := by
  induction w generalizing s with
  | nil => rfl
  | cons a w ih => simp [trace,ih]

theorem unboundedLengths (m : Machine S A O) (s : S) (a : A) (n k : Nat)
    (h : trace m s (List.replicate n a) = trace m s (List.replicate k a)) : n = k := by
  have hh := congrArg List.length h
  simpa only [traceSize,List.length_replicate] using hh

theorem latentChange (m : Machine S A O) (s : S) (a : A) (silent : O)
    (h : m.emit s a = silent) :
    (∃ w, trace m s (a :: w) ≠ silent :: trace m s w) ↔
    Future m (m.step s a) ≠ Future m s := by
  simp only [trace,h,List.cons.injEq,true_and,Future]
  constructor
  · rintro ⟨w,hw⟩ e
    exact hw (congrArg (List.cons silent) (congrFun e w))
  · intro ne
    apply Classical.byContradiction
    intro hn
    apply ne
    funext w
    apply Classical.byContradiction
    intro he
    exact hn ⟨w,fun e => he (List.cons.inj e).2⟩

-- CG15/16: context can only be omitted under invariance.
theorem contextFree (g : X → Y → A) (y₀ : Y) :
    (∃ h : X → A, ∀ x y, h x = g x y) ↔ ∀ x y z, g x y = g x z := by
  constructor
  · rintro ⟨h,hh⟩ x y z
    exact (hh x y).symm.trans (hh x z)
  · intro h
    exact ⟨fun x => g x y₀,fun x y => h x y₀ y⟩

-- CG23/27: two distinct latent factorizations when a silent output exists.
theorem gateAmbiguity (f : X → Bool) (x : X) (hx : f x = false) :
    ∃ r p r' p' : X → Bool, r ≠ r' ∧ p ≠ p' ∧
      (∀ a, (r a && p a) = f a) ∧ (∀ a, (r' a && p' a) = f a) := by
  have ne : f ≠ (fun _ => true) := by
    intro h
    have := congrFun h x
    simp [hx] at this
  exact ⟨f,fun _ => true,fun _ => true,f,ne,Ne.symm ne,by simp,by simp⟩

-- CG07: finite survival is exactly pruning membership on a covering list.
def Walk (e : V → V → Bool) : Nat → V → Prop
  | 0, _ => True
  | n+1, x => ∃ y, e x y = true ∧ Walk e n y

theorem walkShorter (e : V → V → Bool) (n : Nat) (x : V)
    (h : Walk e (n+1) x) : Walk e n x := by
  induction n generalizing x with
  | zero => trivial
  | succ n ih =>
    obtain ⟨y,edge,tail⟩ := h
    exact ⟨y,edge,ih y tail⟩

theorem coreStep (e : V → V → Bool) (xs : List V) (n : Nat) :
    core e (n+1) xs = trim e (core e n xs) := by
  induction n generalizing xs with
  | zero => rfl
  | succ n ih => exact ih (trim e xs)

theorem walkCore (e : V → V → Bool) (xs : List V) (cover : ∀ x, x ∈ xs)
    (n : Nat) (x : V) : x ∈ core e n xs ↔ Walk e n x := by
  induction n generalizing x with
  | zero => exact ⟨fun _ => True.intro,fun _ => cover x⟩
  | succ n ih =>
    rw [coreStep,trimmed]
    constructor
    · rintro ⟨_,y,hy,edge⟩
      exact ⟨y,edge,(ih y).mp hy⟩
    · intro h
      have hx := (ih x).mpr (walkShorter e n x h)
      obtain ⟨y,edge,tail⟩ := h
      exact ⟨hx,y,(ih y).mpr tail,edge⟩

theorem finiteHorizon (e : V → V → Bool) (xs : List V) (cover : ∀ x, x ∈ xs) (x : V) :
    Walk e xs.length x ↔ ∃ p : Nat → V, p 0 = x ∧ ∀ i, e (p i) (p (i+1)) = true := by
  rw [← walkCore e xs cover]
  exact perpetual e xs cover x
end CG
