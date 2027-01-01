import HazelMovingGeom19

/-! Two admissible successor bands may cover a fixed parent band even
when neither has a fixed inward overlap with the other. The same
physical width ratio r must be used in comparing the two moving bands. -/
namespace Berstein.HazelMovingPair19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudPacket (reflect_bounds)
open Berstein.AdaptiveBudCoverTree Berstein.AdaptiveWidthGeometry
open Berstein.HazelBranch19 Berstein.HazelProtectOne19
open Berstein.HazelHybridSafe19 Berstein.HazelProtectRecursive19
open Berstein.HazelFullWitness19
open Berstein.HazelRankPilot (RankMasks)
set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

def movingBounds (row : RowData) (d : TraceDonor) (box : Box) (k : Nat) : Bnd × Bnd :=
  let p := fineAxisAt row.i d.left d.i box.left
  let q := fineAxisAt row.j d.right d.j box.right
  let z0 := if row.sign then reflect q.2.1 else q.1
  let z1 := if row.sign then reflect q.1 else q.2.1
  ((knot p.1 k false,knot p.2.1 k true),(knot z0 k false,knot z1 k true))

theorem moving_bounds_sound {row : RowData} {d : TraceDonor} {box : Box} {a b r : ℝ}
    {k : Nat} (hc : checkMovingGeom 16 row box d=true) (hk : k≤208)
    (hbox : InBox box a b r) :
    let l := actualAxis row.i d.left d.i a
    let t := actualAxis row.j d.right d.j b
    let y := if row.sign then (1-t.2,1-t.1) else t
    Encl (movingBounds row d box k).1 (realKnot l.1 l.2 k) ∧
    Encl (movingBounds row d box k).2 (realKnot y.1 y.2 k) := by
  have H : row.i<42 ∧ row.j<42 ∧ d.i<42 ∧ d.j<42 ∧
      legal row.i d.left d.i=true ∧ legal row.j d.right d.j=true ∧
      fineAxisCheck row.i d.left d.i=true ∧ fineAxisCheck row.j d.right d.j=true ∧
      0≤box.left.1 ∧ 0≤box.right.1 := by
    unfold checkMovingGeom at hc
    simp only [Bool.and_eq_true,decide_eq_true_eq] at hc
    aesop
  obtain ⟨hi,hj,hdi,hdj,hL,hR,hcL,hcR,hL0,hR0⟩ := H
  obtain ⟨hLe,_⟩ := fineAxisAt_sound hi hdi hL hcL hL0 hbox.1 (legal_digits hL)
  obtain ⟨hRe,_⟩ := fineAxisAt_sound hj hdj hR hcR hR0 hbox.2.1 (legal_digits hR)
  dsimp [movingBounds]
  constructor
  · exact knot_bounds hLe hk
  · cases hs : row.sign
    · simp only [hs,Bool.false_eq_true,if_false]
      exact knot_bounds hRe hk
    · simp only [hs,if_true]
      exact knot_bounds (reflect_bounds hRe) hk

theorem moving_band_valid {row : RowData} {d : TraceDonor} {box : Box}
    (h : checkMovingGeom 16 row box d=true) :
    d.band.1<d.band.2 ∧ d.band.2≤208 ∧ d.left.length≤8 ∧ d.right.length≤8 := by
  unfold checkMovingGeom at h
  simp only [Bool.and_eq_true,decide_eq_true_eq] at h
  aesop

def movingHybrid (flags : Flags) (bank : Bank) (row : RowData) (masks : RankMasks)
    (level : Nat) (box : Box) (d : TraceDonor) : Bool :=
  checkMovingGeom 16 row box d && rankBandCheck row masks level d &&
  terminalOk row d && hybridBand flags bank row d

theorem moving_hybrid_good {flags : Flags} {bank : Bank} {row : RowData}
    {masks : RankMasks} {level : Nat} {box : Box} {d : TraceDonor} {a b r x : ℝ}
    (hc : movingHybrid flags bank row masks level box d=true)
    (hbox : InBox box a b r) (hlo : movingEnd row d a b r d.band.1≤x)
    (hhi : x≤movingEnd row d a b r d.band.2)
    (hS1 : Encl sides[row.i]!.shape a) (hS2 : Encl sides[row.j]!.shape b) :
    FullHybridGood flags bank row masks level a b r x := by
  simp only [movingHybrid,Bool.and_eq_true] at hc
  obtain ⟨⟨⟨hg,hr⟩,ht⟩,hf⟩ := hc
  obtain ⟨q,k,hgood,hk1,hk2⟩ := moving_geom_sound_witness hg hbox hlo hhi hS1 hS2
  obtain ⟨h1,h2,h3,h4⟩ := moving_band_valid hg
  exact ⟨d,q,k,hgood,hk1,hk2,h1,h2,⟨h3,h4⟩,hr,ht,hf⟩

theorem mix_order {x y u v low high r : ℝ} (hl : 0≤low) (ha : low≤r) (hb : r≤high)
    (h0 : AdaptiveWidth.mix x y low ≤ AdaptiveWidth.mix u v low)
    (h1 : AdaptiveWidth.mix x y high ≤ AdaptiveWidth.mix u v high) :
    AdaptiveWidth.mix x y r ≤ AdaptiveWidth.mix u v r := by
  unfold AdaptiveWidth.mix at *
  have hr : 0≤r := hl.trans ha
  have hh : 0≤high := hr.trans hb
  have a := (div_le_div_iff_of_pos_right (by linarith : 0<1+low)).mp h0
  have b := (div_le_div_iff_of_pos_right (by linarith : 0<1+high)).mp h1
  apply (div_le_div_iff_of_pos_right (by linarith : 0<1+r)).mpr
  by_cases h : y≤v
  · have H := mul_le_mul_of_nonneg_right ha (sub_nonneg.mpr h)
    nlinarith
  · have H := mul_le_mul_of_nonneg_right hb (sub_nonneg.mpr (le_of_not_ge h))
    nlinarith

theorem mix_mono {x y u v r : ℝ} (hr : 0≤r) (hx : x≤u) (hy : y≤v) :
    AdaptiveWidth.mix x y r ≤ AdaptiveWidth.mix u v r := by
  unfold AdaptiveWidth.mix
  apply div_le_div_of_nonneg_right _ (by linarith)
  exact add_le_add hx (mul_le_mul_of_nonneg_left hy hr)

def lowerMix (s : Bnd × Bnd) (r : Rat) := mix s.1.1 s.2.1 r
def upperMix (s : Bnd × Bnd) (r : Rat) := mix s.1.2 s.2.2 r

theorem mix_cast (x y t : Rat) :
    (mix x y t : ℝ)=AdaptiveWidth.mix (x:ℝ) (y:ℝ) (t:ℝ) := by
  unfold mix AdaptiveBudPacket.mix AdaptiveWidth.mix
  push_cast
  rfl

def pairCheck (flags : Flags) (bank : Bank) (row : RowData) (masks : RankMasks)
    (level : Nat) (box : Box) (need : Band) (d e : TraceDonor) : Bool :=
  let L := movingBounds row d box d.band.1
  let U := movingBounds row d box d.band.2
  let V := movingBounds row e box e.band.1
  let H := movingBounds row e box e.band.2
  let lo := box.ratio.1
  let hi := box.ratio.2
  movingHybrid flags bank row masks level box d &&
  movingHybrid flags bank row masks level box e &&
  0≤lo &&
  upperMix L lo≤need.1 && upperMix L hi≤need.1 &&
  upperMix V lo≤lowerMix U lo && upperMix V hi≤lowerMix U hi &&
  need.2≤lowerMix H lo && need.2≤lowerMix H hi

theorem moving_end_bounds {row : RowData} {d : TraceDonor} {box : Box} {a b r : ℝ}
    {k : Nat} (hc : checkMovingGeom 16 row box d=true) (hk : k≤208)
    (hbox : InBox box a b r) (hr : 0≤r) :
    let S := movingBounds row d box k
    AdaptiveWidth.mix (S.1.1:ℝ) (S.2.1:ℝ) r ≤ movingEnd row d a b r k ∧
      movingEnd row d a b r k ≤ AdaptiveWidth.mix (S.1.2:ℝ) (S.2.2:ℝ) r := by
  obtain ⟨hl,hh⟩ := moving_bounds_sound hc hk hbox
  unfold movingEnd
  exact ⟨mix_mono hr hl.1 hh.1,mix_mono hr hl.2 hh.2⟩

theorem pair_check_sound {flags : Flags} {bank : Bank} {row : RowData} {masks : RankMasks}
    {level : Nat} {box : Box} {need : Band} {d e : TraceDonor} {a b r x : ℝ}
    (hc : pairCheck flags bank row masks level box need d e=true)
    (hbox : InBox box a b r) (hx : Contains need x)
    (ha : Encl sides[row.i]!.shape a) (hb : Encl sides[row.j]!.shape b) :
    FullHybridGood flags bank row masks level a b r x := by
  let L := movingBounds row d box d.band.1
  let U := movingBounds row d box d.band.2
  let V := movingBounds row e box e.band.1
  let H := movingBounds row e box e.band.2
  let lo := box.ratio.1
  let hi := box.ratio.2
  have HC : movingHybrid flags bank row masks level box d=true ∧
      movingHybrid flags bank row masks level box e=true ∧ 0≤lo ∧
      upperMix L lo≤need.1 ∧ upperMix L hi≤need.1 ∧
      upperMix V lo≤lowerMix U lo ∧ upperMix V hi≤lowerMix U hi ∧
      need.2≤lowerMix H lo ∧ need.2≤lowerMix H hi := by
    unfold pairCheck at hc
    simp only [Bool.and_eq_true,decide_eq_true_eq] at hc
    aesop
  obtain ⟨hd,he,hlo,hL0,hL1,hV0,hV1,hH0,hH1⟩ := HC
  have hdg : checkMovingGeom 16 row box d=true := by
    simp only [movingHybrid,Bool.and_eq_true] at hd
    exact hd.1.1.1
  have heg : checkMovingGeom 16 row box e=true := by
    simp only [movingHybrid,Bool.and_eq_true] at he
    exact he.1.1.1
  obtain ⟨hd1,hd2,_,_⟩ := moving_band_valid hdg
  obtain ⟨he1,he2,_,_⟩ := moving_band_valid heg
  have hLk : d.band.1≤208 := by omega
  have hVk : e.band.1≤208 := by omega
  have h0 : (0:ℝ)≤lo := by exact_mod_cast hlo
  have hr : 0≤r := h0.trans hbox.2.2.1
  obtain ⟨_,hL⟩ := moving_end_bounds hdg hLk hbox hr
  obtain ⟨hU,_⟩ := moving_end_bounds hdg hd2 hbox hr
  obtain ⟨_,hV⟩ := moving_end_bounds heg hVk hbox hr
  obtain ⟨hH,_⟩ := moving_end_bounds heg he2 hbox hr
  have hL0' : AdaptiveWidth.mix (L.1.2:ℝ) (L.2.2:ℝ) (lo:ℝ)≤(need.1:ℝ) := by
    rw [← mix_cast]; exact_mod_cast hL0
  have hL1' : AdaptiveWidth.mix (L.1.2:ℝ) (L.2.2:ℝ) (hi:ℝ)≤(need.1:ℝ) := by
    rw [← mix_cast]; exact_mod_cast hL1
  have hH0' : (need.2:ℝ)≤AdaptiveWidth.mix (H.1.1:ℝ) (H.2.1:ℝ) (lo:ℝ) := by
    rw [← mix_cast]; exact_mod_cast hH0
  have hH1' : (need.2:ℝ)≤AdaptiveWidth.mix (H.1.1:ℝ) (H.2.1:ℝ) (hi:ℝ) := by
    rw [← mix_cast]; exact_mod_cast hH1
  have hV0' : AdaptiveWidth.mix (V.1.2:ℝ) (V.2.2:ℝ) (lo:ℝ)≤
      AdaptiveWidth.mix (U.1.1:ℝ) (U.2.1:ℝ) (lo:ℝ) := by
    rw [← mix_cast,← mix_cast]; exact_mod_cast hV0
  have hV1' : AdaptiveWidth.mix (V.1.2:ℝ) (V.2.2:ℝ) (hi:ℝ)≤
      AdaptiveWidth.mix (U.1.1:ℝ) (U.2.1:ℝ) (hi:ℝ) := by
    rw [← mix_cast,← mix_cast]; exact_mod_cast hV1
  have hself (w t : ℝ) (ht : 0≤t) : AdaptiveWidth.mix w w t=w := by
    unfold AdaptiveWidth.mix
    have h : 1+t≠0 := by linarith
    field_simp [h]
  have hLl : AdaptiveWidth.mix (L.1.2:ℝ) (L.2.2:ℝ) r ≤ (need.1:ℝ) := by
    have hh : 0≤(hi:ℝ) := hr.trans hbox.2.2.2
    rw [← hself (need.1:ℝ) r hr]
    exact mix_order h0 hbox.2.2.1 hbox.2.2.2 (by rw [hself _ _ h0]; exact hL0') (by rw [hself _ _ hh]; exact hL1')
  have hHh : (need.2:ℝ) ≤ AdaptiveWidth.mix (H.1.1:ℝ) (H.2.1:ℝ) r := by
    have hh : 0≤(hi:ℝ) := hr.trans hbox.2.2.2
    rw [← hself (need.2:ℝ) r hr]
    exact mix_order h0 hbox.2.2.1 hbox.2.2.2 (by rw [hself _ _ h0]; exact hH0') (by rw [hself _ _ hh]; exact hH1')
  have hov : movingEnd row e a b r e.band.1≤movingEnd row d a b r d.band.2 :=
    hV.trans ((mix_order h0 hbox.2.2.1 hbox.2.2.2 hV0' hV1').trans hU)
  by_cases h : x≤movingEnd row d a b r d.band.2
  · exact moving_hybrid_good hd hbox (hL.trans (hLl.trans hx.1)) h ha hb
  · exact moving_hybrid_good he hbox (hov.trans (le_of_not_ge h)) (hx.2.trans (hHh.trans hH)) ha hb

#print axioms pair_check_sound
end Berstein.HazelMovingPair19
