import HazelTraceCheck

namespace Berstein.AdaptiveHazelTraceCheck
open Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudPacket (ends_encl reflect_bounds ratio_bounds)
open Berstein.AdaptiveBudCoverTree
open Berstein.AdaptiveWidthGeometry
set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

theorem greedy_orientation {i j : Nat} {low t : Bool} {w : List Nat}
    (h : greedyFollow i low w = some (j,t)) :
    t = if w.length % 2 = 0 then low else !low := by
  induction w generalizing i low with
  | nil =>
    simp [greedyFollow] at h
    simpa using h.2.symm
  | cons d ds ih =>
    unfold greedyFollow at h
    split at h
    · have H := ih h
      simp only [List.length_cons]
      by_cases h0 : ds.length%2=0
      · have h1 : (ds.length+1)%2 ≠ 0 := by omega
        simpa [h0,h1] using H
      · have h1 : (ds.length+1)%2 = 0 := by omega
        simpa [h0,h1] using H
    · contradiction

theorem extremeFlag_value {i j : Nat} {w : List Nat} {low : Bool}
    (hi : i < 42) (h : extremeFlag i w j low = true) :
    (if low then (actualChild w (exactLo j) (exactHi j)).1 else
      (actualChild w (exactLo j) (exactHi j)).2) = endpoint i low := by
  unfold extremeFlag at h
  cases hk : greedyFollow i low w with
  | none => simp [hk] at h
  | some p =>
    rcases p with ⟨s,t⟩
    simp only [hk] at h
    have hg := greedy_orientation hk
    have hm := restricted_greedy_value hi hk h
    rw [hg] at hm
    unfold actualChild AdaptiveBudPacket.actualChild endpoint ExactTailChart.endpoint at *
    cases low <;> by_cases he : w.length%2=0 <;> simp_all

theorem coord_at_min {m M r : ℝ} : AdaptiveWidthGeometry.coord m M r m = 0 := by
  simp [AdaptiveWidthGeometry.coord]

theorem coord_at_max {m M r : ℝ} (h : m < M) (hM : 0 ≤ M) (hr : 0 ≤ r) :
    AdaptiveWidthGeometry.coord m M r M = 1 := by
  unfold AdaptiveWidthGeometry.coord
  rw [div_self (sub_ne_zero.mpr h.ne'),div_self (ne_of_gt (show 0 < 1+r*M by positivity))]
  norm_num

theorem tight_sound {x0 x1 : Seg} {w : Bnd} {u v : ℝ}
    (h : EndBounds x0 x1 u v) (hw : Encl w (v-u)) :
    Encl (tighten x0 x1 w) (v-u) := by
  unfold Encl AdaptiveBudPacket.Encl tighten
  simp only [Rat.cast_max,Rat.cast_min,Rat.cast_sub]
  exact ⟨max_le hw.1 (sub_le_sub h.2.2.1 h.2.1),
    le_min hw.2 (sub_le_sub h.2.2.2 h.1)⟩

theorem axisAt_sound {i j : Nat} {w : List Nat} {r : ℝ} {shape : Bnd}
    (hi : i < 42) (hj : j < 42) (hl : legal i w j = true)
    (hc : axisCheck i w j = true) (ha : 0 ≤ shape.1) (hr : Encl shape r)
    (hword : ∀ d ∈ w, 0 < d) :
    let (x0,x1,wb) := axisAt i w j shape
    let x := actualAxis i w j r
    EndBounds x0 x1 x.1 x.2 ∧ Encl wb (x.2-x.1) := by
  let m := exactLo i
  let M := exactHi i
  let u := (actualChild w (exactLo j) (exactHi j)).1
  let v := (actualChild w (exactLo j) (exactHi j)).2
  let ub := (childBoxes w j).1
  let vb := (childBoxes w j).2
  obtain ⟨hm,hM⟩ := exact_data_enclosed hi
  obtain ⟨hml,hMh⟩ := exact_data_enclosed hj
  have hz := endpoint_order hj
  obtain ⟨hu,hv⟩ : Encl ub u ∧ Encl vb v := HazelEntryGeometry.child_encl hword (state_size hj)
  have hU : m ≤ u ∧ u ≤ M := by
    unfold u m M actualChild AdaptiveBudPacket.actualChild
    split
    · exact legal_word_hull hi hl ⟨le_rfl,hz.2.1⟩
    · exact legal_word_hull hi hl ⟨hz.2.1,le_rfl⟩
  have hV : m ≤ v ∧ v ≤ M := by
    unfold v m M actualChild AdaptiveBudPacket.actualChild
    split
    · exact legal_word_hull hi hl ⟨hz.2.1,le_rfl⟩
    · exact legal_word_hull hi hl ⟨le_rfl,hz.2.1⟩
  unfold axisCheck at hc
  simp only [Bool.and_eq_true,decide_eq_true_eq] at hc
  obtain ⟨⟨⟨⟨⟨hm0,hgap⟩,hu0⟩,hv0⟩,hvgap⟩,_⟩ := hc
  have hgap' : ((childBoxes w j).1.2:ℝ) ≤ (childBoxes w j).2.1 := by exact_mod_cast hvgap
  have huv : u ≤ v := hu.2.trans (hgap'.trans hv.1)
  have he := ends_encl hm hM hu hv hm0 hu0 hv0 hgap hU.1 huv hV.2 ha hr.1 hr.2
  have hw := width_encl hm hM hu hv hm0 hu0 hv0 hgap hvgap hU.1 huv hV.2 ha hr.1 hr.2
  have hr0 : 0 ≤ r := (show (0:ℝ) ≤ shape.1 by exact_mod_cast ha).trans hr.1
  have hgapR : (sides[i]!.loBox.2:ℝ) < sides[i]!.hiBox.1 := by exact_mod_cast hgap
  have hgapM : m < M := hm.2.trans_lt (hgapR.trans_le hM.1)
  have hM0 := (endpoint_order hi).1.trans (endpoint_order hi).2.1
  have hh0 : extremeFlag i w j true = true → AdaptiveWidthGeometry.coord m M r u = 0 := by
    intro h
    have H : u=m := by simpa [u,m,endpoint,ExactTailChart.endpoint] using extremeFlag_value hi h
    rw [H,coord_at_min]
  have hh1 : extremeFlag i w j false = true → AdaptiveWidthGeometry.coord m M r v = 1 := by
    intro h
    have H : v=M := by simpa [v,M,endpoint,ExactTailChart.endpoint] using extremeFlag_value hi h
    rw [H,coord_at_max hgapM hM0 hr0]
  have hends : EndBounds (axisAt i w j shape).1 (axisAt i w j shape).2.1
      (AdaptiveWidthGeometry.coord m M r u) (AdaptiveWidthGeometry.coord m M r v) := by
    unfold axisAt
    unfold EndBounds AdaptiveBudPacket.EndBounds
    by_cases h1 : extremeFlag i w j true = true
    · by_cases h2 : extremeFlag i w j false = true
      · simp [h1,h2,hh0 h1,hh1 h2]
      · simp only [h1,h2,Bool.false_eq_true,if_true,if_false,hh0 h1,Rat.cast_zero]
        exact ⟨le_rfl,le_rfl,he.2.2.1,he.2.2.2⟩
    · by_cases h2 : extremeFlag i w j false = true
      · simp only [h1,h2,Bool.false_eq_true,if_true,if_false,hh1 h2,Rat.cast_one]
        exact ⟨he.1,he.2.1,le_rfl,le_rfl⟩
      · simp only [h1,h2,Bool.false_eq_true,if_false]
        exact he
  refine ⟨hends,?_⟩
  exact tight_sound hends hw

def Good (row : RowData) (a b r x : ℝ) : Prop :=
  ∃ d : TraceDonor, ∃ q : ℝ, ∃ k : Int,
    let l := actualAxis row.i d.left d.i a
    let t := actualAxis row.j d.right d.j b
    let y := if row.sign then (1-t.2,1-t.1) else t
    d.i < 42 ∧ d.j < 42 ∧ -419 ≤ k ∧ k < 419 ∧
    legal row.i d.left d.i = true ∧ legal row.j d.right d.j = true ∧
    (0 < d.left.length+d.right.length ∨ d.i ≠ row.i ∨ d.j ≠ row.j) ∧
    Encl sides[d.i]!.shape (wordImage d.left.reverse a) ∧
    Encl sides[d.j]!.shape (wordImage d.right.reverse b) ∧
    (cut k : ℝ) ≤ r*(t.2-t.1)/(l.2-l.1) ∧ r*(t.2-t.1)/(l.2-l.1) ≤ (cut (k+1):ℝ) ∧
    tableCheck row d k = true ∧ (d.band.1/208:ℝ) ≤ q ∧ q ≤ (d.band.2/208:ℝ) ∧
    affineBand l.1 l.2 y.1 y.2 r q = x

theorem checkDonor_sound {row : RowData} {box : Box} {don : Donated TraceDonor}
    {a b r x : ℝ}
    (hc : checkDonor row box don = true) (hbox : InBox box a b r)
    (hx : Contains don.band x)
    (hS1 : Encl sides[row.i]!.shape a) (hS2 : Encl sides[row.j]!.shape b) :
    Good row a b r x := by
  let d := don.certificate
  let l := actualAxis row.i d.left d.i a
  let t := actualAxis row.j d.right d.j b
  let y := if row.sign then (1-t.2,1-t.1) else t
  let p := axisAt row.i d.left d.i box.left
  let q := axisAt row.j d.right d.j box.right
  let z0 := if row.sign then reflect q.2.1 else q.1
  let z1 := if row.sign then reflect q.1 else q.2.1
  have Hc :
      row.i < 42 ∧ row.j < 42 ∧ d.i < 42 ∧ d.j < 42 ∧
      legal row.i d.left d.i = true ∧ legal row.j d.right d.j = true ∧
      axisCheck row.i d.left d.i = true ∧ axisCheck row.j d.right d.j = true ∧
      0 ≤ box.left.1 ∧ 0 ≤ box.right.1 ∧ 0 ≤ box.ratio.1 ∧
      (0 < d.left.length+d.right.length ∨ d.i ≠ row.i ∨ d.j ≠ row.j) ∧ d.band.1 ≤ 208 ∧ d.band.2 ≤ 208 ∧
      0 < p.2.2.1 ∧ 0 < q.2.2.1 ∧ -419 ≤ d.first ∧ d.first ≤ d.last ∧ d.last < 419 ∧
      cut d.first ≤ box.ratio.1*q.2.2.1/p.2.2.2 ∧
      box.ratio.2*q.2.2.2/p.2.2.1 ≤ cut (d.last+1) ∧
      (List.range (d.last-d.first+1).toNat).all (fun k => tableCheck row d (d.first+k)) = true ∧
      mix (knot p.2.1 d.band.1 true) (knot z1 d.band.1 true) box.ratio.1 ≤ don.band.1 ∧
      mix (knot p.2.1 d.band.1 true) (knot z1 d.band.1 true) box.ratio.2 ≤ don.band.1 ∧
      don.band.2 ≤ mix (knot p.1 d.band.2 false) (knot z0 d.band.2 false) box.ratio.1 ∧
      don.band.2 ≤ mix (knot p.1 d.band.2 false) (knot z0 d.band.2 false) box.ratio.2 := by
    unfold checkDonor at hc
    simp only [Bool.and_eq_true,decide_eq_true_eq] at hc
    dsimp only [d,p,q,z0,z1]
    aesop (add safe (by omega))
  obtain ⟨hi,hj,hdi,hdj,hL,hR,hacL,hacR,hL0,hR0,hr0,hgrow,hba,hbb,hwp,htp,hfirst,hord,hlast,
    hcl,hch,hrows,hp1,hp2,hp3,hp4⟩ := Hc
  obtain ⟨hLe,hLw⟩ := axisAt_sound hi hdi hL hacL hL0 hbox.1 (legal_digits hL)
  obtain ⟨hRe,hRw⟩ := axisAt_sound hj hdj hR hacR hR0 hbox.2.1 (legal_digits hR)
  change EndBounds q.1 q.2.1 t.1 t.2 at hRe
  change EndBounds p.1 p.2.1 l.1 l.2 at hLe
  have hYe : EndBounds z0 z1 y.1 y.2 := by
    by_cases hs : row.sign = true
    · simp only [z0,z1,y,hs,if_true]
      exact reflect_bounds hRe
    · simp only [z0,z1,y,hs,Bool.false_eq_true,if_false]
      exact hRe
  have hP := donor_projection hLe hYe hba hbb hr0 hbox.2.2.1 hbox.2.2.2 hp1 hp2 hp3 hp4
  have hratio := ratio_bounds hLw hRw hwp htp hr0 hbox.2.2.1 hbox.2.2.2
  have hCL : (cut d.first : ℝ) ≤ ((box.ratio.1*q.2.2.1/p.2.2.2:Rat):ℝ) := by exact_mod_cast hcl
  have hCH : ((box.ratio.2*q.2.2.2/p.2.2.1:Rat):ℝ) ≤ (cut (d.last+1):ℝ) := by exact_mod_cast hch
  have hwp' : (0:ℝ) < p.2.2.1 := by exact_mod_cast hwp
  have htp' : (0:ℝ) < q.2.2.1 := by exact_mod_cast htp
  have hlpos : l.1 < l.2 := sub_pos.mp (hwp'.trans_le hLw.1)
  have htpos : t.1 < t.2 := sub_pos.mp (htp'.trans_le hRw.1)
  have hypos : y.1 < y.2 := by
    by_cases hs : row.sign = true
    · simp only [y,hs,if_true]; linarith
    · simpa only [y,hs,Bool.false_eq_true,if_false] using htpos
  have hr' : (0:ℝ) ≤ r := (show (0:ℝ) ≤ box.ratio.1 by exact_mod_cast hr0).trans hbox.2.2.1
  obtain ⟨z,hzl,hzh,hzx⟩ := inverse_child_band hlpos hypos hr' (hP.1.trans hx.1) (hx.2.trans hP.2)
  let n := (d.last-d.first+1).toNat
  have hn : 0 < n := by dsimp [n]; omega
  have he : d.first+(n:Int)=d.last+1 := by dsimp [n]; omega
  have hlow : (cut d.first : ℝ) ≤ r*(t.2-t.1)/(l.2-l.1) := hCL.trans hratio.1
  have hhigh : r*(t.2-t.1)/(l.2-l.1) ≤ (cut (d.last+1):ℝ) := hratio.2.trans hCH
  obtain ⟨k,hk,hkl,hkh⟩ := finite_cut_landing (fun k => (cut k:ℝ)) d.first n hn hlow
    (by simpa only [he] using hhigh)
  exact ⟨d,z,d.first+k,hdi,hdj,by omega,by dsimp [n] at hk; omega,hL,hR,hgrow,legal_shape hi hL hS1,legal_shape hj hR hS2,
    hkl,hkh,List.all_eq_true.mp hrows k (List.mem_range.mpr hk),hzl,hzh,hzx⟩

theorem trace_tree_sound {row : RowData} {box : Box} {need : List Band}
    {tree : CoverTree TraceDonor} {a b r x : ℝ}
    (hc : Berstein.AdaptiveBudCoverTree.check (checkDonor row) box need tree = true)
    (hbox : InBox box a b r) (hx : Covers need x)
    (hS1 : Encl sides[row.i]!.shape a) (hS2 : Encl sides[row.j]!.shape b) :
    Good row a b r x := by
  let G := fun a b r x => Encl sides[row.i]!.shape a → Encl sides[row.j]!.shape b → Good row a b r x
  have H := Berstein.AdaptiveBudCoverTree.check_sound (Good := G)
    (fun _ _ _ _ _ _ h hb hx hS1 hS2 => checkDonor_sound h hb hx hS1 hS2) hbox hx hc
  exact H hS1 hS2

def actualParity (row : RowData) (d : TraceDonor) : Nat :=
  ((if row.sign then 1 else 0)+d.left.length+d.right.length)%2
def actualFlip (row : RowData) (d : TraceDonor) (k : Int) : Bool :=
  decide ((d.left.length%2+if actualParity row d=1 ∧ k≥0 then 1 else 0)%2=1)

def RowsValid (row : RowData) : Prop :=
  ∀ (id : Nat) (p : Nat × Nat), p ∈ row.rows[id]?.getD [] → p.1 ≤ 208 ∧ p.2 ≤ 208

theorem table_check_semantic {row : RowData} {d : TraceDonor} {k : Int}
    (hv : RowsValid row) (hc : tableCheck row d k = true) {q : ℝ}
    (hl : (d.band.1/208:ℝ) ≤ q) (hh : q ≤ (d.band.2/208:ℝ)) :
    ∃ p ∈ row.rows[rowId k d.i d.j (actualParity row d)]?.getD [],
      (p.1/208:ℝ) ≤ (if actualFlip row d k then 1-q else q) ∧
      (if actualFlip row d k then 1-q else q) ≤ (p.2/208:ℝ) := by
  unfold tableCheck at hc
  obtain ⟨p,hp,hp'⟩ := List.any_eq_true.mp hc
  have hb := hv _ p hp
  refine ⟨p,hp,?_⟩
  dsimp only at hp'
  by_cases h : (d.left.length % 2 + if ((if row.sign then 1 else 0)+d.left.length+d.right.length)%2 = 1 ∧ k ≥ 0 then 1 else 0) % 2 = 1
  · have H : 208-p.2 ≤ d.band.1 ∧ d.band.2 ≤ 208-p.1 := by
      rcases p with ⟨a,b⟩
      simpa only [h, if_true, Bool.and_eq_true, decide_eq_true_eq] using hp'
    have h1 : ((208-p.2:Nat):ℝ) ≤ d.band.1 := by exact_mod_cast H.1
    have h2 : (d.band.2:ℝ) ≤ ((208-p.1:Nat):ℝ) := by exact_mod_cast H.2
    rw [Nat.cast_sub hb.2] at h1
    rw [Nat.cast_sub hb.1] at h2
    have hf : actualFlip row d k = true := by exact decide_eq_true h
    rw [hf]
    simp only [if_true]
    constructor <;> norm_num at h1 h2 ⊢ <;> linarith
  · have H : p.1 ≤ d.band.1 ∧ d.band.2 ≤ p.2 := by
      rcases p with ⟨a,b⟩
      simpa only [h, if_false, Bool.and_eq_true, decide_eq_true_eq] using hp'
    have h1 : (p.1:ℝ) ≤ d.band.1 := by exact_mod_cast H.1
    have h2 : (d.band.2:ℝ) ≤ p.2 := by exact_mod_cast H.2
    have hf : actualFlip row d k = false := by exact decide_eq_false h
    rw [hf]
    simp only [Bool.false_eq_true,if_false]
    constructor <;> linarith

theorem validRows_sound {row : RowData} (h : validRows row.rows = true) : RowsValid row := by
  intro id p hp
  by_cases hi : id < row.rows.size
  · have hc := List.all_eq_true.mp h id (List.mem_range.mpr hi)
    have hp' := List.all_eq_true.mp hc p hp
    have H : p.1 < p.2 ∧ p.2 ≤ 208 := by
      simpa only [Bool.and_eq_true,decide_eq_true_eq] using hp'
    exact ⟨H.1.le.trans H.2,H.2⟩
  · have he : row.rows[id]? = none := by simp [hi]
    rw [he] at hp
    simp at hp

theorem accepted_row_successor {row : RowData} {box : Box} {need : List Band}
    {tree : CoverTree TraceDonor} {a b r x : ℝ}
    (hc : Berstein.AdaptiveBudCoverTree.check (checkDonor row) box need tree = true)
    (hv : validRows row.rows = true)
    (hbox : InBox box a b r) (hx : Covers need x)
    (hS1 : Encl sides[row.i]!.shape a) (hS2 : Encl sides[row.j]!.shape b) :
    ∃ d : TraceDonor, ∃ q : ℝ, ∃ k : Int,
      let l := actualAxis row.i d.left d.i a
      let t := actualAxis row.j d.right d.j b
      let y := if row.sign then (1-t.2,1-t.1) else t
      legal row.i d.left d.i = true ∧ legal row.j d.right d.j = true ∧
      (0 < d.left.length+d.right.length ∨ d.i ≠ row.i ∨ d.j ≠ row.j) ∧
      Encl sides[d.i]!.shape (wordImage d.left.reverse a) ∧
      Encl sides[d.j]!.shape (wordImage d.right.reverse b) ∧
      (cut k : ℝ) ≤ r*(t.2-t.1)/(l.2-l.1) ∧ r*(t.2-t.1)/(l.2-l.1) ≤ (cut (k+1):ℝ) ∧
      affineBand l.1 l.2 y.1 y.2 r q = x ∧
      ∃ p ∈ row.rows[rowId k d.i d.j (actualParity row d)]?.getD [],
        (p.1/208:ℝ) ≤ (if actualFlip row d k then 1-q else q) ∧
        (if actualFlip row d k then 1-q else q) ≤ (p.2/208:ℝ) := by
  obtain ⟨d,q,k,_,_,_,_,hL,hR,hg,hS1',hS2',hkl,hkh,ht,hql,hqh,he⟩ := trace_tree_sound hc hbox hx hS1 hS2
  exact ⟨d,q,k,hL,hR,hg,hS1',hS2',hkl,hkh,he,table_check_semantic (validRows_sound hv) ht hql hqh⟩

theorem checkAll_row {rows : Array (List (Nat × Nat))} {certs : Array (CoverTree TraceDonor)}
    (hc : checkAll rows certs = true) {id : Nat} (hi : id < 1478232) :
    ∃ tree, certs[id]? = some tree ∧
      Berstein.AdaptiveBudCoverTree.check (checkDonor (canonicalRow rows id))
        (canonicalBox (canonicalRow rows id) id) (canonicalNeed rows id) tree = true := by
  unfold checkAll at hc
  obtain ⟨hsize,h⟩ := Bool.and_eq_true_iff.mp hc
  have hr : rows.size = 1478232 := by
    have H := (Bool.and_eq_true_iff.mp (Bool.and_eq_true_iff.mp hsize).1).1
    exact of_decide_eq_true H
  have hs : id < rows.size := by omega
  have H := List.all_eq_true.mp h id (List.mem_range.mpr hs)
  split at H
  · contradiction
  · rename_i tree ht
    exact ⟨tree,ht,H⟩

theorem checkAll_sound {rows : Array (List (Nat × Nat))} {certs : Array (CoverTree TraceDonor)}
    (hc : checkAll rows certs = true) {id : Nat} (hi : id < 1478232)
    {a b r x : ℝ} (hb : InBox (canonicalBox (canonicalRow rows id) id) a b r)
    (hx : Covers (canonicalNeed rows id) x) :
    Good (canonicalRow rows id) a b r x := by
  obtain ⟨tree,_,ht⟩ := checkAll_row hc hi
  exact trace_tree_sound ht hb hx hb.1 hb.2.1

#print axioms checkAll_sound
#print axioms validRows_sound
#print axioms accepted_row_successor
#print axioms trace_tree_sound
#print axioms table_check_semantic
#print axioms checkDonor_sound
#print axioms extremeFlag_value
#print axioms axisAt_sound
#print axioms tight_sound
end Berstein.AdaptiveHazelTraceCheck
