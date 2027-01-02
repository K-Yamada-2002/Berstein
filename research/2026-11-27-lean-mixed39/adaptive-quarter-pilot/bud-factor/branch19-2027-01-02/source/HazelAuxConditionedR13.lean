import HazelAuxConditionedGeomR13
namespace Berstein.HazelAuxConditionedR13
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudCoverTree Berstein.AdaptiveWidthGeometry
open Berstein.HazelAuxDonorR13 Berstein.HazelAuxGraphR13
open Berstein.HazelConditionedRatio19
set_option maxRecDepth 50000
set_option maxHeartbeats 8000000
/-- Certificate for one fixed move and a list of projected child bands
for each possible bin. New table lookup is only in that bin;
the auxiliary geometry still uses the full original landing range. -/
def sameMove (d e : TraceDonor) : Bool :=
  d.left==e.left && d.right==e.right && d.i==e.i && d.j==e.j &&
  d.first==e.first && d.last==e.last

def conditionedBox (row : RowData) (box : Box) (d : TraceDonor) (k : Int) : Box :=
  let p := widthPair (mappedRow row) box (mappedDonor d)
  {box with ratio:=conditionRatio box.ratio p.1 p.2 k}

def conditionedBinCheck (row : RowData) (box : Box) (d : TraceDonor) (k : Int)
    (target : Band) (ds : List (Donated TraceDonor)) : Bool :=
  let b := conditionedBox row box d k
  if b.ratio.2<b.ratio.1 then true else
    ds.all (fun e => sameMove d e.certificate &&
      checkDonorFine 8 (mappedRow row) b ⟨e.band,mappedDonor e.certificate⟩ &&
      auxTableCheck row e.certificate k) &&
    (residual [target] (ds.map Donated.band)).isEmpty

def checkAuxConditioned (row : RowData) (box : Box) (d : TraceDonor)
    (target : Band) (bins : Array (List (Donated TraceDonor))) : Bool :=
  row.i<56 && row.j<56 && auxLegal row.i d.left d.i && auxLegal row.j d.right d.j &&
  checkMovingGeom 16 (mappedRow row) box (mappedDonor d) &&
  bins.size=(d.last-d.first+1).toNat &&
  (List.range bins.size).all (fun j =>
    conditionedBinCheck row box d (d.first+j) target (bins[j]?.getD []))

theorem conditioned_aux_sound {row : RowData} {box : Box} {d : TraceDonor}
    {target : Band} {bins : Array (List (Donated TraceDonor))} {a b r x : ℝ}
    (hc : checkAuxConditioned row box d target bins=true) (hbox : InBox box a b r)
    (hx : Contains target x) (ha : Encl (shape row.i) a) (hb : Encl (shape row.j) b) :
    ∃ e, AuxGood row e a b r x := by
  unfold checkAuxConditioned at hc
  simp only [Bool.and_eq_true,decide_eq_true_eq] at hc
  obtain ⟨⟨⟨⟨⟨⟨hi,hj⟩,hL⟩,hR⟩,hgeom⟩,hsize⟩,hall⟩ := hc
  obtain ⟨hdi,_,ha'⟩ := aux_legal_sound hi hL ha
  obtain ⟨hdj,_,hb'⟩ := aux_legal_sound hj hR hb
  obtain ⟨k,hf,hl,hkl,hkh,hcond⟩ := possible_bin hgeom hbox
  change d.first≤k at hf
  change k≤d.last at hl
  let j := (k-d.first).toNat
  have hj' : j<bins.size := by rw [hsize]; dsimp [j]; omega
  have he : d.first+(j:Int)=k := by dsimp [j]; omega
  have hbin := List.all_eq_true.mp hall j (List.mem_range.mpr hj')
  rw [he] at hbin
  let ds := bins[j]?.getD []
  let bx := conditionedBox row box d k
  have hcb : InBox bx a b r := ⟨hbox.1,hbox.2.1,hcond⟩
  have hnon : ¬ bx.ratio.2<bx.ratio.1 := by
    intro h
    have h' : (bx.ratio.2:ℝ)<bx.ratio.1 := by exact_mod_cast h
    exact (not_lt_of_ge (hcb.2.2.1.trans hcb.2.2.2)) h'
  have hB : ds.all (fun e => sameMove d e.certificate &&
      checkDonorFine 8 (mappedRow row) bx ⟨e.band,mappedDonor e.certificate⟩ &&
      auxTableCheck row e.certificate k)=true ∧
      (residual [target] (ds.map Donated.band)).isEmpty=true := by
    simpa only [conditionedBinCheck,show conditionedBox row box d k=bx from rfl,hnon,if_false,
      Bool.and_eq_true] using hbin
  have hx' : Covers [target] x := ⟨target,by simp,hx⟩
  rcases residual_sound (ds:=ds.map Donated.band) hx' with h|h
  · obtain ⟨p,hp,hxp⟩ := h
    obtain ⟨e,hem,rfl⟩ := List.mem_map.mp hp
    have hh := List.all_eq_true.mp hB.1 e hem
    simp only [Bool.and_eq_true] at hh
    obtain ⟨⟨hmove,hdon⟩,hmask⟩ := hh
    simp only [sameMove,Bool.and_eq_true,beq_iff_eq] at hmove
    obtain ⟨⟨⟨⟨⟨hw,hv⟩,hei⟩,hej⟩,hef⟩,hel⟩ := hmove
    have hbounds : e.certificate.band.1≤e.certificate.band.2 ∧ e.certificate.band.2≤208 := by
      have hdon' := hdon
      unfold checkDonorFine at hdon'
      simp only [Bool.and_eq_true,decide_eq_true_eq,and_assoc] at hdon'
      obtain ⟨_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,hband,hmax,_⟩ := hdon'
      exact ⟨Nat.le_of_lt hband,hmax⟩
    obtain ⟨q,_,hgood,_,_⟩ := checkDonorFine_sound_witness hdon hcb hxp
      (old_shape hi ha) (old_shape hj hb)
    have hrange : -419≤k ∧ k<419 := by
      have hg := hgeom
      unfold checkMovingGeom at hg
      simp only [Bool.and_eq_true,decide_eq_true_eq,and_assoc] at hg
      obtain ⟨_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,hf0,_,hl0,_⟩ := hg
      change -419≤d.first at hf0
      change d.last<419 at hl0
      omega
    have hgood' : GoodAt (mappedRow row) (mappedDonor e.certificate) q k a b r x := by
      apply retarget_good hgood
      · simpa [hei,hej] using And.intro hdi hdj
      · exact hrange
      · exact hbounds.2
      · exact hbounds.1
      · simpa [hw,hv,hei,hej,mappedRow,mappedDonor] using hkl
      · simpa [hw,hv,hei,hej,mappedRow,mappedDonor] using hkh
    exact ⟨e.certificate,q,k,hgood',by simpa [hei] using hdi,by simpa [hej] using hdj,
      by simpa [hw,hei] using hL,by simpa [hv,hej] using hR,
      by simpa [hw,hei] using ha',by simpa [hv,hej] using hb',hmask⟩
  · have hnil : residual [target] (ds.map Donated.band)=[] := by simpa using hB.2
    rw [hnil] at h
    simp [Covers] at h

#print axioms possible_bin
#print axioms retarget_good
#print axioms conditioned_aux_sound
end Berstein.HazelAuxConditionedR13
