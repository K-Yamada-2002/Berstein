import TernaryAnnulusGlue

namespace Berstein.TernaryAnnulus
open Berstein.QBounds

/-- An untrusted expression for a normalized overlap: the coefficient
parameters have enclosures, and t is the scale variable. -/
inductive ScaleExpr where
  | time
  | coeff (i : Nat)
  | rat (q : ℚ)
  | add (a b : ScaleExpr)
  | sub (a b : ScaleExpr)
  | mul (a b : ScaleExpr)
  | div (a b : ScaleExpr)

namespace ScaleExpr

noncomputable def value (v : Nat → ℝ) (t : ℝ) : ScaleExpr → ℝ
  | .time => t
  | .coeff i => v i
  | .rat q => q
  | .add a b => value v t a + value v t b
  | .sub a b => value v t a - value v t b
  | .mul a b => value v t a * value v t b
  | .div a b => value v t a / value v t b

def enclose (D : Nat → QBounds) (T : QBounds) : ScaleExpr → Option QBounds
  | .time => some T
  | .coeff i => some (D i)
  | .rat q => some (point q)
  | .add a b => do return (← enclose D T a).add (← enclose D T b)
  | .sub a b => do return (← enclose D T a).sub (← enclose D T b)
  | .mul a b => do return (← enclose D T a).mul (← enclose D T b)
  | .div a b => do checkedDiv (← enclose D T a) (← enclose D T b)

theorem enclose_sound {D : Nat → QBounds} {T C : QBounds} {v : Nat → ℝ} {t : ℝ}
    (d : ∀ i, (D i).mem (v i)) (ht : T.mem t) (e : ScaleExpr)
    (ok : enclose D T e = some C) : C.mem (e.value v t) := by
  induction e generalizing C with
  | time =>
    have h : T = C := Option.some.inj ok
    exact h ▸ ht
  | coeff i =>
    have h : D i = C := Option.some.inj ok
    exact h ▸ d i
  | rat q =>
    have h : point q = C := Option.some.inj ok
    exact h ▸ point_sound q
  | add a b iha ihb | sub a b iha ihb | mul a b iha ihb | div a b iha ihb =>
    cases ha : enclose D T a with
    | none => simp [enclose,ha] at ok
    | some A =>
      cases hb : enclose D T b with
      | none => simp [enclose,ha,hb] at ok
      | some B =>
        have va := iha ha
        have vb := ihb hb
        simp [enclose,ha,hb] at ok
        first
        | exact ok ▸ add_sound A B _ _ va vb
        | exact ok ▸ sub_sound A B _ _ va vb
        | exact ok ▸ mul_sound A B _ _ va vb
        | exact checkedDiv_sound A B C _ _ va vb ok

def loHalf (T : QBounds) : QBounds := ⟨T.lo,(T.lo+T.hi)/2⟩
def hiHalf (T : QBounds) : QBounds := ⟨(T.lo+T.hi)/2,T.hi⟩

theorem half_mem {T : QBounds} {t : ℝ} (h : T.mem t) :
    (loHalf T).mem t ∨ (hiHalf T).mem t := by
  by_cases le : t ≤ (((T.lo+T.hi)/2 : ℚ) : ℝ)
  · exact .inl ⟨h.1,le⟩
  · exact .inr ⟨(lt_of_not_ge le).le,h.2⟩

def tryPositive (D : Nat → QBounds) (T : QBounds) (e : ScaleExpr) : Bool :=
  match e.enclose D T with
  | none => false
  | some V => V.positiveTest

def positive (D : Nat → QBounds) (T : QBounds) (e : ScaleExpr) : Nat → Bool
  | 0 => tryPositive D T e
  | n+1 => tryPositive D T e || (positive D (loHalf T) e n && positive D (hiHalf T) e n)

theorem tryPositive_sound {D : Nat → QBounds} {T : QBounds} {v : Nat → ℝ} {t : ℝ}
    (d : ∀ i, (D i).mem (v i)) (ht : T.mem t) (e : ScaleExpr)
    (ok : tryPositive D T e = true) : 0 < e.value v t := by
  cases h : e.enclose D T with
  | none => simp [tryPositive,h] at ok
  | some V => exact positiveTest_sound V _ (enclose_sound d ht e h) (by simpa [tryPositive,h] using ok)

theorem positive_sound {D : Nat → QBounds} {T : QBounds} {v : Nat → ℝ} {t : ℝ}
    (d : ∀ i, (D i).mem (v i)) (ht : T.mem t) (e : ScaleExpr) (n : Nat)
    (ok : positive D T e n = true) : 0 < e.value v t := by
  induction n generalizing T with
  | zero => exact tryPositive_sound d ht e ok
  | succ n ih =>
    rcases Bool.or_eq_true_iff.mp ok with simple | split
    · exact tryPositive_sound d ht e simple
    · have branches := Bool.and_eq_true_iff.mp split
      rcases half_mem ht with lhs | rhs
      · exact ih lhs branches.1
      · exact ih rhs branches.2

#print axioms positive_sound
end ScaleExpr
end Berstein.TernaryAnnulus
