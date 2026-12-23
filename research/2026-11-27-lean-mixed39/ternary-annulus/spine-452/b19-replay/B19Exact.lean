import B19Entry
import B19SharpUpperGen

namespace Berstein.B19Sharp
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases Berstein.OutwardGuard
open Berstein.GraphCertificate Berstein.TernaryGraphLift Berstein.SemanticAtlas
open Berstein.TernaryMarkovReceipt Berstein.TernaryAnnulus.WideRoot
set_option maxHeartbeats 0

def centralFloor : ℚ := 437347324 / 100000000
def exactEntry : WideGraft :=
  { B19Guard.releaseEntry with root :=
    { B19Guard.releaseEntry.root with physical :=
      ⟨centralFloor,B19Guard.upper⟩ } }

theorem ready (inputs : GuardInputs) : Berstein.FlexibleFamily.Ready profile peak B19Guard.choosePad :=
  let r := B19Guard.ready
  ⟨r.ne,r.nonTwo,r.short,r.leftShort,r.rightShort,
    (show (2 : ℝ) < (testFloor : ℝ) by norm_num [testFloor]).trans_le test_le_peak,
    r.padDigit,r.pad,noncentral inputs⟩

/-- Acceptance of the immutable data and the exact guard give the reported
radical lower bound, without relying on any assertion about M minus L. -/
theorem exact_band_of_accept (I : Input) (D : Atlas) (A : ByteArray) (cells : Nat → List Cell)
    (inputs : GuardInputs)
    (hA : checkAtlas I D profile = true)
    (hR : checkWideRoot I D A profile exactEntry.root exactEntry.types = true)
    (hC : ∀ g < I.states*I.states, SparseGrouped.checkGeometry I A g (cells g) = true)
    (hP : ∀ i < I.states, SparseGraph.checkRatios (side I i) = true) :
    Set.Icc B19Guard.reportedSharp (B19Guard.upper : ℝ) ⊆
      ternaryMarkovSpectrum ∩ Berstein.Perron.classicalSpectrum := by
  rw [← peak_exact]
  intro x hx
  let G := checkAtlas_sound I D profile hA
  have low : (centralFloor : ℝ) ≤ peak := by
    exact (Rat.cast_le.mpr (show centralFloor ≤ testFloor by decide +kernel)).trans test_le_peak
  have mem : exactEntry.root.physical.mem x := ⟨low.trans hx.1,hx.2⟩
  obtain ⟨r,rl,rr,hxR⟩ := wide_entry G exactEntry.root exactEntry.types hR mem
  have order (j : Nat) (hj : j < I.types) : (band I j).lo ≤ (band I j).hi :=
    (of_decide_eq_true (G.bands j hj)).2.1
  obtain ⟨s,hs,fixed,bans,ul,vr,center⟩ :=
    B19Guard.realize_of_rows (G.transports B19Guard.noEmpty) hP cells (fun g hg => .inl (hC g hg))
      order r hxR rl rr
  have hc : (s 0).val = 3 := fixed 0 3 (by simp [rootAt])
  have E : leftDigits s 0 = outwardLeft s 0 := by
    funext k; unfold leftDigits outwardLeft; congr 1; omega
  have F : rightDigits s 0 = outwardRight s 0 := by
    funext k; unfold rightDigits outwardRight; congr 1
  have c : (3 : ℝ) + value 0 (outwardLeft s 0) + value 0 (outwardRight s 0) = x := by
    simpa only [localValue,E,F,hc,Nat.cast_ofNat] using center
  have p (k : ℤ) : localValue s k ≤ localValue s 0 := by
    by_cases hk : k = 0
    · subst k; exact le_rfl
    · rw [center]
      have L : leftDigits s k = outwardLeft s k := by
        funext n; unfold leftDigits outwardLeft; congr 1; omega
      have R : rightDigits s k = outwardRight s k := by
        funext n; unfold rightDigits outwardRight; congr 1; omega
      simpa only [localValue,L,R] using (noncentral inputs s hs fixed bans k hk).trans hx.1
  refine ⟨⟨s,hs,⟨localValue s 0,by rintro y ⟨k,rfl⟩; exact p k⟩,
    center.symm.trans (markovValue_eq_of_dominant s 0 p).symm⟩,?_⟩
  exact Berstein.Perron.perron_gt_two_subset_classical ((ready inputs).gtTwo.trans_le hx.1)
    (Berstein.FlexibleFamily.perron_of_arms (ready inputs)
      (outwardLeft s 0) (outwardRight s 0) (fun _ => hs _) (fun _ => hs _)
      (Berstein.OutwardGuard.fixed_left_exact s fixed)
      (Berstein.OutwardGuard.fixed_right_exact s fixed) ul vr x hx.1 c)

theorem exact_left_link {r : ℝ}
    (older : Set.Icc SecondGuard.peakCap r ⊆
      ternaryMarkovSpectrum ∩ Berstein.Perron.classicalSpectrum)
    (I : Input) (D : Atlas) (A : ByteArray) (cells : Nat → List Cell)
    (inputs : GuardInputs)
    (hA : checkAtlas I D profile = true)
    (hR : checkWideRoot I D A profile exactEntry.root exactEntry.types = true)
    (hC : ∀ g < I.states*I.states, SparseGrouped.checkGeometry I A g (cells g) = true)
    (hP : ∀ i < I.states, SparseGraph.checkRatios (side I i) = true) :
    Set.Icc B19Guard.reportedSharp r ⊆
      ternaryMarkovSpectrum ∩ Berstein.Perron.classicalSpectrum := by
  intro x hx
  by_cases h : x ≤ (B19Guard.upper : ℝ)
  · exact exact_band_of_accept I D A cells inputs hA hR hC hP ⟨hx.1,h⟩
  · exact older ⟨B19Guard.overlaps53.trans (le_of_lt (lt_of_not_ge h)),hx.2⟩

#print axioms exact_band_of_accept
#print axioms exact_left_link
end Berstein.B19Sharp
