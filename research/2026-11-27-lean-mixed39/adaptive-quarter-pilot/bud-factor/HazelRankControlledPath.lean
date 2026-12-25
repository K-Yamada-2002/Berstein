import HazelRankRunTrace
import HazelHeightInvariant

/-! The controlled physical-arm theorem is instantiated by the same
actual chosen ranked donor, bin and physical words. No reconstruction
from an independently chosen ordinary path is permitted. -/
namespace Berstein.HazelRankPilot
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.HazelPeriodPilot
open Filter

def armWord (w : Nat → PairWords) (c : Nat → StepChoice) (side : Bool) (n : Nat) : List Nat :=
  if side then (physicalPair w c n).right else (physicalPair w c n).left

theorem physical_pair_perm (w : Nat → PairWords) (c : Nat → StepChoice) (n : Nat) :
    physicalPair w c n = w n ∨ physicalPair w c n = swapPair (w n) := by
  unfold physicalPair
  split <;> simp

theorem physical_arm_append {w : Nat → PairWords} {c : Nat → StepChoice}
    (h : ∀ n, w (n+1) = (if (c n).bin<0 then
      ⟨(w n).left++(c n).donor.left,(w n).right++(c n).donor.right⟩
      else ⟨(w n).right++(c n).donor.right,(w n).left++(c n).donor.left⟩))
    (n : Nat) (side : Bool) :
    armWord w c side (n+1) =
      armWord w c side n ++ appendedArm (c n).donor (physicalFlip c n) side := by
  unfold armWord
  rw [true_physical_append h n]
  cases side <;> cases physicalFlip c n <;> simp [physicalWords,appendedArm,Bool.xor]

theorem physical_arm_digits {w : Nat → PairWords} {c : Nat → StepChoice}
    (h : ∀ n, goodDigits (w n).left ∧ goodDigits (w n).right) (n : Nat) (side : Bool) :
    goodDigits (armWord w c side n) := by
  unfold armWord
  rcases physical_pair_perm w c n with H|H
  · rw [H]
    cases side <;> simp [h]
  · rw [H]
    cases side <;> simp [swapPair,h]

theorem physical_arm_growth {w : Nat → PairWords} {c : Nat → StepChoice}
    (hl : Tendsto (fun n => (w n).left.length) atTop atTop)
    (hr : Tendsto (fun n => (w n).right.length) atTop atTop) (side : Bool) :
    Tendsto (fun n => (armWord w c side n).length) atTop atTop := by
  apply tendsto_atTop.2
  intro k
  filter_upwards [tendsto_atTop.1 hl k,tendsto_atTop.1 hr k] with n h1 h2
  unfold armWord
  rcases physical_pair_perm w c n with H|H
  · rw [H]; cases side <;> simp [h1,h2]
  · rw [H]; cases side <;> simp [swapPair,h1,h2]

/-- All local hypotheses of ControlledArm are furnished by the
actual ranked path, exact finite reach tests, and the fixed root. -/
noncomputable def controlledFromPath (hg : geometryCheck = true) (he : exitReachCheck = true)
    {bounds : Array Rat} {p : RankPack} {rows : Rows}
    (hc : startUpperCheck bounds = true) (hglobal : globalStartCheck bounds = true)
    (hstarts : rankStartCheck bounds p rows = true) (hpack : stepCheck p rows = true)
    (seq : Nat → RankedNode) (w : Nat → PairWords) (c : Nat → StepChoice)
    (hseq : ∀ n, LeastRank rows (packMasks p) 13 (seq n))
    (hchoice : ∀ n, BoundedRelAt rows (seq n) (seq (n+1)) (c n).donor (c n).q (c n).bin)
    (hword : ∀ n, w (n+1) = (if (c n).bin<0 then
      ⟨(w n).left++(c n).donor.left,(w n).right++(c n).donor.right⟩
      else ⟨(w n).right++(c n).donor.right,(w n).left++(c n).donor.left⟩))
    (side : Bool)
    (hlegal0 : AnyLegal (armWord w c side 0)
      (physicalState (canonicalRow rows (seq 0).node.id) (physicalFlip c 0) side))
    (hroot : armWord w c side 0 = [1,1,1,1,1,1] ∨
      (armWord w c side 0 = [1,2,3,1] ∧
        monitored (physicalState (canonicalRow rows (seq 0).node.id) (physicalFlip c 0) side) = true ∧
        phase (physicalState (canonicalRow rows (seq 0).node.id) (physicalFlip c 0) side) = 3)) :
    ControlledArm := by
  refine {
    words := armWord w c side
    state := fun n => physicalState (canonicalRow rows (seq n).node.id) (physicalFlip c n) side
    rank := fun n => (seq n).level
    added := fun n => appendedArm (c n).donor (physicalFlip c n) side
    stateOK := fun n => arm_state_bound (rows:=rows) (hseq n).1.1.1 _ _
    rankOK := fun n => ⟨(hseq n).1.2.1,(hseq n).1.2.2.1⟩
    append_eq := fun n => physical_arm_append hword n side
    legal := ?_
    append_cap := ?_
    start_bound := ?_
    keep_bound := ?_
    exit_bound := ?_
    initialLegal := hlegal0
    initial := hroot }
  · intro n
    have H := arm_legal (hchoice n) (physicalFlip c n) side
    have J := arm_landing (hchoice n) (physicalFlip c n) side
    change physicalState _ (physicalFlip c (n+1)) side = _ at J
    rw [J]
    exact H
  · intro n
    have H := (hchoice n).2.1
    have H' : donorLength (c n).donor ≤ 8 := H.trans (min_le_left _ _)
    unfold donorLength at H'
    cases side <;> cases physicalFlip c n <;> simp [appendedArm,Bool.xor] <;> omega
  · intro n z hm
    have H := bounded_start_support hg hc hglobal hstarts hpack (hseq n).1.1 (hseq (n+1)) (hchoice n) (z:=z)
    have J := arm_landing (hchoice n) (physicalFlip c n) side
    change physicalState _ (physicalFlip c (n+1)) side = _ at J
    rw [J] at hm
    cases side <;> cases hf : physicalFlip c n <;>
      simp [physicalState,appendedArm,landedArm,Bool.xor,hf] at hm
    all_goals first | exact H.1 hm | exact H.2 hm
  · intro n hmon hflag
    have J := arm_landing (hchoice n) (physicalFlip c n) side
    change physicalState _ (physicalFlip c (n+1)) side = _ at J
    have hf := hflag
    rw [J] at hf
    have H := physical_keep_bound (hseq n).1.1.1 (hchoice n) (physicalFlip c n) side hmon hf
    exact ⟨H.1,H.2.1,H.2.2.2.1⟩
  · intro n hmon hflag
    have HL := bounded_exit_left hg he (hseq n).1.1 (hseq (n+1)).1.1 (hchoice n)
      (hseq n).1.2.1 (hseq n).1.2.2.1
    have HR := bounded_exit_right hg he (hseq n).1.1 (hseq (n+1)).1.1 (hchoice n)
      (hseq n).1.2.1 (hseq n).1.2.2.1
    have J := arm_landing (hchoice n) (physicalFlip c n) side
    change physicalState _ (physicalFlip c (n+1)) side = _ at J
    rw [J] at hflag ⊢
    cases side <;> cases hf : physicalFlip c n <;>
      simp [physicalState,appendedArm,landedArm,Bool.xor,hf] at hmon hflag ⊢
    all_goals first | exact HL hmon hflag | exact HR hmon hflag

theorem controlled_path_avoids (hg : geometryCheck = true) (he : exitReachCheck = true)
    {bounds : Array Rat} {p : RankPack} {rows : Rows}
    (hc : startUpperCheck bounds = true) (hglobal : globalStartCheck bounds = true)
    (hstarts : rankStartCheck bounds p rows = true) (hpack : stepCheck p rows = true)
    (seq : Nat → RankedNode) (w : Nat → PairWords) (c : Nat → StepChoice)
    (hseq : ∀ n, LeastRank rows (packMasks p) 13 (seq n))
    (hchoice : ∀ n, BoundedRelAt rows (seq n) (seq (n+1)) (c n).donor (c n).q (c n).bin)
    (hword : ∀ n, w (n+1) = (if (c n).bin<0 then
      ⟨(w n).left++(c n).donor.left,(w n).right++(c n).donor.right⟩
      else ⟨(w n).right++(c n).donor.right,(w n).left++(c n).donor.left⟩))
    (side : Bool)
    (hlegal0 : AnyLegal (armWord w c side 0)
      (physicalState (canonicalRow rows (seq 0).node.id) (physicalFlip c 0) side))
    (hroot : armWord w c side 0 = [1,1,1,1,1,1] ∨
      (armWord w c side 0 = [1,2,3,1] ∧
        monitored (physicalState (canonicalRow rows (seq 0).node.id) (physicalFlip c 0) side) = true ∧
        phase (physicalState (canonicalRow rows (seq 0).node.id) (physicalFlip c 0) side) = 3))
    (n : Nat) : ¬cycleWord 0 20 <:+: armWord w c side n :=
  (controlledFromPath hg he hc hglobal hstarts hpack seq w c hseq hchoice hword side hlegal0 hroot).no_period20 n

#print axioms physical_arm_append
#print axioms physical_arm_growth
#print axioms controlled_path_avoids
end Berstein.HazelRankPilot
