import HazelCommonAxis19
import HazelMovingPair19

namespace Berstein.HazelCommonLink19
open Berstein.AdaptiveHazelPacket Berstein.AdaptiveHazelTraceCheck
open Berstein.AdaptiveBudCoverTree Berstein.AdaptiveWidthGeometry
open Berstein.HazelCommonSource19 Berstein.HazelMovingPair19
open Berstein.HazelHybridSafe19 Berstein.HazelFullWitness19
open Berstein.HazelBranch19
open Berstein.HazelRankPilot (RankMasks)
set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

def linkDiffs (row : RowData) (box : Box) (d e : TraceDonor) : Bnd × Bnd :=
  (axisDiff row.i d.left d.i d.band.2 e.left e.i e.band.1 box.left,
    if row.sign then
      axisDiff row.j e.right e.j (208-e.band.1) d.right d.j (208-d.band.2) box.right
    else axisDiff row.j d.right d.j d.band.2 e.right e.j e.band.1 box.right)

def commonLink (row : RowData) (box : Box) (d e : TraceDonor) : Bool :=
  let S := linkDiffs row box d e
  let lo := box.ratio.1
  let hi := box.ratio.2
  0≤lo && 0≤S.1.1+lo*S.2.1 && 0≤S.1.1+hi*S.2.1

theorem moving_facts {row : RowData} {box : Box} {d : TraceDonor}
    (h : checkMovingGeom 16 row box d=true) :
    row.i<42 ∧ row.j<42 ∧ d.i<42 ∧ d.j<42 ∧
    legal row.i d.left d.i=true ∧ legal row.j d.right d.j=true ∧
    fineAxisCheck row.i d.left d.i=true ∧ fineAxisCheck row.j d.right d.j=true ∧
    0≤box.left.1 ∧ 0≤box.right.1 := by
  unfold checkMovingGeom at h
  simp only [Bool.and_eq_true,decide_eq_true_eq] at h
  aesop

theorem affine_nonneg {a b lo hi r : ℝ} (hlo : lo≤r) (hhi : r≤hi)
    (h0 : 0≤a+lo*b) (h1 : 0≤a+hi*b) : 0≤a+r*b := by
  by_cases hb : 0≤b
  · have h := mul_le_mul_of_nonneg_right hlo hb
    linarith
  · have h := mul_le_mul_of_nonpos_right hhi (le_of_not_ge hb)
    linarith

theorem common_link_sound {row : RowData} {box : Box} {d e : TraceDonor} {a b r : ℝ}
    (hd : checkMovingGeom 16 row box d=true) (he : checkMovingGeom 16 row box e=true)
    (hc : commonLink row box d e=true) (hbox : InBox box a b r) :
    movingEnd row e a b r e.band.1 ≤ movingEnd row d a b r d.band.2 := by
  obtain ⟨hi,hj,hdi,hdj,hdL,hdR,hdcL,hdcR,hL,hR⟩ := moving_facts hd
  obtain ⟨_,_,hei,hej,heL,heR,hecL,hecR,_,_⟩ := moving_facts he
  obtain ⟨hd1,hd2,_,_⟩ := moving_band_valid hd
  obtain ⟨he1,he2,_,_⟩ := moving_band_valid he
  have he1' : e.band.1≤208 := by omega
  let S := linkDiffs row box d e
  have H : 0≤box.ratio.1 ∧ 0≤S.1.1+box.ratio.1*S.2.1 ∧
      0≤S.1.1+box.ratio.2*S.2.1 := by
    unfold commonLink at hc
    simp only [Bool.and_eq_true,decide_eq_true_eq] at hc
    exact ⟨hc.1.1,hc.1.2,hc.2⟩
  obtain ⟨hlo,h0,h1⟩ := H
  have hr0 : (0:ℝ)≤box.ratio.1 := by exact_mod_cast hlo
  have hr := hr0.trans hbox.2.2.1
  have h0' : (0:ℝ)≤(S.1.1:ℝ)+(box.ratio.1:ℝ)*(S.2.1:ℝ) := by exact_mod_cast h0
  have h1' : (0:ℝ)≤(S.1.1:ℝ)+(box.ratio.2:ℝ)*(S.2.1:ℝ) := by exact_mod_cast h1
  have hsum := affine_nonneg hbox.2.2.1 hbox.2.2.2 h0' h1'
  let dl := actualAxis row.i d.left d.i a
  let el := actualAxis row.i e.left e.i a
  let dr := actualAxis row.j d.right d.j b
  let er := actualAxis row.j e.right e.j b
  let dr' := if row.sign then (1-dr.2,1-dr.1) else dr
  let er' := if row.sign then (1-er.2,1-er.1) else er
  have hLeft : (S.1.1:ℝ)≤realKnot dl.1 dl.2 d.band.2-realKnot el.1 el.2 e.band.1 :=
    (axis_diff_sound hi hdi hei hdL heL hdcL hecL hL hbox.1 hd2 he1').1
  have hRight : (S.2.1:ℝ)≤realKnot dr'.1 dr'.2 d.band.2-realKnot er'.1 er'.2 e.band.1 := by
    cases hs : row.sign
    · simpa [S,linkDiffs,hs,dr',er',dr,er] using
        (axis_diff_sound hj hdj hej hdR heR hdcR hecR hR hbox.2.1 hd2 he1').1
    · have h := (axis_diff_sound hj hej hdj heR hdR hecR hdcR hR hbox.2.1
         (by omega : 208-e.band.1≤208) (by omega : 208-d.band.2≤208)).1
      dsimp [dr',er',S,linkDiffs] at *
      simp only [hs,if_true] at *
      rw [realKnot_reflect hd2,realKnot_reflect he1']
      linarith
  have hmul := mul_le_mul_of_nonneg_left hRight hr
  unfold movingEnd AdaptiveWidth.mix
  apply (div_le_div_iff_of_pos_right (by linarith : 0<1+r)).mpr
  change realKnot el.1 el.2 e.band.1 + r*realKnot er'.1 er'.2 e.band.1 ≤
    realKnot dl.1 dl.2 d.band.2 + r*realKnot dr'.1 dr'.2 d.band.2
  linarith

/-- Pointwise union of a chain of bands: each link can be certified
using the common shape, even when the two inward fixed hulls miss. -/
theorem chain_cover {α : Type} (L U : α→ℝ) (G : α→Prop)
    (a : α) (tail : List α) (x : ℝ)
    (hG : ∀ d∈a::tail, G d) (hL : L a≤x)
    (hU : x≤U (tail.getLastD a))
    (hLinks : (a::tail).IsChain fun d e => L e≤U d) :
    ∃ d∈a::tail, G d ∧ L d≤x ∧ x≤U d := by
  induction tail generalizing a with
  | nil =>
    exact ⟨a,by simp,hG a (by simp),hL,by simpa using hU⟩
  | cons b rest ih =>
    by_cases hx : x≤U a
    · exact ⟨a,by simp,hG a (by simp),hL,hx⟩
    · have H := List.isChain_cons_cons.mp hLinks
      have hB : L b≤x := H.1.trans (le_of_not_ge hx)
      have hU' : x≤U (rest.getLastD b) := by
        cases rest with
        | nil => simpa using hU
        | cons c cs => simpa [List.getLastD] using hU
      obtain ⟨d,hd,hg,hl,hu⟩ := ih b (fun d hd => hG d (by simp [hd]))
        hB hU' H.2
      exact ⟨d,by simp [hd],hg,hl,hu⟩

#print axioms common_link_sound
#print axioms chain_cover
end Berstein.HazelCommonLink19
