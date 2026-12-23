import RightGuardPad
import GuardSplice20

/-! A growing symmetric block has a growing margin of twos on each side.
A comparison window which crosses a slot boundary sees identical twos on
both its actual and reference sides. No seam bans on the copied core. -/
namespace Berstein.RightProtectedSplice
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases
open Berstein.ProtectedRightGuard

def radius (C k : Nat) : Nat := C+6+12*k
def start (C k : Nat) : Nat := 13*k*k+(2*C+2)*k
def mark (C k : Nat) : Nat := start C k + (k+1) + radius C k

theorem start_succ (C k : Nat) :
    start C (k+1) = start C k + (2*radius C k+2*(k+1)+1) := by
  unfold start radius
  ring

theorem strict_start (C : Nat) : StrictMono (start C) := by
  apply strictMono_nat_of_lt_succ
  intro k
  rw [start_succ]
  omega

theorem self_le_start (C k : Nat) : k ≤ start C k := by
  unfold start
  have h := Nat.mul_le_mul_right k (show 1 ≤ 2*C+2 by omega)
  omega

theorem mark_in_slot (C k : Nat) :
    start C k ≤ mark C k ∧ mark C k < start C (k+1) := by
  rw [start_succ]
  unfold mark
  omega

theorem exists_owner (C n : Nat) : ∃ k, n < start C (k+1) :=
  ⟨n, lt_of_lt_of_le (by omega) (self_le_start C (n+1))⟩

def owner (C n : Nat) : Nat := Nat.find (exists_owner C n)

theorem owner_interval (C n : Nat) :
    start C (owner C n) ≤ n ∧ n < start C (owner C n+1) := by
  refine ⟨?_, Nat.find_spec (exists_owner C n)⟩
  cases he : owner C n with
  | zero => simp [start]
  | succ k =>
    have h : k < Nat.find (exists_owner C n) := by change k < owner C n; omega
    exact le_of_not_gt (Nat.find_min (exists_owner C n) h)

theorem owner_unique (C n k : Nat) (l : start C k ≤ n) (r : n < start C (k+1)) :
    owner C n = k := by
  have h := owner_interval C n
  rcases lt_trichotomy (owner C n) k with p | p | p
  · have m := (strict_start C).monotone (show owner C n+1 ≤ k by omega)
    omega
  · exact p
  · have m := (strict_start C).monotone (show k+1 ≤ owner C n by omega)
    omega

theorem late_owner (C n R : Nat) (h : start C R ≤ n) : R ≤ owner C n := by
  by_contra! z
  have M := (strict_start C).monotone (show owner C n+1 ≤ R by omega)
  have H := (owner_interval C n).2
  omega

def ref (C : Nat) (u v : Nat → PartialQuotient) (k : Nat) : Int → PartialQuotient :=
  rooted (padAt u (radius C k)) (padAt v (radius C k))

def splice (C : Nat) (u v : Nat → PartialQuotient) (n : Nat) : PartialQuotient :=
  ref C u v (owner C n) ((n : Int)-mark C (owner C n))

theorem splice_digits (C : Nat) (u v : Nat → PartialQuotient)
    (hu : ∀ i, (u i).val ≤ 3) (hv : ∀ i, (v i).val ≤ 3) :
    ∀ n, (splice C u v n).val ≤ 3 :=
  fun _ => rooted_digits _ _ (padAt_digits u hu _) (padAt_digits v hv _) _

theorem ref_padding (C : Nat) (u v : Nat → PartialQuotient) (k : Nat) (z : Int)
    (h : z < -(radius C k : Int) ∨ (radius C k : Int) < z) :
    ref C u v k z = two := by
  unfold ref rooted
  rcases h with l | r
  · rw [if_pos (by omega),padAt,if_neg (by omega)]
  · rw [if_neg (by omega),if_neg (by omega),padAt,if_neg (by omega)]

theorem ref_agrees (C : Nat) (u v : Nat → PartialQuotient) (k : Nat) (z : Int)
    (zl : -(radius C k : Int) ≤ z) (zr : z ≤ (radius C k : Int)) :
    ref C u v k z = rooted u v z := by
  unfold ref rooted
  split
  · rw [padAt,if_pos (by omega)]
  split
  · rfl
  · rw [padAt,if_pos (by omega)]

/-- A radius-R neighborhood at a sufficiently late n is identical to
that of n's own padded reference, even while it meets a neighboring slot. -/
theorem near_ref (C : Nat) (u v : Nat → PartialQuotient) (n R q : Nat)
    (hn : start C R+R ≤ n) (ql : n ≤ q+R) (qr : q ≤ n+R) :
    splice C u v q = ref C u v (owner C n) ((q : Int)-mark C (owner C n)) := by
  let k := owner C n
  let h := owner C q
  have K : start C k ≤ n ∧ n < start C (k+1) := owner_interval C n
  have H : start C h ≤ q ∧ q < start C (h+1) := owner_interval C q
  have kR : R ≤ k := late_owner C n R (by omega)
  have hR : R ≤ h := late_owner C q R (by omega)
  change ref C u v h ((q : Int)-mark C h) = ref C u v k ((q : Int)-mark C k)
  rcases lt_trichotomy h k with g | g | g
  · have m : start C (h+1) ≤ start C k := (strict_start C).monotone (by omega)
    have q0 : q < start C k := by omega
    have q1 : start C (h+1) ≤ q+R := by omega
    rw [ref_padding C u v h _ (Or.inr (by rw [start_succ] at q1; unfold mark; omega)),
        ref_padding C u v k _ (Or.inl (by unfold mark; omega))]
  · rw [g]
  · have m : start C (k+1) ≤ start C h := (strict_start C).monotone (by omega)
    have q0 : start C (k+1) ≤ q := by omega
    have q1 : q < start C h+R := by omega
    rw [ref_padding C u v h _ (Or.inl (by unfold mark; omega)),
        ref_padding C u v k _ (Or.inr (by rw [start_succ] at q0; unfold mark; omega))]

/-- Convert an integer-centered reference window to the existing finite-backward
and infinite-forward prefix comparisons. -/
theorem matches_of_near (z : Nat → PartialQuotient) (a : Int → PartialQuotient)
    (n R : Nat) (hn : R ≤ n) (c : Int)
    (h : ∀ j : Int, -(R : Int) ≤ j → j ≤ R → z ((n+j).toNat) = a (c+j)) :
    Berstein.Splice20.Matches z n R (a c) (outwardLeft a c) (outwardRight a c) := by
  refine ⟨?_,?_,?_⟩
  · simpa using h 0 (by omega) (by omega)
  · apply List.map_congr_left
    intro i hi
    have hi' : i < R := List.mem_range.mp hi
    have H := h (-((i : Int)+1)) (by omega) (by omega)
    have E : ((n : Int)+(-((i : Int)+1))).toNat = n-1-i := by omega
    rw [E] at H
    simpa [Berstein.Splice20.backward,outwardLeft, sub_eq_add_neg, add_comm, add_left_comm, add_assoc] using H
  · apply List.map_congr_left
    intro i hi
    have hi' : i < R := List.mem_range.mp hi
    have H := h ((i : Int)+1) (by omega) (by omega)
    have E : ((n : Int)+((i : Int)+1)).toNat = n+1+i := by omega
    rw [E] at H
    simpa [Berstein.Splice20.forward,outwardRight, Nat.add_comm,Nat.add_left_comm,Nat.add_assoc] using H

theorem matches_ref (C : Nat) (u v : Nat → PartialQuotient) (n R : Nat)
    (hn : start C R+R ≤ n) :
    let k := owner C n
    let c := (n : Int)-mark C k
    let a := ref C u v k
    Berstein.Splice20.Matches (splice C u v) n R (a c)
      (outwardLeft a c) (outwardRight a c) := by
  dsimp only
  apply matches_of_near _ _ _ _ (by omega)
  intro j jl jr
  have eq : ((((n : Int)+j).toNat : Nat) : Int) = (n : Int)+j := Int.toNat_of_nonneg (by omega)
  have H := near_ref C u v n R ((n+j).toNat) hn (by omega) (by omega)
  rw [H,eq]
  congr 1
  omega

theorem matches_mark (C : Nat) (u v : Nat → PartialQuotient) (k R : Nat)
    (hR : R ≤ radius C k) :
    Berstein.Splice20.Matches (splice C u v) (mark C k) R three u v := by
  have mk := mark_in_slot C k
  have M : Berstein.Splice20.Matches (splice C u v) (mark C k) R ((rooted u v) 0)
      (outwardLeft (rooted u v) 0) (outwardRight (rooted u v) 0) := by
    apply matches_of_near _ _ _ _ (by unfold mark; omega)
    intro j jl jr
    let q := ((mark C k : Int)+j).toNat
    have eq : (q : Int) = (mark C k : Int)+j := Int.toNat_of_nonneg (by unfold mark; omega)
    have qslot : start C k ≤ q ∧ q < start C (k+1) := by
      rw [start_succ]
      unfold mark at eq
      omega
    have o := owner_unique C q k qslot.1 qslot.2
    change ref C u v (owner C q) ((q : Int)-mark C (owner C q)) = rooted u v (0+j)
    rw [o,eq,show (mark C k : Int)+j-mark C k = j by omega,zero_add]
    exact ref_agrees C u v k j (by omega) (by omega)
  simpa [rooted,out_left,out_right] using M

#print axioms near_ref
#print axioms matches_ref
#print axioms matches_mark
end Berstein.RightProtectedSplice
