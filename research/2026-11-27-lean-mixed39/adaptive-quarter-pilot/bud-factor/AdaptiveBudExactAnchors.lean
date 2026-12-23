import AdaptiveBudLandingShape

namespace Berstein.AdaptiveBudPacket
open Berstein.AdaptiveWidthGeometry

def greedyFollow (i : Nat) (low : Bool) : List Nat → Option (Nat × Bool)
  | [] => some (i,low)
  | d::ds => if d = choice i low then greedyFollow (child i low) (!low) ds else none

theorem greedy_follow_value {i j : Nat} {low low' : Bool} {w : List Nat}
    (hi : i < 15) (h : greedyFollow i low w = some (j,low')) :
    j < 15 ∧ wordImage w (endpoint j low') = endpoint i low := by
  induction w generalizing i low with
  | nil =>
    simp [greedyFollow] at h
    obtain ⟨rfl,rfl⟩ := h
    exact ⟨hi,rfl⟩
  | cons d ds ih =>
    unfold greedyFollow at h
    split at h
    · rename_i hd
      obtain ⟨hj,he⟩ := ih (choices_valid hi low).2.1 h
      exact ⟨hj,by rw [wordImage,he,hd,step_exact hi low]⟩
    · contradiction

def restrictAnchorCheck (i : Nat) (low : Bool) : Bool :=
  let p := sides[i]!.restrictTo
  if p < 0 then true else
    let j := p.toNat
    j < 15 &&
    if (edge j (choice i low)).isSome then
      choice j low = choice i low && child j low = child i low else true

theorem restrict_anchors_checked : (List.range 15).all (fun i =>
    restrictAnchorCheck i true && restrictAnchorCheck i false) = true := by decide +kernel

theorem restriction_anchor {i j : Nat} {low : Bool} (hi : i < 15)
    (h : sides[i]!.restrictTo = (j:Int))
    (he : (edge j (choice i low)).isSome = true) :
    endpoint j low = endpoint i low := by
  have hc := Bool.and_eq_true_iff.mp (List.all_eq_true.mp restrict_anchors_checked i (List.mem_range.mpr hi))
  have hh : restrictAnchorCheck i low = true := by cases low <;> simp_all
  unfold restrictAnchorCheck at hh
  dsimp only at hh
  rw [h] at hh
  simp only [Int.toNat_natCast, Int.natCast_nonneg, not_lt, if_false] at hh
  simp [he] at hh
  rcases hh with hbad|hh
  · omega
  · obtain ⟨hj,hc1,hc2⟩ := hh
    rw [step_exact hj low,step_exact hi low,hc1,hc2]

/-- The endpoint-zero/one optimization used by the integer checker is
a consequence of the exact greedy recurrences, even with terminal next-digit
restriction. This theorem is phrased at the oriented tail value, before
applying the normalized Möbius map. -/
theorem restricted_greedy_value {i k j : Nat} {low low' : Bool} {w : List Nat}
    (hi : i < 15) (h : greedyFollow i low w = some (k,low'))
    (hr : j=k ∨ (sides[k]!.restrictTo = (j:Int) ∧ (edge j (choice k low')).isSome = true)) :
    wordImage w (endpoint j low') = endpoint i low := by
  obtain ⟨hk,he⟩ := greedy_follow_value hi h
  rcases hr with rfl | ⟨hrest,hkeep⟩
  · exact he
  · rw [restriction_anchor hk hrest hkeep]
    exact he

#print axioms restricted_greedy_value
end Berstein.AdaptiveBudPacket
