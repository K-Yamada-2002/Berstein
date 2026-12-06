import OutwardAll
import R7Entry

namespace Berstein.OutwardGuard
open Berstein.DirectChart Berstein.PrefixPath

def entryChart : Chart := { Berstein.R7Entry.root with
  geometry := 3389, loType := 15, hiType := 15,
  bits := (List.replicate 15 false) ++ [true] ++ (List.replicate 16 false) }

def entryHi : ℚ := 109336921/25000000

theorem chart_checked : ready profile entryChart = true := by decide +kernel

theorem bracket_checked :
    (inner entryChart).lo ≤ profile.cap ∧ entryHi ≤ (inner entryChart).hi := by decide +kernel

theorem lower_sharp_inside_atom :
    (inner entryChart).lo ≤ 5466845879195051613/1250000000000000000 := by decide +kernel

theorem clear_bit_rejected :
    ready profile { entryChart with bits := List.replicate 32 false } = false := by decide +kernel

theorem root_geometry_entry (actual : Values entryChart) (t : ℝ)
    (ht : t ∈ Set.Icc (profile.cap : ℝ) (entryHi : ℝ)) :
    inBand actual t ∧ Physical profile t entryChart.arms := by
  have ready := ready_sound profile entryChart chart_checked
  have h : (inner entryChart).mem t :=
    ⟨(Rat.cast_le.mpr bracket_checked.1).trans ht.1, ht.2.trans (Rat.cast_le.mpr bracket_checked.2)⟩
  have b := inner_sound profile entryChart ready actual h
  exact ⟨b,inBand_physical profile entryChart ready actual b⟩

#print axioms bracket_checked
#print axioms lower_sharp_inside_atom
#print axioms clear_bit_rejected
#print axioms root_geometry_entry
end Berstein.OutwardGuard
