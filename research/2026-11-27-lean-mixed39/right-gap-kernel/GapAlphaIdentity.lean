import GapMembership

namespace Berstein.GapExclusion
open HallRay.ContinuedFraction GapFinite GapGreedy

/-- Direct transcription of the exact words in draft #40's pinned
`alpha-pilot/RightPeriod.lean` (15 letters, then a 12-letter period). -/
def priorAlphaEntry : Entry :=
  entry true "121213321312131" "311131312131" "131212331312131" "311131312131"

theorem streams_eq_of_check (p q : Path) (he : p.cycle.length = q.cycle.length)
    (hpos : 0 < p.cycle.length)
    (check : (List.range (max p.stem.length q.stem.length+p.cycle.length)).all
      (fun i => decide (stream p i = stream q i)) = true) :
    stream p = stream q := by
  funext i
  induction i using Nat.strong_induction_on with
  | h i ih =>
    by_cases hb : i < max p.stem.length q.stem.length + p.cycle.length
    · exact of_decide_eq_true (List.all_eq_true.mp check i (List.mem_range.mpr hb))
    · let j := i-p.cycle.length
      have hj : j+p.cycle.length = i := by dsimp [j]; omega
      have hq : j+q.cycle.length = i := he ▸ hj
      have hp' : p.stem.length ≤ j := by
        have := le_max_left p.stem.length q.stem.length
        dsimp [j]; omega
      have hq' : q.stem.length ≤ j := by
        have := le_max_right p.stem.length q.stem.length
        dsimp [j]; omega
      calc
        stream p i = stream p j := by rw [← hj, stream_period _ _ hp']
        _ = stream q j := ih j (by dsimp [j]; omega)
        _ = stream q i := by rw [← hq, stream_period _ _ hq']

theorem prior_alpha_streams :
    stream alphaEntry.left = stream priorAlphaEntry.left ∧
      stream alphaEntry.right = stream priorAlphaEntry.right := by
  constructor <;> apply streams_eq_of_check <;> decide +kernel

theorem alpha_eq_prior_words : alpha = valueAt priorAlphaEntry := by
  exact congrArg₂ (fun l r => 3 + GapOrder.cf l + GapOrder.cf r)
    prior_alpha_streams.1 prior_alpha_streams.2

#print axioms alpha_eq_prior_words
end Berstein.GapExclusion
