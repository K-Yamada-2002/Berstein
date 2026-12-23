import AdaptiveBudSpectra

namespace Berstein.AdaptiveBudTraceCheck
open Berstein.AdaptiveBudPacket Berstein.AdaptiveBudCoverTree Berstein.AdaptiveWidthGeometry
open Berstein.GuardCases Berstein.Splice20 Berstein.Pad20

def withCoordinate (n : Node) (x : ℝ) : Node := {n with x := x}

theorem height_affine (rows : Array (List (Nat × Nat))) (n : Node) (w : PairWords) (x : ℝ) :
    physicalHeight rows (withCoordinate n x) w =
      (1-x)*physicalHeight rows (withCoordinate n 0) w +
      x*physicalHeight rows (withCoordinate n 1) w := by
  simp only [physicalHeight,withCoordinate,orientedTotal]
  ring

theorem height_between (rows : Array (List (Nat × Nat))) (n : Node) (w : PairWords)
    (l h t : ℝ) (horder : l ≤ h)
    (hmin : min (physicalHeight rows (withCoordinate n l) w) (physicalHeight rows (withCoordinate n h) w) ≤ t)
    (hmax : t ≤ max (physicalHeight rows (withCoordinate n l) w) (physicalHeight rows (withCoordinate n h) w)) :
    ∃ x, l ≤ x ∧ x ≤ h ∧ physicalHeight rows (withCoordinate n x) w = t := by
  let a := physicalHeight rows (withCoordinate n 0) w
  let b := physicalHeight rows (withCoordinate n 1) w
  rw [height_affine rows n w l, height_affine rows n w h] at hmin hmax
  change min ((1-l)*a+l*b) ((1-h)*a+h*b) ≤ t at hmin
  change t ≤ max ((1-l)*a+l*b) ((1-h)*a+h*b) at hmax
  by_cases hd : a=b
  · have el : (1-l)*a+l*b=a := by rw [← hd]; ring
    have eh : (1-h)*a+h*b=a := by rw [← hd]; ring
    rw [el,eh,min_self] at hmin
    rw [el,eh,max_self] at hmax
    have he : t=a := le_antisymm hmax hmin
    refine ⟨l,le_rfl,horder,?_⟩
    rw [height_affine rows n w l]
    exact el.trans he.symm
  · let x := (t-a)/(b-a)
    have he : (1-x)*a+x*b=t := by dsimp [x]; field_simp [sub_ne_zero.mpr (Ne.symm hd)]; ring
    refine ⟨x,?_,?_,?_⟩
    · by_cases hb : a < b
      · have hh : (1-l)*a+l*b ≤ (1-h)*a+h*b := by nlinarith [mul_nonneg (sub_nonneg.mpr horder) (sub_nonneg.mpr hb.le)]
        rw [min_eq_left hh] at hmin
        apply (le_div_iff₀ (sub_pos.mpr hb)).2
        linarith
      · have hb' : b<a := lt_of_le_of_ne (le_of_not_gt hb) (Ne.symm hd)
        have hh : (1-h)*a+h*b ≤ (1-l)*a+l*b := by nlinarith [mul_nonneg (sub_nonneg.mpr horder) (sub_nonneg.mpr hb'.le)]
        rw [max_eq_left hh] at hmax
        apply (le_div_iff_of_neg (sub_neg.mpr hb')).2
        linarith
    · by_cases hb : a < b
      · have hh : (1-l)*a+l*b ≤ (1-h)*a+h*b := by nlinarith [mul_nonneg (sub_nonneg.mpr horder) (sub_nonneg.mpr hb.le)]
        rw [max_eq_right hh] at hmax
        apply (div_le_iff₀ (sub_pos.mpr hb)).2
        linarith
      · have hb' : b<a := lt_of_le_of_ne (le_of_not_gt hb) (Ne.symm hd)
        have hh : (1-h)*a+h*b ≤ (1-l)*a+l*b := by nlinarith [mul_nonneg (sub_nonneg.mpr horder) (sub_nonneg.mpr hb'.le)]
        rw [min_eq_right hh] at hmin
        apply (div_le_iff_of_neg (sub_neg.mpr hb')).2
        linarith
    · rw [height_affine rows n w x]
      exact he

theorem spectra_from_band {rows : Array (List (Nat × Nat))} {certs : Array (CoverTree TraceDonor)}
    (hc : checkAll rows certs = true) (n : Node) (w : PairWords) (p : Profile)
    (hn : n.id < 7200) (hbox : InBox (canonicalBox (canonicalRow rows n.id) n.id) n.a n.b n.ratio)
    (hInv : PairInv rows n w)
    (hLegal : legal 0 w.left (canonicalRow rows n.id).i = true ∧ legal 0 w.right (canonicalRow rows n.id).j = true)
    (hleft : w.left = p.leftRoot) (hright : w.right = p.rightRoot)
    (hbans : p.bans = AdaptiveBudPacket.bans)
    (ne : ∀ b ∈ p.bans, b ≠ []) (rev : ∀ b ∈ p.bans, b.reverse ∈ p.bans)
    (long : Bool) (seamLaw : ∀ u v, Avoids p u → Avoids p v → Avoids p (seam long u v))
    (hcap : (18/5 : ℚ) ≤ p.cap)
    (hr : ∀ k : Int, k ≠ 0 → ∃ enc, Berstein.GuardCases.replay p (regionalCase k) enc = true)
    (band : Band) (hband : band ∈ canonicalNeed rows n.id) (horder : band.1 ≤ band.2)
    {t : ℝ}
    (hmin : min (physicalHeight rows (withCoordinate n band.1) w) (physicalHeight rows (withCoordinate n band.2) w) ≤ t)
    (hmax : t ≤ max (physicalHeight rows (withCoordinate n band.1) w) (physicalHeight rows (withCoordinate n band.2) w))
    (ht : (p.cap : ℝ) ≤ t) : t ∈ Berstein.markovSpectrum ∩ Berstein.Perron.classicalSpectrum := by
  obtain ⟨x,hx1,hx2,hxy⟩ := height_between rows n w band.1 band.2 t (by exact_mod_cast horder) hmin hmax
  have hN : Admissible rows (withCoordinate n x) := ⟨hn,hbox,⟨band,hband,hx1,hx2⟩⟩
  exact spectra_of_entry hc (withCoordinate n x) w p hN hInv hLegal hleft hright hbans ne rev long seamLaw hcap hr hxy ht

#print axioms spectra_from_band
end Berstein.AdaptiveBudTraceCheck
