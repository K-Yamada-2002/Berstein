import AdaptiveBudTraceSound

namespace Berstein.AdaptiveBudTraceCheck
open Berstein.AdaptiveBudPacket
open Berstein.AdaptiveBudCoverTree
open Berstein.AdaptiveWidthGeometry

def childId (row : RowData) (d : TraceDonor) (k : Int) :=
  rowId k d.i d.j (actualParity row d)

noncomputable def nextShapeL (d : TraceDonor) (a b : ℝ) (k : Int) : ℝ :=
  if k<0 then wordImage d.left.reverse a else wordImage d.right.reverse b
noncomputable def nextShapeR (d : TraceDonor) (a b : ℝ) (k : Int) : ℝ :=
  if k<0 then wordImage d.right.reverse b else wordImage d.left.reverse a

theorem rowId_structure {i j p : Nat} {k : Int}
    (hi : i < 15) (hj : j < 15) (hp : p < 2) (hk : -16 ≤ k ∧ k < 16) :
    let id := rowId k i j p
    id < 7200 ∧ id/16/2/15 = (if k<0 then i else j) ∧
    id/16/2%15 = (if k<0 then j else i) ∧ id/16%2 = p ∧
    (id%16:Int)-16 = (if k<0 then k else -k-1) := by
  unfold rowId
  by_cases h : k<0
  · simp only [h,if_true,Int.toNat_natCast]
    omega
  · simp only [h,if_false,Int.toNat_natCast]
    omega

theorem cut_positive {k : Int} (hk : -16 ≤ k ∧ k ≤ 16) : 0 < cut k := by
  have H : k = -16 ∨ k = -15 ∨ k = -14 ∨ k = -13 ∨ k = -12 ∨ k = -11 ∨
    k = -10 ∨ k = -9 ∨ k = -8 ∨ k = -7 ∨ k = -6 ∨ k = -5 ∨ k = -4 ∨ k = -3 ∨
    k = -2 ∨ k = -1 ∨ k = 0 ∨ k = 1 ∨ k = 2 ∨ k = 3 ∨ k = 4 ∨ k = 5 ∨
    k = 6 ∨ k = 7 ∨ k = 8 ∨ k = 9 ∨ k = 10 ∨ k = 11 ∨ k = 12 ∨ k = 13 ∨
    k = 14 ∨ k = 15 ∨ k = 16 := by omega
  rcases H with rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl
  all_goals decide +kernel

theorem cut_reciprocal {k : Int} (hk : 0 ≤ k) :
    cut (-k) = 1/cut k := by
  by_cases h : k=0
  · subst k
    decide +kernel
  · unfold cut
    have hp : 0 < k := by omega
    simp only [show -k≤0 by omega, show ¬ k≤0 by omega,if_true,if_false,
      show 16 + -k = 16-k by omega,one_div,inv_inv]

theorem ratio_landing {k : Int} {r : ℝ} (hk : -16 ≤ k ∧ k < 16)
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
    have hp : (0:ℝ) < cut k := by exact_mod_cast cut_positive (by omega : -16≤k ∧ k≤16)
    have hr := hp.trans_le hl
    rw [show -k-1 = -(k+1) by omega, show -(k+1)+1 = -k by omega,e1,e2]
    simp only [Rat.cast_div,Rat.cast_one]
    exact ⟨one_div_le_one_div_of_le hr hh,one_div_le_one_div_of_le hp hl⟩

theorem actualParity_lt (row : RowData) (d : TraceDonor) : actualParity row d < 2 := by
  unfold actualParity
  omega

theorem child_canonical_box {row : RowData} {d : TraceDonor} {k : Int} {a b r : ℝ}
    (hi : d.i < 15) (hj : d.j < 15) (hk : -16 ≤ k ∧ k < 16)
    (ha : Encl sides[d.i]!.shape (wordImage d.left.reverse a))
    (hb : Encl sides[d.j]!.shape (wordImage d.right.reverse b))
    (hl : (cut k:ℝ) ≤ r) (hh : r ≤ (cut (k+1):ℝ)) :
    let id := childId row d k
    id < 7200 ∧ InBox (canonicalBox (canonicalRow row.rows id) id)
      (nextShapeL d a b k) (nextShapeR d a b k) (if k<0 then r else 1/r) := by
  have H := rowId_structure hi hj (actualParity_lt row d) hk
  dsimp only at H
  change childId row d k < 7200 ∧ _
  refine ⟨H.1,?_⟩
  unfold canonicalBox canonicalRow InBox childId
  simp only
  rw [H.2.1,H.2.2.1,H.2.2.2.2]
  refine ⟨?_,?_,ratio_landing hk hl hh⟩
  · by_cases h : k<0
    · simpa [nextShapeL,h,Encl,Contains] using ha
    · simpa [nextShapeL,h,Encl,Contains] using hb
  · by_cases h : k<0
    · simpa [nextShapeR,h,Encl,Contains] using hb
    · simpa [nextShapeR,h,Encl,Contains] using ha

structure Node where
  id : Nat
  a : ℝ
  b : ℝ
  ratio : ℝ
  x : ℝ

def Admissible (rows : Array (List (Nat × Nat))) (n : Node) : Prop :=
  n.id < 7200 ∧ InBox (canonicalBox (canonicalRow rows n.id) n.id) n.a n.b n.ratio ∧
    Covers (canonicalNeed rows n.id) n.x

def Rel (rows : Array (List (Nat × Nat))) (n m : Node) : Prop :=
  let row := canonicalRow rows n.id
  ∃ d : TraceDonor, ∃ q : ℝ, ∃ k : Int,
    let l := actualAxis exactData row.i d.left d.i n.a
    let t := actualAxis exactData row.j d.right d.j n.b
    let y := if row.sign then (1-t.2,1-t.1) else t
    d.i < 15 ∧ d.j < 15 ∧ -16 ≤ k ∧ k < 16 ∧
    legal row.i d.left d.i = true ∧ legal row.j d.right d.j = true ∧
    0 < d.left.length+d.right.length ∧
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
  let l := actualAxis exactData row.i d.left d.i n.a
  let t := actualAxis exactData row.j d.right d.j n.b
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
    refine ⟨((p.1:Rat)/36,(p.2:Rat)/36),?_,?_⟩
    · apply List.mem_map.mpr
      exact ⟨p,hp,rfl⟩
    · unfold Contains
      simp only [Rat.cast_div,Rat.cast_natCast,Rat.cast_ofNat]
      exact ⟨hpl,hph⟩
  exact ⟨m, ⟨hb.1,hb.2,hmem⟩, ⟨d,q,k,hi,hj,hk1,hk2,hL,hR,hg,rfl,rfl,rfl,rfl,rfl,he⟩⟩

/-- A certificate accepted by the complete table checker sustains an
infinite path of admissible parameter rows, each consuming a digit.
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

theorem bud_root_infinite_rows {rows : Array (List (Nat × Nat))} {certs : Array (CoverTree TraceDonor)}
    (hc : checkAll rows certs = true) (hroot : rootRowCheck rows = true)
    {y : ℝ} (h1 : 4377195833022159576/1000000000000000000 ≤ y)
    (h2 : y ≤ 437739/100000) :
    ∃ x : ℝ, rootHeight x = y ∧ ∃ seq : Nat → Node,
      seq 0 = ⟨1593,18/41,30/43,rootRatio,x⟩ ∧
      (∀ k, Admissible rows (seq k)) ∧ (∀ k, Rel rows (seq k) (seq (k+1))) := by
  obtain ⟨x,hx1,hx2,hx⟩ := root_height_param h1 h2
  let n : Node := ⟨1593,18/41,30/43,rootRatio,x⟩
  have hneed : Covers (canonicalNeed rows 1593) x := by
    unfold rootRowCheck at hroot
    have h : rows[1593]? = some [(2,33),(34,35)] := of_decide_eq_true hroot
    unfold canonicalNeed
    rw [h]
    refine ⟨(2/36,33/36),by simp,?_⟩
    unfold Contains
    simp only [Rat.cast_div,Rat.cast_ofNat]
    exact ⟨hx1,hx2⟩
  have hbox : InBox (canonicalBox (canonicalRow rows 1593) 1593) n.a n.b n.ratio := by
    change Encl sides[3]!.shape (18/41) ∧ Encl sides[4]!.shape (30/43) ∧
      (ratioLow:ℝ) ≤ rootRatio ∧ rootRatio ≤ (ratioHigh:ℝ)
    exact ⟨root_shapes.1,root_shapes.2,root_ratio_box⟩
  obtain ⟨seq,hseq,hs,hrel⟩ := infinite_rows hc (n := n) ⟨by change 1593 < 7200; decide,hbox,hneed⟩
  exact ⟨x,hx,seq,hseq,hs,hrel⟩

#print axioms bud_root_infinite_rows
#print axioms next_admissible
#print axioms infinite_rows
#print axioms rowId_structure
#print axioms child_canonical_box
end Berstein.AdaptiveBudTraceCheck
