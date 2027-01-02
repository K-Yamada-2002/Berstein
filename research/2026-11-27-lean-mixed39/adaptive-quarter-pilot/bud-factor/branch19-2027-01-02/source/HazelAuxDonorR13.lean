import HazelAuxGraphR13
import HazelLongDonor

/-! Separate an auxiliary donor's exact geometry from its NEW graph
identity and supply mask. Mapping an R13 donor to Hazel is legitimate
for geometry only; the table lookup and successor identity must remain
in R13. -/
namespace Berstein.HazelAuxDonorR13
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudCoverTree Berstein.AdaptiveWidthGeometry
open Berstein.HazelAuxGraphR13
set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

def allBands : Array (List (Nat × Nat)) := Array.replicate 1478232 [(0,208)]

def mappedRow (row : RowData) : RowData :=
  ⟨phi row.i,phi row.j,row.sign,allBands⟩
def mappedDonor (d : TraceDonor) : TraceDonor :=
  {d with i:=phi d.i,j:=phi d.j}

def auxRowId (k : Int) (i j p : Nat) : Nat :=
  ((2*(if k<0 then i*56+j else j*56+i)+p+1)*419 : Int).toNat -
    (if k<0 then (-k).toNat else (k+1).toNat)

theorem aux_row_id_structure {i j p : Nat} {k : Int}
    (hi : i<56) (hj : j<56) (hp : p<2) (hk : -419≤k ∧ k<419) :
    let id := auxRowId k i j p
    id<2627968 ∧ id/419/2/56=(if k<0 then i else j) ∧
    id/419/2%56=(if k<0 then j else i) ∧ id/419%2=p ∧
    (id%419:Int)-419=(if k<0 then k else -k-1) := by
  unfold auxRowId
  by_cases h : k<0
  · simp only [h,if_true,Int.toNat_natCast]
    omega
  · simp only [h,if_false,Int.toNat_natCast]
    omega

def auxTableCheck (row : RowData) (d : TraceDonor) (k : Int) : Bool :=
  let parity := ((if row.sign then 1 else 0)+d.left.length+d.right.length)%2
  let flip := (d.left.length%2 + if parity=1 ∧ k≥0 then 1 else 0)%2=1
  (row.rows[auxRowId k d.i d.j parity]?.getD []).any fun (u,v) =>
    if flip then 208-v≤d.band.1 && d.band.2≤208-u
    else u≤d.band.1 && d.band.2≤v

def checkAuxDonor (row : RowData) (box : Box) (don : Donated TraceDonor) : Bool :=
  let d := don.certificate
  row.i<56 && row.j<56 && auxLegal row.i d.left d.i && auxLegal row.j d.right d.j &&
  checkDonorLong 8 (mappedRow row) box ⟨don.band,mappedDonor d⟩ &&
  (List.range (d.last-d.first+1).toNat).all (fun k => auxTableCheck row d (d.first+k))

def AuxGood (row : RowData) (d : TraceDonor) (a b r x : ℝ) : Prop :=
  ∃ q : ℝ, ∃ k : Int,
    GoodAt (mappedRow row) (mappedDonor d) q k a b r x ∧
    d.i<56 ∧ d.j<56 ∧ auxLegal row.i d.left d.i=true ∧ auxLegal row.j d.right d.j=true ∧
    Encl (shape d.i) (wordImage d.left.reverse a) ∧
    Encl (shape d.j) (wordImage d.right.reverse b) ∧
    auxTableCheck row d k=true

theorem check_aux_donor_sound {row : RowData} {box : Box} {don : Donated TraceDonor} {a b r x : ℝ}
    (hc : checkAuxDonor row box don=true) (hbox : InBox box a b r)
    (hx : Contains don.band x) (ha : Encl (shape row.i) a) (hb : Encl (shape row.j) b) :
    AuxGood row don.certificate a b r x := by
  let d := don.certificate
  have H : row.i<56 ∧ row.j<56 ∧ auxLegal row.i d.left d.i=true ∧
      auxLegal row.j d.right d.j=true ∧
      checkDonorLong 8 (mappedRow row) box ⟨don.band,mappedDonor d⟩=true ∧
      (List.range (d.last-d.first+1).toNat).all (fun k => auxTableCheck row d (d.first+k))=true := by
    unfold checkAuxDonor at hc
    simp only [Bool.and_eq_true,decide_eq_true_eq] at hc
    exact ⟨hc.1.1.1.1.1,hc.1.1.1.1.2,hc.1.1.1.2,hc.1.1.2,hc.1.2,hc.2⟩
  obtain ⟨hi,hj,hL,hR,hgeom,hmask⟩ := H
  obtain ⟨hdi,_,ha'⟩ := aux_legal_sound hi hL ha
  obtain ⟨hdj,_,hb'⟩ := aux_legal_sound hj hR hb
  obtain ⟨q,k,hgood,hlo,hhi⟩ := checkDonorLong_sound_witness hgeom hbox hx
    (old_shape hi ha) (old_shape hj hb)
  have hlo' : d.first≤k := hlo
  have hhi' : k≤d.last := hhi
  let z := (k-d.first).toNat
  have hz : z<(d.last-d.first+1).toNat := by dsimp [z]; omega
  have he : d.first+(z:Int)=k := by dsimp [z]; omega
  have hm := List.all_eq_true.mp hmask z (List.mem_range.mpr hz)
  rw [he] at hm
  exact ⟨q,k,hgood,hdi,hdj,hL,hR,ha',hb',hm⟩

theorem check_aux_tree_sound {row : RowData} {box : Box} {need : List Band}
    {tree : CoverTree TraceDonor} {a b r x : ℝ}
    (hc : check (checkAuxDonor row) box need tree=true)
    (hbox : InBox box a b r) (hx : Covers need x)
    (ha : Encl (shape row.i) a) (hb : Encl (shape row.j) b) :
    ∃ d, AuxGood row d a b r x := by
  let G := fun a b r x => Encl (shape row.i) a → Encl (shape row.j) b →
    ∃ d, AuxGood row d a b r x
  have H := Berstein.AdaptiveBudCoverTree.check_sound (Good:=G)
    (fun _ _ _ _ _ _ h hb hx h1 h2 => ⟨_,check_aux_donor_sound h hb hx h1 h2⟩)
    hbox hx hc
  exact H ha hb

#print axioms check_aux_donor_sound
#print axioms check_aux_tree_sound
end Berstein.HazelAuxDonorR13
