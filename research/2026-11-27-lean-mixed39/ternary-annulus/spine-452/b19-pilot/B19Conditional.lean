import B19Pad
import TernaryAnnulusWide
import SecondBoth

namespace Berstein.B19Guard
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases Berstein.OutwardGuard
open Berstein.GraphCertificate Berstein.TernaryGraphLift Berstein.SemanticAtlas
open Berstein.RootBridge Berstein.PrefixPath Berstein.ProfilePaths Berstein.TernaryMarkovReceipt
open Berstein.SuffixTransport Berstein.Pad20 Berstein.TernaryAnnulus.WideRoot
set_option maxHeartbeats 0

def lower : ℚ := 4373473241263 / 1000000000000
def upper : ℚ := 109336921 / 25000000

/-- The rational-enclosure route for B19. It assumes the concrete physical
and successor checks, not the transferred analytical closure statement. -/
theorem realize_of_rows {I : Input} {M : Model I profile} {alive : ByteArray}
    (tr : Transports M)
    (prep : ∀ i < I.states, SparseGraph.checkRatios (side I i) = true)
    (cells : Nat → List Cell)
    (checks : ∀ g < I.states*I.states,
      SparseGrouped.checkGeometry I alive g (cells g) = true ∨
        sparseGeometry I alive g (cells g) = true)
    (order : ∀ j < I.types, (band I j).lo ≤ (band I j).hi)
    (s : RealRow I M alive) {x : ℝ} (hx : x ∈ s.target)
    (hl : profile.leftRoot <+: s.left.map Subtype.val)
    (hr : profile.rightRoot <+: s.right.map Subtype.val) :
    ∃ a : BiSequence, (∀ k, (a k).val ≤ 3) ∧
      (∀ z d, rootAt profile z = some d → (a z).val = d) ∧
      ArmWindows profile (fun z => (a z).val) ∧
      (∀ n, Avoids profile ((pref (outwardLeft a 0) n).map Subtype.val)) ∧
      (∀ n, Avoids profile ((pref (outwardRight a 0) n).map Subtype.val)) ∧
      localValue a 0 = x := by
  let S := fun v : RealRow I M alive => x ∈ v.target
  obtain ⟨u,v,uf,vf,ul,vl,ua,va,he⟩ := realize_of_closed profile x s.arms S RealRow.arms
    ⟨s,hx,rfl⟩ (fun c hc => c.physical hc order)
    (fun c hc => by
      have step := match checks c.geometry c.gbound with
        | Or.inl ha => SparseGrouped.next_of_grouped tr prep cells c ha hc
        | Or.inr hb => next_of_sparse tr prep cells c hb hc
      obtain ⟨d,e,g,h⟩ := step
      exact ⟨d,h,e,g⟩)
  let a := rooted u v
  have a0 : (a 0).val = 3 := by
    change (rooted u v 0).val = 3
    rw [root_center]
    rfl
  have E : leftDigits a 0 = u := by
    have A : leftDigits a 0 = outwardLeft a 0 := by
      funext i
      unfold leftDigits outwardLeft
      congr 1
      omega
    exact A.trans (root_left u v)
  have F : rightDigits a 0 = v := by
    have A : rightDigits a 0 = outwardRight a 0 := by
      funext i
      unfold rightDigits outwardRight
      congr 1
    exact A.trans (root_right u v)
  exact ⟨a,root_ternary u v ul vl,
    root_fixed profile u v (smallerRoot profile.leftRoot s.left u hl uf)
      (smallerRoot profile.rightRoot s.right v hr vf),
    rooted_windows profile u v noEmpty ua va,
    (by simpa only [a,root_left] using ua),
    (by simpa only [a,root_right] using va),
    (by simpa only [localValue,a0,E,F,Nat.cast_ofNat] using he)⟩

theorem overlaps53 : SecondGuard.peakCap ≤ (upper : ℝ) := by
  exact SecondGuard.exact_bracket.2.trans (by norm_num [upper])

theorem rational_band_sound (I : Input) (D : Atlas) (A : ByteArray) (cells : Nat → List Cell)
    (entry : WideGraft)
    (hA : checkAtlas I D profile = true)
    (hR : checkWideRoot I D A profile entry.root entry.types = true)
    (hlo : entry.root.physical.lo ≤ lower)
    (hhi : upper ≤ entry.root.physical.hi)
    (hC : ∀ g < I.states*I.states, SparseGrouped.checkGeometry I A g (cells g) = true)
    (hP : ∀ i < I.states, SparseGraph.checkRatios (side I i) = true) :
    Set.Icc (lower : ℝ) (upper : ℝ) ⊆
      ternaryMarkovSpectrum ∩ Berstein.Perron.classicalSpectrum := by
  intro x hx
  let G := checkAtlas_sound I D profile hA
  have mem : entry.root.physical.mem x :=
    ⟨(Rat.cast_le.mpr hlo).trans hx.1,hx.2.trans (Rat.cast_le.mpr hhi)⟩
  obtain ⟨r,rl,rr,hxR⟩ := wide_entry G entry.root entry.types hR mem
  have order (j : Nat) (hj : j < I.types) : (band I j).lo ≤ (band I j).hi :=
    (of_decide_eq_true (G.bands j hj)).2.1
  obtain ⟨s,hs,fixed,bans,ul,vr,center⟩ :=
    realize_of_rows (G.transports noEmpty) hP cells (fun g hg => .inl (hC g hg))
      order r hxR rl rr
  have hc : (s 0).val = 3 := fixed 0 3 (by simp [rootAt])
  have E : leftDigits s 0 = outwardLeft s 0 := by
    funext k; unfold leftDigits outwardLeft; congr 1; omega
  have F : rightDigits s 0 = outwardRight s 0 := by
    funext k; unfold rightDigits outwardRight; congr 1
  have c : (3 : ℝ) + value 0 (outwardLeft s 0) + value 0 (outwardRight s 0) = x := by
    simpa only [localValue,E,F,hc,Nat.cast_ofNat] using center
  have gb : (4373473241263/1000000000000 : ℝ) ≤ x := by simpa [lower] using hx.1
  have peak (k : ℤ) : localValue s k ≤ localValue s 0 := by
    by_cases hk : k = 0
    · subst k; exact le_rfl
    · rw [center]
      have L : leftDigits s k = outwardLeft s k := by
        funext n; unfold leftDigits outwardLeft; congr 1; omega
      have R : rightDigits s k = outwardRight s k := by
        funext n; unfold rightDigits outwardRight; congr 1; omega
      simpa only [localValue,L,R] using (all_other_positions s hs fixed bans k hk).trans gb
  refine ⟨⟨s,hs,⟨localValue s 0,by rintro y ⟨k,rfl⟩; exact peak k⟩,
    center.symm.trans (markovValue_eq_of_dominant s 0 peak).symm⟩,?_⟩
  exact Berstein.Perron.perron_gt_two_subset_classical (ready.gtTwo.trans_le gb)
    (Berstein.FlexibleFamily.perron_of_arms ready
      (outwardLeft s 0) (outwardRight s 0) (fun _ => hs _) (fun _ => hs _)
      (Berstein.OutwardGuard.fixed_left_exact s fixed)
      (Berstein.OutwardGuard.fixed_right_exact s fixed) ul vr x gb c)

#print axioms overlaps53
#print axioms rational_band_sound
end Berstein.B19Guard
