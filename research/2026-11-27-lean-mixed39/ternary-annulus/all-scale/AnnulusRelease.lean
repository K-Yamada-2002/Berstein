import AnnulusScaleGlue

namespace Berstein.TernaryAnnulus.Bands
open Berstein.GraphCertificate Berstein.SemanticAtlas Berstein.TernaryGraphLift
open Berstein.AnnulusAddresses Berstein.TernaryMarkovReceipt Berstein.GuardTree
set_option maxHeartbeats 0
set_option maxRecDepth 8000

noncomputable def loAt (r n : Nat) := pointAt r ((addressAt r).j-1) n
noncomputable def hiAt (r n : Nat) := pointAt r ((addressAt r).j+1) n

theorem adjacent_left {I : Input} {D : Atlas} {A : ByteArray}
    (G : Good I D Guard.profile) (hdim : I.states = 30)
    (hlab : atlasLabelsOK I D = true) (harms : seedArmsCheck I D = true)
    (had : allAddresses I A = true) (r n : Nat) (hr : r < 10) :
    loAt (r+1) n ≤ hiAt r n := by
  interval_cases r
  · change pointAt 1 25 n ≤ pointAt 0 28 n
    exact point_comparison n 0 28 1 25 (by decide +kernel)
  · change pointAt 2 24 n ≤ pointAt 1 27 n
    exact point_comparison n 1 27 2 24 (by decide +kernel)
  · change pointAt 3 21 n ≤ pointAt 2 26 n
    exact point_comparison n 2 26 3 21 (by decide +kernel)
  · change pointAt 4 23 n ≤ pointAt 3 23 n
    exact (point_touch G hdim hlab harms had 4 3 23 n (by decide) (by decide) rfl rfl rfl rfl).le
  · change pointAt 5 2 n ≤ pointAt 4 25 n
    exact point_comparison n 4 25 5 2 (by decide +kernel)
  · change pointAt 6 4 n ≤ pointAt 5 4 n
    exact (point_touch G hdim hlab harms had 6 5 4 n (by decide) (by decide) rfl rfl rfl rfl).le
  · change pointAt 7 1 n ≤ pointAt 6 6 n
    exact point_comparison n 6 6 7 1 (by decide +kernel)
  · change pointAt 8 3 n ≤ pointAt 7 3 n
    exact (point_touch G hdim hlab harms had 8 7 3 n (by decide) (by decide) rfl rfl rfl rfl).le
  · change pointAt 9 26 n ≤ pointAt 8 5 n
    exact point_comparison n 8 5 9 26 (by decide +kernel)
  · change pointAt 10 27 n ≤ pointAt 9 28 n
    exact point_comparison n 9 28 10 27 (by decide +kernel)

theorem adjacent_right {I : Input} {D : Atlas} {A : ByteArray}
    (G : Good I D Guard.profile) (hdim : I.states = 30)
    (hlab : atlasLabelsOK I D = true) (harms : seedArmsCheck I D = true)
    (had : allAddresses I A = true) (r n : Nat) (hr₀ : 11 ≤ r) (hr₁ : r < 18) :
    loAt (r+1) n ≤ hiAt r n := by
  interval_cases r
  · change pointAt 12 5 n ≤ pointAt 11 5 n
    exact (point_touch G hdim hlab harms had 12 11 5 n (by decide) (by decide) rfl rfl rfl rfl).le
  · change pointAt 13 27 n ≤ pointAt 12 7 n
    exact point_comparison n 12 7 13 27 (by decide +kernel)
  · change pointAt 14 29 n ≤ pointAt 13 29 n
    exact (point_touch G hdim hlab harms had 14 13 29 n (by decide) (by decide) rfl rfl rfl rfl).le
  · change pointAt 15 24 n ≤ pointAt 14 31 n
    exact point_comparison n 14 31 15 24 (by decide +kernel)
  · change pointAt 16 28 n ≤ pointAt 15 26 n
    exact point_comparison n 15 26 16 28 (by decide +kernel)
  · change pointAt 17 7 n ≤ pointAt 16 30 n
    exact point_comparison n 16 30 17 7 (by decide +kernel)
  · change pointAt 18 4 n ≤ pointAt 17 9 n
    exact point_comparison n 17 9 18 4 (by decide +kernel)

/-- Compose the physical realization and the actual finite gluing at every
insertion level. The only runtime inputs are the pinned finite checks in
the hypotheses. An ordinate below the guard can never be used to deduce
membership: the final intersection removes it. -/
theorem annulus_release_sound (I : Input) (D : Atlas) (A : ByteArray)
    (cells : Nat → List Cell)
    (hdim : I.states = 30) (hA : checkAtlas I D Guard.profile = true)
    (hlab : atlasLabelsOK I D = true) (harms : seedArmsCheck I D = true)
    (had : allAddresses I A = true)
    (hc : ∀ g < I.states*I.states, SparseGrouped.checkGeometry I A g (cells g) = true)
    (hp : ∀ i < I.states, SparseGraph.checkRatios (side I i) = true) :
    Set.Icc (height+normalized 0 26 1) (height+normalized 18 6 1) ∩
      Set.Ici (451/100 : ℝ) ⊆ ternaryMarkovSpectrum ∩ Berstein.Perron.classicalSpectrum := by
  let G := checkAtlas_sound I D Guard.profile hA
  let S := (ternaryMarkovSpectrum ∩ Berstein.Perron.classicalSpectrum) ∪
    Set.Iio (451/100 : ℝ)
  have mem (n r : Nat) (hr : r < 19) : Set.Icc (loAt r n) (hiAt r n) ⊆ S := by
    intro x h
    by_cases b : (451/100 : ℝ) ≤ x
    · exact Or.inl (actual_seed_sounds G hdim hlab harms had cells hc hp _ _ hr ⟨h,b⟩)
    · exact Or.inr (lt_of_not_ge b)
  have left (n : Nat) : Set.Icc (loAt 0 n) (hiAt 10 n) ⊆ S :=
    range_chain 0 10 (fun r _ h => mem n r (by omega))
      (fun r _ h => adjacent_left G hdim hlab harms had r n h)
  have right (n : Nat) : Set.Icc (loAt 11 n) (hiAt 18 n) ⊆ S :=
    range_chain 11 7 (fun r _ h => mem n r (by omega))
      (fun r a b => adjacent_right G hdim hlab harms had r n a b)
  have res := normalized_annulus (l₀ := normalized 0 26) (l₁ := normalized 10 29)
    (r₀ := normalized 11 3) (r₁ := normalized 18 6)
    (S := S) (b := height) (Or.inl height_mem) left right left_link right_link
    (normalized_continuousAt _ _) (normalized_continuousAt _ _)
  intro x hx
  exact (res hx.1).resolve_right (fun h => (not_lt_of_ge (Set.mem_Ici.mp hx.2)) (Set.mem_Iio.mp h))

theorem scalar_box {e : ScaleExpr} {t : ℝ}
    (ht : t ∈ Set.Icc 0 1) (h : e.tryPositive boxes unitBox = true) :
    0 < e.value cfCoef t :=
  e.tryPositive_sound (compatible_sound (prefix_coefficientInput_sound _ seed_prefix))
    (boundedScale ht) h

theorem height_trap :
    (451050435180515/100000000000000 : ℝ) < height ∧
      height < (451050435180517/100000000000000 : ℝ) := by
  have sl : (360555127546398/100000000000000 : ℝ) < Real.sqrt 13 := by
    by_contra! q
    have Q := mul_nonneg (sub_nonneg.mpr q) (show
      0 ≤ (360555127546398/100000000000000 : ℝ)+Real.sqrt 13 by positivity)
    nlinarith only [Q,sqrt13_sq]
  have sr : Real.sqrt 13 < (360555127546400/100000000000000 : ℝ) := by
    by_contra! q
    have Q := mul_nonneg (sub_nonneg.mpr q) (show
      0 ≤ Real.sqrt 13+(360555127546400/100000000000000 : ℝ) by positivity)
    nlinarith only [Q,sqrt13_sq]
  rw [height_eq]
  constructor <;> linarith

theorem spans_published_bounds :
    height + normalized 0 26 1 ≤ (451050429/100000000 : ℝ) ∧
    (451050502/100000000 : ℝ) ≤ height + normalized 18 6 1 := by
  have low := scalar_box (show (1 : ℝ) ∈ Set.Icc 0 1 by norm_num)
    (e := .sub (.rat (-621/10000000000)) (rowVal 0 26 .time)) (by decide +kernel)
  have high := scalar_box (show (1 : ℝ) ∈ Set.Icc 0 1 by norm_num)
    (e := .sub (rowVal 18 6 .time) (.rat (67/100000000))) (by decide +kernel)
  change 0 < ((-621/10000000000 : ℚ) : ℝ) - normalized 0 26 1 at low
  change 0 < normalized 18 6 1 - ((67/100000000 : ℚ) : ℝ) at high
  push_cast at low high
  exact ⟨by linarith [height_trap.2], by linarith [height_trap.1]⟩

theorem annulus_rational_release (I : Input) (D : Atlas) (A : ByteArray)
    (cells : Nat → List Cell)
    (hdim : I.states = 30) (hA : checkAtlas I D Guard.profile = true)
    (hlab : atlasLabelsOK I D = true) (harms : seedArmsCheck I D = true)
    (had : allAddresses I A = true)
    (hc : ∀ g < I.states*I.states, SparseGrouped.checkGeometry I A g (cells g) = true)
    (hp : ∀ i < I.states, SparseGraph.checkRatios (side I i) = true) :
    Set.Icc (451050429/100000000 : ℝ) (451050502/100000000 : ℝ) ⊆
      ternaryMarkovSpectrum ∩ Berstein.Perron.classicalSpectrum := by
  intro x hx
  exact annulus_release_sound I D A cells hdim hA hlab harms had hc hp
    ⟨⟨spans_published_bounds.1.trans hx.1,hx.2.trans spans_published_bounds.2⟩,
      (by norm_num : (451/100 : ℝ) ≤ (451050429/100000000 : ℝ)).trans hx.1⟩

#print axioms annulus_release_sound
#print axioms annulus_rational_release
end Berstein.TernaryAnnulus.Bands
