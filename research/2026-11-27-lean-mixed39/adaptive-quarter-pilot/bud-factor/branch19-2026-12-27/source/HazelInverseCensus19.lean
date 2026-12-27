import HazelBranch19
import HazelLocalArrival35

/-! Exact inverse-parent necessary tests, independent of the untrusted
inverse search order and binary searches through ratio bins. These
tests do not certify a replacement cover; they establish when an actual
arrival cannot be omitted from that cover's finite parent census. -/
namespace Berstein.HazelInverseCensus19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.HazelBranch19
set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

/-- For a child ratio in [l,h], positive left/right widths in the
parent's normalized coordinates, and either canonical order, bound
the parent ratio. The orientation flag follows the numerical sw:
without swap, parent = child*left/right; with swap, parent =
left/(child*right). -/
theorem inverse_ratio_bounds {sw : Bool} {l h wl wh tl th w t s r : ℝ}
    (hl : 0<l) (hw : 0<wl) (ht : 0<tl)
    (hs : l≤s ∧ s≤h) (hW : wl≤w ∧ w≤wh) (hT : tl≤t ∧ t≤th)
    (hr : r = if sw then w/(s*t) else s*w/t) :
    (if sw then wl/(h*th) else l*wl/th) ≤ r ∧
      r ≤ (if sw then wh/(l*tl) else h*wh/tl) := by
  have hs0 := hl.trans_le hs.1
  have hw0 := hw.trans_le hW.1
  have ht0 := ht.trans_le hT.1
  have hh := hs0.trans_le hs.2
  have hwh := hw0.trans_le hW.2
  have hth := ht0.trans_le hT.2
  cases sw
  · simp only [Bool.false_eq_true,if_false] at hr ⊢
    rw [hr]
    have hlo : l*wl ≤ s*w := mul_le_mul hs.1 hW.1 hw.le hs0.le
    have hhi : s*w ≤ h*wh := mul_le_mul hs.2 hW.2 hw0.le hh.le
    exact ⟨(div_le_div_of_nonneg_right hlo hth.le).trans
      (div_le_div_of_nonneg_left (mul_nonneg hs0.le hw0.le) ht0 hT.2),
      (div_le_div_of_nonneg_right hhi ht0.le).trans
      (div_le_div_of_nonneg_left (mul_nonneg hh.le hwh.le) ht hT.1)⟩
  · simp only [if_true] at hr ⊢
    rw [hr]
    have hdlo : l*tl≤s*t := mul_le_mul hs.1 hT.1 ht.le hs0.le
    have hdhi : s*t≤h*th := mul_le_mul hs.2 hT.2 ht0.le hh.le
    exact ⟨(div_le_div_of_nonneg_right hW.1 (mul_pos hh hth).le).trans
      (div_le_div_of_nonneg_left hw0.le (mul_pos hs0 ht0) hdhi),
      (div_le_div_of_nonneg_right hW.2 (mul_pos hs0 ht0).le).trans
      (div_le_div_of_nonneg_left hwh.le (mul_pos hl ht) hdlo)⟩

/-- Closed intersections are kept, including equality at a ratio knot.
A parent bin can only be dropped on strict separation from the outer
necessary inverse bounds. -/
def inverseBinPossible (u v lo hi : Rat) : Bool := decide (u≤hi ∧ lo≤v)

theorem inverse_bin_retained {u v lo hi : Rat} {r : ℝ}
    (hu : (u:ℝ)≤r ∧ r≤(v:ℝ))
    (hl : (lo:ℝ)≤r ∧ r≤(hi:ℝ)) :
    inverseBinPossible u v lo hi=true := by
  apply decide_eq_true
  constructor
  · exact_mod_cast hu.1.trans hl.2
  · exact_mod_cast hl.1.trans hu.2

/-- Lower bound on a monitored parent rank, corresponding to the four
max terms in the inverse search. A cost-free move has no need to
descend to the child's chosen lower rank. -/
def minParentRank (fL fR digits charge child : Nat) : Nat :=
  max (max (fL+1) (fR+1)) (max (digits-3) (if charge=0 then 1 else child+charge))

theorem parent_rank_retained {r fL fR digits charge child : Nat}
    (hr : 0<r) (hL : fL<r) (hR : fR<r)
    (hd : digits≤min 8 (r+3))
    (hc : 0<charge → child≤r-charge)
    (hcharge : 0<charge → charge<r) :
    minParentRank fL fR digits charge child≤r := by
  unfold minParentRank
  simp only [max_le_iff]
  constructor
  · omega
  · constructor
    · omega
    · split
      · omega
      · have H := hc (by omega)
        have H' := hcharge (by omega)
        omega

/-- The rank test has no stronger premise than the first-rank donor
semantics. In particular the selected child atom may have a smaller
rank than the available lower-rank support, not necessarily equal to
it. -/
theorem actual_parent_rank {row : RowData} {d : TraceDonor} {r child : Nat}
    (hr : 0<r) (hf : follow row d<r)
    (hd : d.left.length+d.right.length≤min 8 (r+3))
    (hc : 0<cost row d → child≤r-cost row d)
    (hp : 0<cost row d → cost row d<r) :
    minParentRank (progress row.i d.left d.i).1 (progress row.j d.right d.j).1
      (d.left.length+d.right.length) (cost row d) child≤r := by
  unfold follow at hf
  exact parent_rank_retained hr (lt_of_le_of_lt (le_max_left _ _) hf)
    (lt_of_le_of_lt (le_max_right _ _) hf) hd hc hp

#print axioms inverse_ratio_bounds
#print axioms inverse_bin_retained
#print axioms parent_rank_retained
#print axioms actual_parent_rank
end Berstein.HazelInverseCensus19
