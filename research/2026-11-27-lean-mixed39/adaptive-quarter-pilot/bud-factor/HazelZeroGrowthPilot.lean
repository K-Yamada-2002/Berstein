import HazelWordGeometry

/-! Preparatory lemma for the full release's zero-digit restriction
moves. The current replay requires positive digit consumption at every
step. The two numerically closed rows 12275 and 12276 need zero-digit
restrictions; this potential proof permits them without allowing a
zero-growth infinite path. It is not yet wired into the full replay. -/
namespace Berstein.HazelZeroGrowthPilot
open Berstein.AdaptiveHazelPacket Filter

def potential (i : Nat) : Nat := if sides[i]!.restrictTo.isSome then 1 else 0

theorem potential_le (i : Nat) : potential i ≤ 1 := by
  unfold potential
  split <;> decide

theorem zero_legal {i j : Nat} (h : legal i [] j = true) :
    j = i ∨ sides[i]!.restrictTo = some j := by
  simpa [legal,walk,ExactTailChart.walk,Bool.or_eq_true,beq_iff_eq] using h

theorem zero_potential {i j : Nat} (hi : i < 42) (h : legal i [] j = true) :
    potential j ≤ potential i ∧ (j ≠ i → potential j < potential i) := by
  rcases zero_legal h with rfl|hr
  · exact ⟨le_rfl,fun hn => False.elim (hn rfl)⟩
  · have h' := ExactTailChart.restriction_sound HazelChart.checked HazelChart.checked_shapes
      (state_size hi) hr
    have hn : sides[j]!.restrictTo = none := h'.2.1
    simp [potential,hr,hn]

theorem zero_pair_decreases {i j k l : Nat} (hi : i < 42) (hj : j < 42)
    (h1 : legal i [] k = true) (h2 : legal j [] l = true)
    (hne : k ≠ i ∨ l ≠ j) :
    potential k + potential l < potential i + potential j := by
  obtain ⟨ha,ha'⟩ := zero_potential hi h1
  obtain ⟨hb,hb'⟩ := zero_potential hj h2
  rcases hne with h|h
  · exact Nat.add_lt_add_of_lt_of_le (ha' h) hb
  · exact Nat.add_lt_add_of_le_of_lt ha (hb' h)

/-- The potential is at most two, so a strict restriction move before
digit consumption can occur only finitely many times in succession.
A digit append can reset the potential, but increases weighted progress. -/
theorem weighted_growth (digits rank : Nat → Nat)
    (bound : ∀ n, rank n ≤ 2)
    (steps : ∀ n, digits n ≤ digits (n+1) ∧
      (digits n < digits (n+1) ∨ rank (n+1) < rank n)) :
    ∀ n, n ≤ 3*digits n + 2 - rank n := by
  intro n
  induction n with
  | zero => omega
  | succ n ih =>
    obtain ⟨hd,hstep⟩ := steps n
    have hb := bound n
    have hc := bound (n+1)
    rcases hstep with hg|hr <;> omega

theorem total_tendsto (digits rank : Nat → Nat)
    (bound : ∀ n, rank n ≤ 2)
    (steps : ∀ n, digits n ≤ digits (n+1) ∧
      (digits n < digits (n+1) ∨ rank (n+1) < rank n)) :
    Tendsto digits atTop atTop := by
  apply tendsto_atTop.2
  intro N
  refine eventually_atTop.2 ⟨3*N+2,?_⟩
  intro n hn
  have H := weighted_growth digits rank bound steps n
  omega

#print axioms zero_pair_decreases
#print axioms weighted_growth
#print axioms total_tendsto
end Berstein.HazelZeroGrowthPilot
