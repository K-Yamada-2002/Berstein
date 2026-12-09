import AnnulusReuseData
import AnnulusRelease
import Reuse1211Guard
import Reuse1212Guard

namespace Berstein.AnnulusReuse
open Berstein.GuardTree Berstein.GuardCases Berstein.GuardedFamily
open Berstein.GraphCertificate Berstein.SemanticAtlas Berstein.TernaryGraphLift
open Berstein.TernaryMarkovReceipt Berstein.TernaryAnnulus.WideRoot
open Berstein.TernaryAnnulus
set_option maxHeartbeats 0

def profileOf (b : Bool) : Profile := if b then Guard1212.profile else Guard1211.profile

theorem ready (b : Bool) : Ready (profileOf b) := by
  cases b
  · exact ⟨Guard.noEmpty,Guard.nonTwo,Guard.short,by decide,by decide,
      by norm_num [profileOf,Guard1211.profile],Guard.outward_one_side,
      by simpa [profileOf,Guard1211.profile] using Guard1211.all_other_positions⟩
  · exact ⟨Guard.noEmpty,Guard.nonTwo,Guard.short,by decide,by decide,
      by norm_num [profileOf,Guard1212.profile],Guard.outward_one_side,
      by simpa [profileOf,Guard1212.profile] using Guard1212.all_other_positions⟩

def covered (I : Input) (D : Atlas) (A : ByteArray) : Bool :=
  Berstein.FiniteCover.check (fun B : Bool × WideGraft => ⟨B.2.root.physical.lo,B.2.root.physical.hi⟩)
    (fun l r : ℚ => decide (l ≤ r))
    (fun B => checkWideRoot I D A (profileOf B.1) B.2.root B.2.types) span.lo span.hi roots

theorem reuse_sound (I : Input) (D : Atlas) (A : ByteArray) (cells : Nat → List Cell)
    (hA : ∀ b : Bool, checkAtlas I D (profileOf b) = true) (hR : covered I D A = true)
    (hC : ∀ g < I.states*I.states, SparseGrouped.checkGeometry I A g (cells g) = true)
    (hP : ∀ i < I.states, SparseGraph.checkRatios (side I i) = true) :
    Set.Icc (span.lo : ℝ) (span.hi : ℝ) ⊆ ternaryMarkovSpectrum ∩ Berstein.Perron.classicalSpectrum := by
  intro x hx
  obtain ⟨B,_,hb,hm⟩ := Berstein.FiniteCover.check_sound
    (fun B : Bool × WideGraft => ⟨B.2.root.physical.lo,B.2.root.physical.hi⟩)
    (fun l r : ℚ => decide (l ≤ r))
    (fun B => checkWideRoot I D A (profileOf B.1) B.2.root B.2.types)
    (fun q => (q:ℝ)) (fun _ _ h => Rat.cast_le.mpr (of_decide_eq_true h))
    span.lo span.hi roots hR x hx
  have G := checkAtlas_sound I D _ (hA B.1)
  obtain ⟨s,l,r,mem⟩ := wide_entry G B.2.root B.2.types hb hm
  have order (j : ℕ) (hj : j < I.types) : (band I j).lo ≤ (band I j).hi :=
    (of_decide_eq_true (G.bands j hj)).2.1
  obtain ⟨a,hd,hf,hw,ul,vr,hh⟩ := realize_of_rows (ready B.1)
    (G.transports (ready B.1).ne) hP cells (fun g hg => .inl (hC g hg)) order s mem l r
  have cap : (profileOf B.1).cap ≤ span.lo := by
    cases B.1 <;> decide +kernel
  exact rooted_both (ready B.1) a hd hf hw ul vr ((Rat.cast_le.mpr cap).trans hx.1) hh

theorem joined_sound (I : Input) (D : Atlas) (A : ByteArray) (cells : Nat → List Cell)
    (hdim : I.states = 30)
    (hA : checkAtlas I D Guard.profile = true)
    (hA' : ∀ b : Bool, checkAtlas I D (profileOf b) = true)
    (hlab : Bands.atlasLabelsOK I D = true)
    (harms : Bands.seedArmsCheck I D = true)
    (had : Berstein.AnnulusAddresses.allAddresses I A = true)
    (hR : covered I D A = true)
    (hWide : coveredWide I D A Guard.profile FiniteGraft.span FiniteGraft.roots = true)
    (hC : ∀ g < I.states*I.states, SparseGrouped.checkGeometry I A g (cells g) = true)
    (hP : ∀ i < I.states, SparseGraph.checkRatios (side I i) = true) :
    Set.Icc (28183/6250 : ℝ) (451125527/100000000 : ℝ) ⊆
      ternaryMarkovSpectrum ∩ Berstein.Perron.classicalSpectrum := by
  intro x hx
  by_cases B : x ≤ (451050429/100000000 : ℝ)
  · exact reuse_sound I D A cells hA' hR hC hP (by simpa [span] using And.intro hx.1 B)
  have lb := (lt_of_not_ge B).le
  by_cases C : x ≤ (451050502/100000000 : ℝ)
  · exact Bands.annulus_rational_release I D A cells hdim hA hlab harms had hC hP ⟨lb,C⟩
  have lo : (225525247/50000000 : ℝ) ≤ x :=
    (by norm_num : (225525247/50000000 : ℝ) ≤ (451050502/100000000 : ℝ)).trans (lt_of_not_ge C).le
  exact FiniteGraft.finite_release_sound I D A cells hA hWide hC hP
    (by simpa [FiniteGraft.span] using And.intro lo hx.2)

#print axioms reuse_sound
#print axioms joined_sound
end Berstein.AnnulusReuse
