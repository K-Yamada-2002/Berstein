import HazelAuxDonorR13
import HazelCanonicalLanding

/-! Turn local auxiliary closure into a legal infinite path in the
refined R13 states. All width and height calculations use the old
auxiliary endpoints, but canonical row IDs and legal moves use R13.
No rank or protection-bank premise is needed here. -/
namespace Berstein.HazelAuxLandingR13
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudCoverTree Berstein.AdaptiveWidthGeometry
open Berstein.HazelAuxDonorR13 Berstein.HazelAuxGraphR13
set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

def auxCanonicalRow (rows : Array (List (Nat × Nat))) (id : Nat) : RowData :=
  ⟨id/419/2/56,id/419/2%56,id/419%2=1,rows⟩

def auxCanonicalBox (row : RowData) (id : Nat) : Box :=
  let k : Int := (id%419:Int)-419
  ⟨shape row.i,shape row.j,(cut k,cut (k+1))⟩

def auxChildId (row : RowData) (d : TraceDonor) (k : Int) :=
  auxRowId k d.i d.j (actualParity row d)

theorem aux_child_box {row : RowData} {d : TraceDonor} {k : Int} {a b r : ℝ}
    (hi : d.i<56) (hj : d.j<56) (hk : -419≤k ∧ k<419)
    (ha : Encl (shape d.i) (wordImage d.left.reverse a))
    (hb : Encl (shape d.j) (wordImage d.right.reverse b))
    (hl : (cut k:ℝ)≤r) (hh : r≤(cut (k+1):ℝ)) :
    let id := auxChildId row d k
    id<2627968 ∧ InBox (auxCanonicalBox (auxCanonicalRow row.rows id) id)
      (nextShapeL d a b k) (nextShapeR d a b k) (if k<0 then r else 1/r) := by
  have H := aux_row_id_structure hi hj (actualParity_lt row d) hk
  dsimp only at H
  change auxChildId row d k<2627968 ∧ _
  refine ⟨H.1,?_⟩
  unfold auxCanonicalBox auxCanonicalRow InBox auxChildId
  simp only
  rw [H.2.1,H.2.2.1,H.2.2.2.2]
  refine ⟨?_,?_,ratio_landing hk hl hh⟩
  · by_cases h : k<0
    · simpa [nextShapeL,h,Encl,AdaptiveBudPacket.Encl,Contains] using ha
    · simpa [nextShapeL,h,Encl,AdaptiveBudPacket.Encl,Contains] using hb
  · by_cases h : k<0
    · simpa [nextShapeR,h,Encl,AdaptiveBudPacket.Encl,Contains] using hb
    · simpa [nextShapeR,h,Encl,AdaptiveBudPacket.Encl,Contains] using ha

theorem aux_table_semantic {row : RowData} {d : TraceDonor} {k : Int}
    (hv : RowsValid row) (hc : auxTableCheck row d k=true) {q : ℝ}
    (hl : (d.band.1/208:ℝ)≤q) (hh : q≤(d.band.2/208:ℝ)) :
    ∃ p∈row.rows[auxChildId row d k]?.getD [],
      (p.1/208:ℝ)≤(if actualFlip row d k then 1-q else q) ∧
      (if actualFlip row d k then 1-q else q)≤(p.2/208:ℝ) := by
  unfold auxTableCheck at hc
  obtain ⟨p,hp,hp'⟩ := List.any_eq_true.mp hc
  have hb := hv _ p hp
  refine ⟨p,hp,?_⟩
  dsimp only at hp'
  by_cases h : (d.left.length % 2 + if ((if row.sign then 1 else 0)+d.left.length+d.right.length)%2 = 1 ∧ k ≥ 0 then 1 else 0) % 2 = 1
  · have H : 208-p.2≤d.band.1 ∧ d.band.2≤208-p.1 := by
      rcases p with ⟨a,b⟩
      simpa only [h,if_true,Bool.and_eq_true,decide_eq_true_eq] using hp'
    have h1 : ((208-p.2:Nat):ℝ)≤d.band.1 := by exact_mod_cast H.1
    have h2 : (d.band.2:ℝ)≤((208-p.1:Nat):ℝ) := by exact_mod_cast H.2
    rw [Nat.cast_sub hb.2] at h1
    rw [Nat.cast_sub hb.1] at h2
    have hf : actualFlip row d k=true := by exact decide_eq_true h
    rw [hf]
    simp only [if_true]
    constructor <;> norm_num at h1 h2 ⊢ <;> linarith
  · have H : p.1≤d.band.1 ∧ d.band.2≤p.2 := by
      rcases p with ⟨a,b⟩
      simpa only [h,if_false,Bool.and_eq_true,decide_eq_true_eq] using hp'
    have h1 : (p.1:ℝ)≤d.band.1 := by exact_mod_cast H.1
    have h2 : (d.band.2:ℝ)≤p.2 := by exact_mod_cast H.2
    have hf : actualFlip row d k=false := by exact decide_eq_false h
    rw [hf]
    simp only [Bool.false_eq_true,if_false]
    constructor <;> linarith

def AuxAdmissible (rows : Array (List (Nat × Nat))) (n : Node) : Prop :=
  n.id<2627968 ∧ InBox (auxCanonicalBox (auxCanonicalRow rows n.id) n.id) n.a n.b n.ratio ∧
  Covers (canonicalNeed rows n.id) n.x

def AuxRel (rows : Array (List (Nat × Nat))) (n m : Node) : Prop :=
  let row := auxCanonicalRow rows n.id
  ∃ d : TraceDonor, ∃ q : ℝ, ∃ k : Int,
    let l := actualAxis (phi row.i) d.left (phi d.i) n.a
    let t := actualAxis (phi row.j) d.right (phi d.j) n.b
    let y := if row.sign then (1-t.2,1-t.1) else t
    d.i<56 ∧ d.j<56 ∧ -419≤k ∧ k<419 ∧
    auxLegal row.i d.left d.i=true ∧ auxLegal row.j d.right d.j=true ∧
    (0<d.left.length+d.right.length ∨ phi d.i≠phi row.i ∨ phi d.j≠phi row.j) ∧
    m.id=auxChildId row d k ∧ m.a=nextShapeL d n.a n.b k ∧ m.b=nextShapeR d n.a n.b k ∧
    m.ratio=(if k<0 then n.ratio*(t.2-t.1)/(l.2-l.1) else 1/(n.ratio*(t.2-t.1)/(l.2-l.1))) ∧
    m.x=(if actualFlip row d k then 1-q else q) ∧ affineBand l.1 l.2 y.1 y.2 n.ratio q=n.x

theorem next_of_aux_good {rows : Array (List (Nat × Nat))} {n : Node} {d : TraceDonor}
    (hv : validRows rows=true)
    (h : AuxGood (auxCanonicalRow rows n.id) d n.a n.b n.ratio n.x) :
    ∃ m : Node, AuxAdmissible rows m ∧ AuxRel rows n m := by
  let row := auxCanonicalRow rows n.id
  obtain ⟨q,k,hgood,hi,hj,hL,hR,hS1,hS2,hrow⟩ := h
  unfold GoodAt at hgood
  obtain ⟨_,_,hk1,hk2,_,_,hg,_,_,hlo,hhi,_,hql,hqh,he⟩ := hgood
  let l := actualAxis (phi row.i) d.left (phi d.i) n.a
  let t := actualAxis (phi row.j) d.right (phi d.j) n.b
  let ratio := n.ratio*(t.2-t.1)/(l.2-l.1)
  let m : Node := ⟨auxChildId row d k,nextShapeL d n.a n.b k,nextShapeR d n.a n.b k,
    if k<0 then ratio else 1/ratio,if actualFlip row d k then 1-q else q⟩
  have hbox := aux_child_box (row:=row) hi hj ⟨hk1,hk2⟩ hS1 hS2 hlo hhi
  obtain ⟨p,hp,hpl,hph⟩ := aux_table_semantic (row:=row)
    (validRows_sound (row:=row) hv) hrow hql hqh
  have hmem : Covers (canonicalNeed rows m.id) m.x := by
    refine ⟨((p.1:Rat)/208,(p.2:Rat)/208),?_,?_⟩
    · apply List.mem_map.mpr
      exact ⟨p,hp,rfl⟩
    · unfold Contains
      simp only [Rat.cast_div,Rat.cast_natCast,Rat.cast_ofNat]
      exact ⟨hpl,hph⟩
  exact ⟨m,⟨hbox.1,hbox.2,hmem⟩,⟨d,q,k,hi,hj,hk1,hk2,hL,hR,hg,rfl,rfl,rfl,rfl,rfl,he⟩⟩

def AuxClosure (rows : Array (List (Nat × Nat))) : Prop :=
  ∀ n, AuxAdmissible rows n → ∃ d, AuxGood (auxCanonicalRow rows n.id) d n.a n.b n.ratio n.x

theorem infinite_aux_rows {rows : Array (List (Nat × Nat))} {n : Node}
    (hv : validRows rows=true) (hc : AuxClosure rows) (hn : AuxAdmissible rows n) :
    ∃ seq : Nat→Node, seq 0=n ∧ (∀ k,AuxAdmissible rows (seq k)) ∧
      (∀ k,AuxRel rows (seq k) (seq (k+1))) := by
  classical
  have step (p : {n : Node // AuxAdmissible rows n}) :
      ∃ m : Node, AuxAdmissible rows m ∧ AuxRel rows p.val m := by
    obtain ⟨d,hd⟩ := hc p.val p.property
    exact next_of_aux_good hv hd
  let next (p : {n : Node // AuxAdmissible rows n}) : {n : Node // AuxAdmissible rows n} :=
    ⟨Classical.choose (step p),(Classical.choose_spec (step p)).1⟩
  let f : Nat→{n : Node // AuxAdmissible rows n} := Nat.rec ⟨n,hn⟩ (fun _ p => next p)
  exact ⟨fun k => (f k).val,rfl,fun k => (f k).property,fun k => (Classical.choose_spec (step (f k))).2⟩

#print axioms aux_child_box
#print axioms next_of_aux_good
#print axioms infinite_aux_rows
end Berstein.HazelAuxLandingR13
