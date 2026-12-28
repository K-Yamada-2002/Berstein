import HazelPrefixHeight19
import HazelFlagCensus19

/-! Exact necessary height test for an actual pair of growing suffixes.
The finite geometry check is the same predicate replayed by
HazelFlagReplay19; the proof explicitly consumes all four digits of
the other arm, and the actual full remainder on the marked arm. -/
namespace Berstein.HazelActualHeightTest19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveWidthGeometry Berstein.AdaptiveBudCoverTree
open Berstein.HazelBranch19 Berstein.HazelFlagCensus19 Berstein.HazelFlagHeight19
open Berstein.HazelPrefixHeight19 HallRay.ContinuedFraction
set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

def axisGood (i : Nat) (w : List Nat) (j : Nat) : Bool :=
  i<42 && j<42 && legal i w j && axisCheck i w j && decide (0≤sides[i]!.shape.1)

def flagGeometryCheck : Bool :=
  cutCandidates.all (fun c => axisGood c.landing c.remain c.last) &&
  (List.range 42).all (fun i =>
    (Berstein.HazelRankPilot.wordsExact 4).all (fun w =>
      match walk i w with | none => true | some j => axisGood i w j))

theorem axisGood_sound {i j : Nat} {w : List Nat} (h : axisGood i w j=true) :
    i<42 ∧ j<42 ∧ legal i w j=true ∧ axisCheck i w j=true ∧ 0≤sides[i]!.shape.1 := by
  simp only [axisGood,Bool.and_eq_true,decide_eq_true_eq] at h
  exact ⟨h.1.1.1.1,h.1.1.1.2,h.1.1.2,h.1.2,h.2⟩

theorem four_digit_axis {i j : Nat} {w : List Nat} (h : flagGeometryCheck=true)
    (hi : i<42) (hd : goodDigits w) (hlen : w.length=4) (hw : walk i w=some j) :
    axisGood i w j=true := by
  have hm := Berstein.HazelRankPilot.wordsExact_complete hd
  rw [hlen] at hm
  have H := List.all_eq_true.mp (List.all_eq_true.mp (Bool.and_eq_true_iff.mp h).2 i
    (List.mem_range.mpr hi)) w hm
  simpa [hw] using H

theorem height_from_actual_tails (hgeom : flagGeometryCheck=true)
    {c : CutCandidate} (hm : c∈cutCandidates) {other : Nat} (ho : other<42)
    {g t : GrowingWord} {N : Nat}
    (hpre : c.remain <+: g.words N) (hwalk : walk c.landing c.remain=some c.last)
    (hlegal : ∀ m, ∃ j, walk c.landing (g.words m)=some j)
    (hother : ∀ m, ∃ j, walk other (t.words m)=some j)
    {a b r v : ℝ} (ha : Encl sides[c.landing]!.shape a)
    (hb : Encl sides[other]!.shape b)
    {side flip : Bool} {k : Int} {z : Nat}
    (hcut : 0≤cut k) (hr : (cut k:ℝ)≤r ∧ r≤(cut (k+1):ℝ))
    (hv : v = if side then Berstein.AdaptiveWidth.mix
          (coord (exactLo other) (exactHi other) b (value 0 t.stream))
          (if flip then 1-coord (exactLo c.landing) (exactHi c.landing) a (value 0 g.stream)
            else coord (exactLo c.landing) (exactHi c.landing) a (value 0 g.stream)) r
      else Berstein.AdaptiveWidth.mix
          (coord (exactLo c.landing) (exactHi c.landing) a (value 0 g.stream))
          (if flip then 1-coord (exactLo other) (exactHi other) b (value 0 t.stream)
            else coord (exactLo other) (exactHi other) b (value 0 t.stream)) r)
    (hz : (z:ℝ)/208≤v ∧ v≤((z+1:Nat):ℝ)/208) :
    candidateHeight c other side flip k z=true := by
  have H := axisGood_sound (List.all_eq_true.mp (Bool.and_eq_true_iff.mp hgeom).1 c hm)
  have hA := prefix_coordinate H.1 hpre hwalk hlegal H.2.2.2.1 H.2.2.2.2 ha
  obtain ⟨M,hM⟩ := t.long_stage 3
  let w := (t.words M).take 4
  have hlen : w.length=4 := by simp [w]; omega
  have hd : goodDigits w := fun d hd => t.good M d (List.mem_of_mem_take hd)
  have hp : w <+: t.words M := ⟨(t.words M).drop 4,by simp [w,List.take_append_drop]⟩
  obtain ⟨j,hj⟩ := hother M
  have E := List.prefix_iff_eq_append.mp hp
  rw [← E,walk_append] at hj
  cases he : walk other w with
  | none => simp [he] at hj
  | some l =>
    have hb' := axisGood_sound (four_digit_axis hgeom ho hd hlen he)
    have hB := prefix_coordinate ho hp he hother hb'.2.2.2.1 hb'.2.2.2.2 hb
    exact height_possible_sound (other_member he hlen hd) hA hB hcut hr hv hz

#print axioms axisGood_sound
#print axioms four_digit_axis
#print axioms height_from_actual_tails
end Berstein.HazelActualHeightTest19
