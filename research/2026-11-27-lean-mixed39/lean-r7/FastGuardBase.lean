import GuardSpliceRealization20

/-! The same radius-20 guard tree, using unreduced integer pairs only
inside continued-fraction boxes. The rational reader and semantics are
unchanged. This avoids reducing hundreds of intermediate rationals in a
single kernel replay of the W13 bulk guard. -/
namespace Berstein.FastGuard
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases
open Berstein.UnrestrictedTail Berstein.Splice20

abbrev Pair := Nat × Nat

def interpret (x : Pair) : ℚ := (x.1 : ℚ) / x.2

def shift (a : PartialQuotient) (x : Pair) : Pair :=
  (x.2,a.val*x.2+x.1)

theorem shift_pos (a : PartialQuotient) (x : Pair) (h : 0 < x.2) :
    0 < (shift a x).2 :=
  (Nat.mul_pos a.property h).trans_le (Nat.le_add_right _ _)

theorem shift_interp (a : PartialQuotient) (x : Pair) (hx : 0 < x.2) :
    interpret (shift a x) = 1 / ((a.val : ℚ) + interpret x) := by
  have p2 : (0 : ℚ) < x.2 := by exact_mod_cast hx
  have p1 : (0 : ℚ) < a.val := by exact_mod_cast a.property
  have px : (0 : ℚ) ≤ x.1 := by positivity
  have hd : (0 : ℚ) < (a.val : ℚ)*x.2+x.1 := add_pos_of_pos_of_nonneg (mul_pos p1 p2) px
  have ht : (0 : ℚ) < (a.val : ℚ) + (x.1 : ℚ)/x.2 :=
    add_pos_of_pos_of_nonneg p1 (div_nonneg px p2.le)
  simp only [shift,interpret,Nat.cast_add,Nat.cast_mul]
  field_simp [p2.ne',hd.ne',ht.ne']

def boxPairs : Word → Pair × Pair
  | [] => ⟨(1,4),(4,5)⟩
  | a::w =>
    let b := boxPairs w
    (shift a b.2,shift a b.1)

theorem box_pos (w : Word) : 0 < (boxPairs w).1.2 ∧ 0 < (boxPairs w).2.2 := by
  induction w with
  | nil => decide
  | cons a w ih => exact ⟨shift_pos a _ ih.2,shift_pos a _ ih.1⟩

theorem box_interp (w : Word) :
    ⟨interpret (boxPairs w).1,interpret (boxPairs w).2⟩ =
      CFPrefixBounds.enclose w releaseBox := by
  induction w with
  | nil => rfl
  | cons a w ih =>
    simp only [boxPairs,CFPrefixBounds.enclose,CFPrefixBounds.step,
      shift_interp a _ (box_pos w).1,shift_interp a _ (box_pos w).2]
    rw [← ih]

def fastBox (l r : Word) (center cap : ℚ) : Bool :=
  let a := (boxPairs l).2
  let b := (boxPairs r).2
  let h := cap-center
  decide (((a.1*b.2+b.1*a.2 : ℕ) : Int) * h.den ≤ h.num * (a.2*b.2 : ℕ))

theorem fastBox_eq (l r : Word) (center cap : ℚ) :
    fastBox l r center cap = checkBox l r center cap := by
  let a := (boxPairs l).2
  let b := (boxPairs r).2
  let h := cap-center
  have ap : (0 : ℚ) < a.2 := by exact_mod_cast (box_pos l).2
  have bp : (0 : ℚ) < b.2 := by exact_mod_cast (box_pos r).2
  have hp : (0 : ℚ) < h.den := by exact_mod_cast h.den_pos
  have num : (h.num : ℚ) / h.den = h := h.num_div_den
  unfold fastBox checkBox
  apply Bool.eq_iff_iff.mpr
  simp only [decide_eq_true_eq, ← box_interp]
  change (((a.1*b.2+b.1*a.2 : ℕ) : Int) * h.den ≤ h.num * (a.2*b.2 : ℕ)) ↔
    center + interpret a + interpret b ≤ cap
  have eq : interpret a + interpret b =
      ((a.1 : ℚ)*b.2+(b.1 : ℚ)*a.2)/((a.2 : ℚ)*b.2) := by
    unfold interpret
    field_simp [ap.ne',bp.ne']
  have hh : center + interpret a + interpret b ≤ cap ↔ interpret a + interpret b ≤ h := by
    dsimp [h]; constructor <;> intro j <;> linarith
  rw [hh,eq]
  conv_rhs => rw [← num, div_le_div_iff₀ (mul_pos ap bp) hp]
  exact_mod_cast Iff.rfl

def checkFast (radius : ℕ) (impossible : Word → Word → Bool) (center cap : ℚ)
    (l r : Word) : GuardTree.Tree → Bool
  | .leaf => impossible l r || fastBox l r center cap
  | .left a b c => decide (l.length < radius) &&
      (checkFast radius impossible center cap (l ++ [one]) r a &&
      (checkFast radius impossible center cap (l ++ [two]) r b &&
       checkFast radius impossible center cap (l ++ [three]) r c))
  | .right a b c => decide (r.length < radius) &&
      (checkFast radius impossible center cap l (r ++ [one]) a &&
      (checkFast radius impossible center cap l (r ++ [two]) b &&
       checkFast radius impossible center cap l (r ++ [three]) c))

theorem checkFast_eq (radius : ℕ) (impossible : Word → Word → Bool) (center cap : ℚ)
    (tree : GuardTree.Tree) (l r : Word) :
    checkFast radius impossible center cap l r tree = check radius impossible center cap l r tree := by
  induction tree generalizing l r with
  | leaf => simp [checkFast,check,fastBox_eq]
  | left a b c iha ihb ihc => simp only [checkFast,check,iha,ihb,ihc]
  | right a b c iha ihb ihc => simp only [checkFast,check,iha,ihb,ihc]

def replayFast (p : Profile) (center : Option Int) (enc : String) : Bool :=
  match decode enc with
  | none => false
  | some t => checkFast 20 (impossible p center) 3 p.cap [] [] t

theorem replayFast_eq (p : Profile) (center : Option Int) (enc : String) :
    replayFast p center enc = replay p center enc := by
  cases ht : decode enc <;> simp [replayFast,replay,ht,checkFast_eq]


#print axioms fastBox_eq
#print axioms replayFast_eq
end Berstein.FastGuard
