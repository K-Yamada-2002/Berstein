import R7EntryData
import PrefixSpectra

namespace Berstein.R7Entry
open HallRay.ContinuedFraction Berstein.DirectChart Berstein.PrefixPath
open Berstein.GuardCases Berstein.Splice20 Berstein.Pad20

def releaseLo : ℚ := 4373476835167 / 1000000000000
def releaseHi : ℚ := 437363719 / 100000000

theorem root_checked : ready r7 root = true := by decide +kernel
theorem children_checked : cert r7 root children = true := by decide +kernel
theorem release_in_inner :
    (inner root).lo ≤ releaseLo ∧ releaseHi ≤ (inner root).hi := by decide +kernel

theorem missing_child_rejected : cert r7 root [child0,child2] = false := by decide +kernel

theorem child_unticked_rejected :
    cert r7 root [child0,{child1 with bits := child1.bits.set child1.loType false},child2] = false := by
  decide +kernel

theorem bad_ratio_rejected :
    cert r7 root [child0,{child1 with ratioBin := ⟨1/25,1/10⟩},child2] = false := by
  decide +kernel

theorem bad_extension_rejected :
    cert r7 root [child0,{child1 with arms := ⟨child2.arms.right,child1.arms.left⟩},child2] = false := by
  decide +kernel

theorem entry_of_release (actual : Values root) (t : ℝ)
    (ht : t ∈ Set.Icc (releaseLo : ℝ) (releaseHi : ℝ)) :
    inBand actual t ∧ Physical r7 t root.arms := by
  have checked := ready_sound r7 root root_checked
  have h : (inner root).mem t :=
    ⟨(Rat.cast_le.mpr release_in_inner.1).trans ht.1,
      ht.2.trans (Rat.cast_le.mpr release_in_inner.2)⟩
  have b := inner_sound r7 root checked actual h
  exact ⟨b,inBand_physical r7 root checked actual b⟩

theorem one_step_of_release (actual : Values root) (t : ℝ)
    (ht : t ∈ Set.Icc (releaseLo : ℝ) (releaseHi : ℝ)) :
    ∃ d ∈ children, Ready r7 d ∧ Extends root.arms d.arms ∧
      totalLength root.arms < totalLength d.arms ∧
      ∀ w : Values d, inBand w t ∧ Physical r7 t d.arms :=
  cert_sound r7 root children children_checked actual (entry_of_release actual t ht).1

/-- The remaining R7 issue is now a single interface: preserve these physical
states with adopted, refining successor charts. This theorem does not assert
that the full fixed R7 table satisfies that interface. -/
theorem release_of_closed
    (S : Chart → Prop)
    (rootIn : S root)
    (step : ∀ c, S c → ∃ children, (∀ d ∈ children, S d) ∧ cert r7 c children = true)
    (guard : totalReplay r7 (fixtureLookup r7Cases) = true) :
    Set.Icc (releaseLo : ℝ) (releaseHi : ℝ) ⊆ markovSpectrum ∩ ternaryPerronSpectrum := by
  intro t ht
  let states : Chart → Prop := fun c => S c ∧ ∃ h : Ready r7 c, inBand (valuesOfReady r7 c h) t
  have ready0 := ready_sound r7 root root_checked
  have entry : ∃ c, states c ∧ c.arms = root.arms :=
    ⟨root,⟨rootIn,ready0,(entry_of_release (valuesOfReady r7 root ready0) t ht).1⟩,rfl⟩
  have closed : ∀ c, states c → ∃ d, states d ∧ Extends c.arms d.arms ∧
      totalLength c.arms < totalLength d.arms := by
    intro c hc
    obtain ⟨ch, hS, hcheck⟩ := step c hc.1
    obtain ⟨rc,bc⟩ := hc.2
    obtain ⟨d,hd,ready,ext,grow,band⟩ := cert_sound r7 c ch hcheck (valuesOfReady r7 c rc) bc
    exact ⟨d,⟨hS d hd,ready,(band (valuesOfReady r7 d ready)).1⟩,ext,grow⟩
  refine spectra_of_rooted_path r7 t root.arms states Chart.arms entry ?_ closed ?_ ?_ false ?_ ?_ ?_ ?_ ?_ ?_
  · rintro c ⟨_,hc,bc⟩
    exact inBand_physical r7 c hc (valuesOfReady r7 c hc) bc
  · decide +kernel
  · decide +kernel
  · simp [r7]
  · intro b hb
    simp [r7] at hb
    rcases hb with rfl | rfl | rfl | rfl | rfl | rfl | rfl <;> decide +kernel
  · exact r7_seam
  · decide +kernel
  · exact receipts_of_totalReplay _ _ guard
  · have eq : (r7.cap : ℝ) = (releaseLo : ℝ) := by norm_num [r7,releaseLo]
    rw [eq]; exact ht.1

#print axioms root_checked
#print axioms children_checked
#print axioms child_unticked_rejected
#print axioms one_step_of_release
#print axioms release_of_closed
end Berstein.R7Entry
