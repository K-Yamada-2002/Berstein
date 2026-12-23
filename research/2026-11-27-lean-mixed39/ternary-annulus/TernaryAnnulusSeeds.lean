import TernaryAnnulusAutomaton

namespace Berstein.TernaryAnnulus.Bands
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.PeriodicLabels
set_option maxHeartbeats 0
set_option maxRecDepth 10000

def startingContexts : Array (Nat × Bool) := #[
(249,true),
(249,false),
(253,true),
(253,false),
(231,false),
(231,true),
(246,false),
(246,true),
(231,false),
(231,true),
(217,true),
(217,false),
(157,true),
(157,false),
(217,true),
(217,false),
(157,true),
(157,false),
(217,true),
(217,false),
(255,true),
(255,false),
(255,true),
(255,false),
(255,true),
(255,false),
(255,true),
(255,false),
(255,false),
(255,true),
(255,true),
(255,false),
(255,false),
(255,true),
(255,true),
(255,false),
(255,true),
(255,false),
(255,true),
(255,false),
(255,true),
(255,false),
(255,true),
(255,false),
(255,false),
(255,true),
(255,false),
(255,true),
(255,false),
(255,true),
(255,false),
(255,true),
(191,true),
(191,false),
(255,false),
(255,true),
(191,true),
(191,false),
(255,false),
(255,true),
(255,false),
(255,true),
(253,true),
(253,false),
(255,false),
(255,true),
(255,false),
(255,true),
(231,true),
(231,false),
(253,false),
(253,true),
(249,false),
(249,true),
(253,false),
(253,true)
]
def initial (i : Nat) : Nat × Bool := startingContexts[i]?.getD (0, false)
def chosenTail (i : Nat) : Nat → PartialQuotient :=
  greedyTail (initial i).1 (initial i).2

def prefixMatch (i : Nat) : Bool :=
  decide (pref (chosenTail i) (greedyWord i).length = greedyWord i)

theorem prefixChecks : (List.range 76).all prefixMatch = true := by decide +kernel

theorem seed_prefix (i : Nat) (hi : i < 76) :
    pref (chosenTail i) (greedyWord i).length = greedyWord i :=
  of_decide_eq_true (List.all_eq_true.mp prefixChecks i (List.mem_range.mpr hi))

theorem seed_legal (i : Nat) : legalFrom (initial i).1 (chosenTail i) :=
  greedy_legal _ _

theorem seed_upper (i : Nat) (hi : (initial i).2 = true) (u : Nat → PartialQuotient)
    (hu : legalFrom (initial i).1 u) : value 0 u ≤ value 0 (chosenTail i) := by
  unfold chosenTail
  rw [hi]
  exact legal_tail_le _ _ hu

theorem seed_lower (i : Nat) (hi : (initial i).2 = false) (u : Nat → PartialQuotient)
    (hu : legalFrom (initial i).1 u) : value 0 (chosenTail i) ≤ value 0 u := by
  unfold chosenTail
  rw [hi]
  exact legal_tail_ge _ _ hu

theorem seed_overlap {t : ℝ} (ht : unitBox.mem t) {e : ScaleExpr} (he : e ∈ checks) :
    0 < e.value (coefficient (coefficientInput chosenTail)) t :=
  normalized_comparisons_of_rawInput (prefix_coefficientInput_sound _ seed_prefix) ht he

theorem seed_bin_check {t : ℝ} (ht : unitBox.mem t) {e : ScaleExpr} (he : e ∈ binChecks) :
    0 < e.value (coefficient (coefficientInput chosenTail)) t :=
  bin_comparisons_of_rawInput (prefix_coefficientInput_sound _ seed_prefix) ht he

#print axioms seed_overlap
#print axioms seed_bin_check
#print axioms seed_upper
#print axioms seed_lower
end Berstein.TernaryAnnulus.Bands
