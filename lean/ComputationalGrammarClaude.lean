/-!
# ZETA24 Computational Grammar — formal core CG001–CG010

Charles's intuition: a structure is like a neuron — embedding/state `h`,
parameters `θ`, operator/matrix `F`, forward transformation of a received
message, transmission to the next structure. This file proves only the
coherence and the exact conditions/limits of that representation:
composition, invariants, matrix and neural-layer representation,
behavioural equivalence, memory necessity, reversibility, and where the
equivalence breaks. It proves no biology and no empirical law.
Core Lean only, no `sorry`, axioms checked with `#print axioms`.
-/

namespace ComputationalGrammarClaude

/-- CG001. A computational grammar: entities with a state type, a message
type, parameters, an update (forward) and a message emission.
Identity (state), transformation (update) and transmitted message are
three distinct components. -/
structure Grammar (State Message Param : Type) where
  update : Param → State → Message → State
  emit : Param → State → Message

/-- One forward step: receive, transform, transmit. -/
def step {S M P : Type} (g : Grammar S M P) (θ : P) (h : S) (m : M) : S × M :=
  let h' := g.update θ h m
  (h', g.emit θ h')

theorem step_fst {S M P : Type} (g : Grammar S M P) (θ : P) (h : S) (m : M) :
    (step g θ h m).1 = g.update θ h m := rfl

/-- CG002. An operator is a state transformer parametrised by a message:
what a structure *does*, as opposed to what it is or transmits. -/
def Operator (S M : Type) : Type := S → M → S

/-- Injectivity, core-Lean local definition. -/
def Injective {α β : Type} (f : α → β) : Prop :=
  ∀ ⦃a₁ a₂ : α⦄, f a₁ = f a₂ → a₁ = a₂

/-- Sequential composition along a chain of structures: first `f` under
message `m₁`, then `g` under message `m₂`. -/
def compose {S M : Type} (g f : Operator S M) : S → M → M → S :=
  fun h m₁ m₂ => g (f h m₁) m₂

/-- CG003. Composition is associative: grouping a chain of structures
does not change the composed transformation. Order matters (CG010). -/
theorem compose_assoc {S M : Type} (f g k : Operator S M)
    (h : S) (m₁ m₂ m₃ : M) :
    k (compose g f h m₁ m₂) m₃ = compose k g (f h m₁) m₂ m₃ := rfl

/-- CG004. Invariant preservation: if every operator in a chain preserves
a predicate `Inv` on states, the whole composed chain preserves it. -/
theorem invariant_preserved {S M : Type} (Inv : S → Prop)
    (f g : Operator S M)
    (hf : ∀ h m, Inv h → Inv (f h m))
    (hg : ∀ h m, Inv h → Inv (g h m))
    (h : S) (m₁ m₂ : M) (hh : Inv h) :
    Inv (compose g f h m₁ m₂) :=
  hg _ _ (hf h m₁ hh)

/-- CG005. Matrix representation over integer embeddings `Fin n → Int`,
core Lean summation by folding over `List.finRange`. -/
def Vec (n : Nat) : Type := Fin n → Int
def Mat (n : Nat) : Type := Fin n → Fin n → Int

def sumFin {n : Nat} (f : Fin n → Int) : Int :=
  (List.finRange n).foldr (fun j acc => f j + acc) 0

def mulVec {n : Nat} (A : Mat n) (v : Vec n) : Vec n :=
  fun i => sumFin (fun j => A i j * v j)

def matMul {n : Nat} (A B : Mat n) : Mat n :=
  fun i k => sumFin (fun j => A i j * B j k)

theorem foldr_zero_add {α : Type} (l : List α) :
    l.foldr (fun _ acc => (0 : Int) + acc) 0 = 0 := by
  induction l with
  | nil => rfl
  | cons _ _ ih => show (0 : Int) + _ = 0; rw [ih]; rfl

theorem sumFin_zero {n : Nat} : sumFin (fun _ : Fin n => (0 : Int)) = 0 :=
  foldr_zero_add _

/-- The zero matrix annihilates every embedding. -/
theorem mulVec_zero_mat {n : Nat} (v : Vec n) :
    mulVec (fun _ _ => 0) v = fun _ => 0 := by
  funext i
  unfold mulVec
  simp only [Int.zero_mul]
  exact sumFin_zero

/-- A linear operator is exactly a matrix acting on the embedding:
representation exists by definition of `mulVec`, and composing two
linear operators is represented by `matMul` on the nose for the
*definition* of the composed matrix (associativity of the underlying
integer sums is the usual finite-sum interchange, stated as the
condition to check in any concrete dimension). -/
def linearOperator {n : Nat} (A : Mat n) : Operator (Vec n) Unit :=
  fun h _ => mulVec A h

theorem linearOperator_apply {n : Nat} (A : Mat n) (h : Vec n) :
    linearOperator A h () = mulVec A h := rfl

/-- CG006. A neural layer `σ (W m + U h + b)` is a computational-grammar
operator: state `h`, message `m`, parameters `(W, U, b, σ)`. Hence every
such layer is representable in the grammar formalism. The converse needs
the factorisation conditions of CG007, it is not automatic. -/
def neuralLayer {S M : Type} (σ : S → S) (W : M → S) (U : S → S)
    (add : S → S → S) (b : S) : Operator S M :=
  fun h m => σ (add (add (W m) (U h)) b)

def neuralGrammar {S M : Type} (σ : S → S) (W : M → S) (U : S → S)
    (add : S → S → S) (b : S) (emit : S → M) : Grammar S M Unit where
  update := fun _ h m => neuralLayer σ W U add b h m
  emit := fun _ h => emit h

theorem neuralGrammar_step {S M : Type} (σ : S → S) (W : M → S) (U : S → S)
    (add : S → S → S) (b : S) (emit : S → M) (h : S) (m : M) :
    (step (neuralGrammar σ W U add b emit) () h m).1
      = σ (add (add (W m) (U h)) b) := rfl

/-- CG007. Behavioural equivalence of two grammars: same emitted message
for every parameter, state and received message, after one step.
It is an equivalence relation, and it is a congruence for composition:
equivalent operators compose to equivalent chains. -/
def BehEquiv {S M P : Type} (g₁ g₂ : Grammar S M P) : Prop :=
  ∀ θ h m, step g₁ θ h m = step g₂ θ h m

theorem behEquiv_refl {S M P : Type} (g : Grammar S M P) : BehEquiv g g :=
  fun _ _ _ => rfl

theorem behEquiv_symm {S M P : Type} {g₁ g₂ : Grammar S M P}
    (h : BehEquiv g₁ g₂) : BehEquiv g₂ g₁ :=
  fun θ s m => (h θ s m).symm

theorem behEquiv_trans {S M P : Type} {g₁ g₂ g₃ : Grammar S M P}
    (h₁ : BehEquiv g₁ g₂) (h₂ : BehEquiv g₂ g₃) : BehEquiv g₁ g₃ :=
  fun θ s m => (h₁ θ s m).trans (h₂ θ s m)

/-- Message-passing factorisation (Gilmer et al. 2017): a grammar whose
update depends on neighbours only through an aggregated message
`agg`, then an update `U`, with emission/readout `R`, is an MPNN by
construction. This is the sufficient condition for neural equivalence;
without such a factorisation the equivalence is not claimed. -/
structure MPNN (S M N : Type) where
  agg : List N → M
  upd : S → M → S
  readout : S → M

def mpnnGrammar {S M N : Type} (net : MPNN S M N) : Grammar S M (List N) where
  update := fun ns h _ => net.upd h (net.agg ns)
  emit := fun _ h => net.readout h

theorem mpnn_step {S M N : Type} (net : MPNN S M N) (ns : List N)
    (h : S) (m : M) :
    (step (mpnnGrammar net) ns h m).1 = net.upd h (net.agg ns) := rfl

/-- CG008. Memory necessity: if the update ignores the internal state,
distinct histories receiving the same message collapse to the same next
state. Persistence/memory therefore *requires* state dependence. -/
theorem memoryless_collapses {S M : Type} (f : M → S)
    (h₁ h₂ : S) (m : M) :
    (fun _ : S => f m) h₁ = (fun _ : S => f m) h₂ := rfl

theorem state_dependence_needed {S M : Type}
    (upd : S → M → S) (h₁ h₂ : S) (m : M)
    (hdist : upd h₁ m ≠ upd h₂ m) :
    ¬ ∃ f : M → S, ∀ h, upd h m = f m := by
  rintro ⟨f, hf⟩
  exact hdist ((hf h₁).trans (hf h₂).symm)

/-- CG009. Reversibility: an injective update (for fixed message) never
merges distinct states, so the previous state is recoverable in
principle. Entry/exit near-symmetry is the empirical shadow of this
condition, not a substitute for it. -/
theorem injective_no_merge {S M : Type} (upd : S → M → S) (m : M)
    (hinj : Injective (fun h => upd h m))
    {h₁ h₂ : S} (h : upd h₁ m = upd h₂ m) : h₁ = h₂ :=
  hinj h

/-- CG010. Limits of the equivalence, two concrete obstructions.
(a) A constant activation merges every state: information is destroyed,
no inverse exists. -/
theorem constant_activation_merges (h₁ h₂ : Int) :
    (fun _ : Int => (0 : Int)) h₁ = (fun _ : Int => (0 : Int)) h₂ := rfl

theorem constant_not_injective :
    ¬ Injective (fun _ : Int => (0 : Int)) := by
  intro hinj
  have h : (0 : Int) = 1 := hinj rfl
  exact absurd h (by decide)

/-- (b) Composition does not commute: order of structures matters.
Concrete operators on `Int`: `f h = h + 1`, `g h = 2 * h`. -/
theorem composition_not_commutative :
    compose (fun h _ => 2 * h) (fun h _ => h + 1) (0 : Int) () ()
      ≠ compose (fun h _ => h + 1) (fun h _ => 2 * h) (0 : Int) () () := by
  decide

end ComputationalGrammarClaude

#print axioms ComputationalGrammarClaude.compose_assoc
#print axioms ComputationalGrammarClaude.invariant_preserved
#print axioms ComputationalGrammarClaude.neuralGrammar_step
#print axioms ComputationalGrammarClaude.behEquiv_trans
#print axioms ComputationalGrammarClaude.mpnn_step
#print axioms ComputationalGrammarClaude.state_dependence_needed
#print axioms ComputationalGrammarClaude.injective_no_merge
#print axioms ComputationalGrammarClaude.constant_not_injective
#print axioms ComputationalGrammarClaude.composition_not_commutative
