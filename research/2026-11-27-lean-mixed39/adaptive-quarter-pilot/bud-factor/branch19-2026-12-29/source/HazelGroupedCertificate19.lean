import HazelBranchCertificate19
import HazelGroupedCensus19

/-! Replace the reference direct flag census by a verified grouped
lookup and a residual-row enumeration. All other certificate checks
remain exactly those of the original single pure checker. -/
namespace Berstein.HazelGroupedCertificate19
open Berstein.HazelBranchCertified19 Berstein.HazelBranchCertificate19
open Berstein.HazelChosenWidth19 Berstein.HazelFiniteChecks19 Berstein.HazelGroupedCensus19

set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

/-- Replace the ninth check, the direct residual census, with the
grouped completeness and row checks. No other check is changed. -/
def groupedChecks (c : Certificate) (groups : Groups) : List Bool :=
  c.checks.take 8 ++
    [groupCoverageCheck groups &&
      groupedResidualCheck (supportedBounds c.width) c.flags c.missing groups] ++
    c.checks.drop 9

def groupedCheck (c : Certificate) (groups : Groups) : Bool :=
  (groupedChecks c groups).all id

private theorem all_replace_middle {p s : List Bool} {old new : Bool}
    (h : (p++[new]++s).all id=true) (himp : new=true → old=true) :
    (p++[old]++s).all id=true := by
  simp only [List.all_append,List.all_cons,List.all_nil,id,Bool.and_eq_true,and_true] at h ⊢
  exact ⟨⟨h.1.1,himp h.1.2⟩,h.2⟩

/-- Grouped acceptance is stronger than reference checker
acceptance, allowing conservative extra groups without omitting
any required direct case. -/
theorem grouped_accepts_reference {c : Certificate} {groups : Groups}
    (hc : groupedCheck c groups=true) : c.check=true := by
  have H := all_replace_middle
    (p:=c.checks.take 8) (s:=c.checks.drop 9)
    (old:=residualCensusCheck (supportedBounds c.width) c.flags c.missing)
    (new:=groupCoverageCheck groups &&
      groupedResidualCheck (supportedBounds c.width) c.flags c.missing groups)
    hc (fun hb => direct_census_of_grouped
      (Bool.and_eq_true_iff.mp hb).1 (Bool.and_eq_true_iff.mp hb).2)
  exact H

theorem grouped_checked_interval_subset {c : Certificate} {groups : Groups}
    (hc : groupedCheck c groups=true) :
    Set.Icc (lower:ℝ) (upper:ℝ) ⊆
      Berstein.markovSpectrum ∩ Berstein.Perron.classicalSpectrum :=
  checked_interval_subset (grouped_accepts_reference hc)

/-- Practical group wrapper with each projected interval list
computed once per (row,candidate), just as in the native census. -/
def cachedGroupedCheck (c : Certificate) (groups : Groups) : Bool :=
  (c.checks.take 8 ++
    [groupCoverageCheck groups &&
      groupedCachedResidualCheck (supportedBounds c.width) c.flags c.missing groups] ++
    c.checks.drop 9).all id

theorem cached_grouped_check_exact (c : Certificate) (groups : Groups) :
    cachedGroupedCheck c groups=groupedCheck c groups := by
  unfold cachedGroupedCheck groupedCheck groupedChecks
  rw [grouped_cached_check_exact]

theorem cached_grouped_checked_interval_subset {c : Certificate} {groups : Groups}
    (hc : cachedGroupedCheck c groups=true) :
    Set.Icc (lower:ℝ) (upper:ℝ) ⊆
      Berstein.markovSpectrum ∩ Berstein.Perron.classicalSpectrum := by
  rw [cached_grouped_check_exact] at hc
  exact grouped_checked_interval_subset hc

#print axioms cached_grouped_check_exact
#print axioms cached_grouped_checked_interval_subset
#print axioms grouped_accepts_reference
#print axioms grouped_checked_interval_subset
end Berstein.HazelGroupedCertificate19
