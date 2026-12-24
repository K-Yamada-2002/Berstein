import HazelTraceSound

namespace Berstein.AdaptiveHazelTraceCheck
open Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudCoverTree
open Berstein.AdaptiveWidthGeometry

def childId (row : RowData) (d : TraceDonor) (k : Int) :=
  rowId k d.i d.j (actualParity row d)

noncomputable def nextShapeL (d : TraceDonor) (a b : ℝ) (k : Int) : ℝ :=
  if k<0 then wordImage d.left.reverse a else wordImage d.right.reverse b
noncomputable def nextShapeR (d : TraceDonor) (a b : ℝ) (k : Int) : ℝ :=
  if k<0 then wordImage d.right.reverse b else wordImage d.left.reverse a

theorem rowId_structure {i j p : Nat} {k : Int}
    (hi : i < 42) (hj : j < 42) (hp : p < 2) (hk : -419 ≤ k ∧ k < 419) :
    let id := rowId k i j p
    id < 1478232 ∧ id/419/2/42 = (if k<0 then i else j) ∧
    id/419/2%42 = (if k<0 then j else i) ∧ id/419%2 = p ∧
    (id%419:Int)-419 = (if k<0 then k else -k-1) := by
  unfold rowId
  by_cases h : k<0
  · simp only [h,if_true,Int.toNat_natCast]
    omega
  · simp only [h,if_false,Int.toNat_natCast]
    omega

theorem coarse_cuts_checked : (List.range 420).all (fun i =>
    decide ((1/12:Rat) ≤ HazelChart.cuts[i]! ∧ HazelChart.cuts[i]! ≤ 1)) = true := by decide +kernel

theorem cut_negative_bounds {k : Int} (hk : -419 ≤ k ∧ k ≤ 0) :
    (1/12:Rat) ≤ cut k ∧ cut k ≤ 1 := by
  have hi : (419+k).toNat < 420 := by omega
  have H := of_decide_eq_true (List.all_eq_true.mp coarse_cuts_checked _ (List.mem_range.mpr hi))
  simpa [cut,hk.2] using H

theorem cut_positive {k : Int} (hk : -419 ≤ k ∧ k ≤ 419) : 0 < cut k := by
  by_cases h : k ≤ 0
  · exact (by norm_num : (0:Rat)<1/12).trans_le (cut_negative_bounds ⟨hk.1,h⟩).1
  · unfold cut
    rw [if_neg h]
    have hi : (419-k).toNat < 420 := by omega
    have H := of_decide_eq_true (List.all_eq_true.mp coarse_cuts_checked _ (List.mem_range.mpr hi))
    exact div_pos (by norm_num) ((by norm_num : (0:Rat)<1/12).trans_le H.1)

theorem cut_reciprocal {k : Int} (hk : 0 ≤ k) :
    cut (-k) = 1/cut k := by
  by_cases h : k=0
  · subst k
    decide +kernel
  · unfold cut
    have hp : 0 < k := by omega
    simp only [show -k≤0 by omega, show ¬ k≤0 by omega,if_true,if_false,
      show 419 + -k = 419-k by omega,one_div,inv_inv]

theorem ratio_landing {k : Int} {r : ℝ} (hk : -419 ≤ k ∧ k < 419)
    (hl : (cut k:ℝ) ≤ r) (hh : r ≤ (cut (k+1):ℝ)) :
    let k' := if k<0 then k else -k-1
    let r' := if k<0 then r else 1/r
    (cut k':ℝ) ≤ r' ∧ r' ≤ (cut (k'+1):ℝ) := by
  by_cases h : k<0
  · simp only [h,if_true]
    exact ⟨hl,hh⟩
  · simp only [h,if_false]
    have h0 : 0 ≤ k := by omega
    have h1 : 0 ≤ k+1 := by omega
    have e1 := cut_reciprocal h0
    have e2 := cut_reciprocal h1
    have hp : (0:ℝ) < cut k := by exact_mod_cast cut_positive (by omega : -419≤k ∧ k≤419)
    have hr := hp.trans_le hl
    rw [show -k-1 = -(k+1) by omega, show -(k+1)+1 = -k by omega,e1,e2]
    simp only [Rat.cast_div,Rat.cast_one]
    exact ⟨one_div_le_one_div_of_le hr hh,one_div_le_one_div_of_le hp hl⟩

theorem actualParity_lt (row : RowData) (d : TraceDonor) : actualParity row d < 2 := by
  unfold actualParity
  omega

theorem child_canonical_box {row : RowData} {d : TraceDonor} {k : Int} {a b r : ℝ}
    (hi : d.i < 42) (hj : d.j < 42) (hk : -419 ≤ k ∧ k < 419)
    (ha : Encl sides[d.i]!.shape (wordImage d.left.reverse a))
    (hb : Encl sides[d.j]!.shape (wordImage d.right.reverse b))
    (hl : (cut k:ℝ) ≤ r) (hh : r ≤ (cut (k+1):ℝ)) :
    let id := childId row d k
    id < 1478232 ∧ InBox (canonicalBox (canonicalRow row.rows id) id)
      (nextShapeL d a b k) (nextShapeR d a b k) (if k<0 then r else 1/r) := by
  have H := rowId_structure hi hj (actualParity_lt row d) hk
  dsimp only at H
  change childId row d k < 1478232 ∧ _
  refine ⟨H.1,?_⟩
  unfold canonicalBox canonicalRow InBox childId
  simp only
  rw [H.2.1,H.2.2.1,H.2.2.2.2]
  refine ⟨?_,?_,ratio_landing hk hl hh⟩
  · by_cases h : k<0
    · simpa [nextShapeL,h,Encl,AdaptiveBudPacket.Encl,Contains] using ha
    · simpa [nextShapeL,h,Encl,AdaptiveBudPacket.Encl,Contains] using hb
  · by_cases h : k<0
    · simpa [nextShapeR,h,Encl,AdaptiveBudPacket.Encl,Contains] using hb
    · simpa [nextShapeR,h,Encl,AdaptiveBudPacket.Encl,Contains] using ha

structure Node where
  id : Nat
  a : ℝ
  b : ℝ
  ratio : ℝ
  x : ℝ

def Admissible (rows : Array (List (Nat × Nat))) (n : Node) : Prop :=
  n.id < 1478232 ∧ InBox (canonicalBox (canonicalRow rows n.id) n.id) n.a n.b n.ratio ∧
    Covers (canonicalNeed rows n.id) n.x

def Rel (rows : Array (List (Nat × Nat))) (n m : Node) : Prop :=
  let row := canonicalRow rows n.id
  ∃ d : TraceDonor, ∃ q : ℝ, ∃ k : Int,
    let l := actualAxis row.i d.left d.i n.a
    let t := actualAxis row.j d.right d.j n.b
    let y := if row.sign then (1-t.2,1-t.1) else t
    d.i < 42 ∧ d.j < 42 ∧ -419 ≤ k ∧ k < 419 ∧
    legal row.i d.left d.i = true ∧ legal row.j d.right d.j = true ∧
    (0 < d.left.length+d.right.length ∨ d.i ≠ row.i ∨ d.j ≠ row.j) ∧
    m.id = childId row d k ∧
    m.a = nextShapeL d n.a n.b k ∧ m.b = nextShapeR d n.a n.b k ∧
    m.ratio = (if k<0 then n.ratio*(t.2-t.1)/(l.2-l.1) else 1/(n.ratio*(t.2-t.1)/(l.2-l.1))) ∧
    m.x = (if actualFlip row d k then 1-q else q) ∧
    affineBand l.1 l.2 y.1 y.2 n.ratio q = n.x

theorem next_admissible {rows : Array (List (Nat × Nat))} {certs : Array (CoverTree TraceDonor)}
    (hc : checkAll rows certs = true) {n : Node} (hn : Admissible rows n) :
    ∃ m : Node, Admissible rows m ∧ Rel rows n m := by
  let row := canonicalRow rows n.id
  have H := checkAll_sound hc hn.1 hn.2.1 hn.2.2
  unfold Good at H
  obtain ⟨d,q,k,hi,hj,hk1,hk2,hL,hR,hg,hS1,hS2,hlo,hhi,hrow,hql,hqh,he⟩ := H
  let l := actualAxis row.i d.left d.i n.a
  let t := actualAxis row.j d.right d.j n.b
  let ratio := n.ratio*(t.2-t.1)/(l.2-l.1)
  let m : Node := ⟨childId row d k,nextShapeL d n.a n.b k,nextShapeR d n.a n.b k,
      if k<0 then ratio else 1/ratio,if actualFlip row d k then 1-q else q⟩
  have hb := child_canonical_box (row := row) hi hj ⟨hk1,hk2⟩ hS1 hS2 hlo hhi
  have hv : validRows rows = true := by
    unfold checkAll at hc
    simp only [Bool.and_eq_true,decide_eq_true_eq] at hc
    exact hc.1.2
  obtain ⟨p,hp,hpl,hph⟩ := table_check_semantic (row := row)
    (validRows_sound (row := row) hv) hrow hql hqh
  have hmem : Covers (canonicalNeed rows m.id) m.x := by
    refine ⟨((p.1:Rat)/208,(p.2:Rat)/208),?_,?_⟩
    · apply List.mem_map.mpr
      exact ⟨p,hp,rfl⟩
    · unfold Contains
      simp only [Rat.cast_div,Rat.cast_natCast,Rat.cast_ofNat]
      exact ⟨hpl,hph⟩
  exact ⟨m, ⟨hb.1,hb.2,hmem⟩, ⟨d,q,k,hi,hj,hk1,hk2,hL,hR,hg,rfl,rfl,rfl,rfl,rfl,he⟩⟩

/-- A certificate accepted by the complete table checker sustains an
infinite path of admissible parameter rows, each consuming digits or
making a nontrivial empty-word restriction.
This is not yet the identification of the limiting two arms with the
target Perron value or a bound at every noncentral position. -/
theorem infinite_rows {rows : Array (List (Nat × Nat))} {certs : Array (CoverTree TraceDonor)}
    (hc : checkAll rows certs = true) {n : Node} (hn : Admissible rows n) :
    ∃ seq : Nat → Node, seq 0 = n ∧ (∀ k, Admissible rows (seq k)) ∧
      (∀ k, Rel rows (seq k) (seq (k+1))) := by
  classical
  let next (p : {n : Node // Admissible rows n}) : {n : Node // Admissible rows n} :=
    ⟨Classical.choose (next_admissible hc p.property),
      (Classical.choose_spec (next_admissible hc p.property)).1⟩
  let f : Nat → {n : Node // Admissible rows n} := Nat.rec ⟨n,hn⟩ (fun _ p => next p)
  exact ⟨fun k => (f k).val,rfl,fun k => (f k).property,
    fun k => (Classical.choose_spec (next_admissible hc (f k).property)).2⟩


#print axioms next_admissible
#print axioms infinite_rows
#print axioms rowId_structure
#print axioms child_canonical_box
end Berstein.AdaptiveHazelTraceCheck
