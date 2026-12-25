import HazelRankPhysical
import HazelRankPartition

/-! Track an individual physical arm through the canonical swaps.
A continuing cycle has its match length paid by the same rank drop
as the donor that extends that actual arm. This isolates the remaining
finite reach inequalities needed for the 19-digit budget theorem. -/
namespace Berstein.HazelRankPilot
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudCoverTree Berstein.HazelPeriodPilot

/-- false = original left, true = original right. -/
def physicalState (row : RowData) (flip side : Bool) : Nat :=
  if xor flip side then row.j else row.i

def appendedArm (d : TraceDonor) (flip side : Bool) : List Nat :=
  if xor flip side then d.right else d.left

def landedArm (d : TraceDonor) (flip side : Bool) : Nat :=
  if xor flip side then d.j else d.i

def afterFlip (flip : Bool) (bin : Int) : Bool := xor flip (decide (0 ≤ bin))

theorem arm_landing {rows : Rows} {n m : RankedNode} {d : TraceDonor} {q : ℝ} {k : Int}
    (h : BoundedRelAt rows n m d q k) (flip side : Bool) :
    physicalState (canonicalRow rows m.node.id) (afterFlip flip k) side = landedArm d flip side := by
  obtain ⟨hg,_,hmID,_,_,_,_,_⟩ := h
  unfold GoodAt at hg
  obtain ⟨hi,hj,hk1,hk2,_,_,_,_,_,_,_,_,_,_,_⟩ := hg
  have H := rowId_structure hi hj
    (actualParity_lt (canonicalRow rows n.node.id) d) ⟨hk1,hk2⟩
  have hI : (canonicalRow rows m.node.id).i = if k<0 then d.i else d.j := by
    unfold canonicalRow
    simp only
    rw [hmID]
    exact H.2.1
  have hJ : (canonicalRow rows m.node.id).j = if k<0 then d.j else d.i := by
    unfold canonicalRow
    simp only
    rw [hmID]
    exact H.2.2.1
  unfold physicalState landedArm afterFlip
  rw [hI,hJ]
  cases flip <;> cases side <;> by_cases h : k<0
  all_goals first | simp [h,not_le_of_gt h,Bool.xor] | simp [h,le_of_not_gt h,Bool.xor]

theorem arm_legal {rows : Rows} {n m : RankedNode} {d : TraceDonor} {q : ℝ} {k : Int}
    (h : BoundedRelAt rows n m d q k) (flip side : Bool) :
    legal (physicalState (canonicalRow rows n.node.id) flip side)
      (appendedArm d flip side) (landedArm d flip side) = true := by
  obtain ⟨hg,_,_,_,_,_,_,_⟩ := h
  unfold GoodAt at hg
  obtain ⟨_,_,_,_,hL,hR,_,_,_,_,_,_,_,_,_⟩ := hg
  cases flip <;> cases side <;> simp [physicalState,appendedArm,landedArm,Bool.xor,hL,hR]

theorem arm_state_bound {rows : Rows} {n : RankedNode}
    (h : n.node.id < 1478232) (flip side : Bool) :
    physicalState (canonicalRow rows n.node.id) flip side < 42 := by
  have ⟨hi,hj⟩ := canonical_states (rows := rows) h
  cases flip <;> cases side <;> simp [physicalState,Bool.xor,hi,hj]

/-- Exact cycle continuation on the actual chosen physical arm,
including a zero-digit restriction. -/
theorem physical_cycle_flag {rows : Rows} {n m : RankedNode}
    {d : TraceDonor} {q : ℝ} {k : Int}
    (hid : n.node.id < 1478232) (h : BoundedRelAt rows n m d q k)
    (flip side : Bool)
    (hm : monitored (physicalState (canonicalRow rows n.node.id) flip side) = true) :
    let i := physicalState (canonicalRow rows n.node.id) flip side
    let a := appendedArm d flip side
    let j := landedArm d flip side
    extremeFlag i a j (low i) = true ↔
      a = cycleWord (phase i) a.length ∧
        (edge j (phaseDigit ((phase i+a.length)%4))).isSome = true :=
  extremeFlag_iff_cycle (arm_state_bound (rows := rows) hid flip side) hm (arm_legal h flip side)

/-- A continued flag consumes rank on the very same arm, whether or
not the canonical ratio ordering swaps the two words. -/
theorem physical_keep_bound {rows : Rows} {n m : RankedNode}
    {d : TraceDonor} {q : ℝ} {k : Int}
    (hid : n.node.id < 1478232) (h : BoundedRelAt rows n m d q k)
    (flip side : Bool)
    (hm : monitored (physicalState (canonicalRow rows n.node.id) flip side) = true)
    (hf : extremeFlag (physicalState (canonicalRow rows n.node.id) flip side)
      (appendedArm d flip side) (landedArm d flip side)
      (low (physicalState (canonicalRow rows n.node.id) flip side)) = true) :
    let i := physicalState (canonicalRow rows n.node.id) flip side
    let a := appendedArm d flip side
    let j := physicalState (canonicalRow rows m.node.id) (afterFlip flip k) side
    monitored j = true ∧ phase j = (phase i+a.length)%4 ∧
      a = cycleWord (phase i) a.length ∧
      m.level + a.length ≤ n.level ∧ m.level < n.level := by
  have hstate := arm_landing h flip side
  have hleg := arm_legal h flip side
  have hland := extremeFlag_monitored_landing
    (arm_state_bound (rows := rows) hid flip side) hm hleg hf
  have hcycle := (physical_cycle_flag hid h flip side hm).mp hf
  have hg := h
  obtain ⟨_,_,_,_,_,_,_,hcost⟩ := hg
  have hkeep : keepsCycle (canonicalRow rows n.node.id) d = true := by
    cases flip <;> cases side <;>
      simp [physicalState,appendedArm,landedArm,Bool.xor] at hm hf <;>
      simp [keepsCycle,hm,hf]
  have hc := hcost hkeep
  have ha : (appendedArm d flip side).length ≤ cost d := by
    cases flip <;> cases side <;>
      simp [appendedArm,landedArm,Bool.xor] at hland ⊢
    all_goals first | exact cost_left hland.1 | exact cost_right hland.1
  dsimp only
  rw [hstate]
  exact ⟨hland.1,hland.2,hcycle.1,by omega,hc.2⟩

/-- A finite stretch of continuously kept transitions consumes at least
the sum of newly appended digits, irrespective of intervening swaps. -/
theorem kept_segment_budget (r a : Nat → Nat) (start len : Nat)
    (h : ∀ i < len, r (start+i+1) + a (start+i) ≤ r (start+i)) :
    r (start+len) + ((List.range len).map fun i => a (start+i)).sum ≤ r start := by
  induction len with
  | zero => simp
  | succ len ih =>
    have H := ih (fun i hi => h i (by omega))
    have H' := h len (by omega)
    rw [List.range_succ, List.map_append, List.map_singleton, List.sum_append, List.sum_singleton]
    rw [← Nat.add_assoc start len 1]
    omega

#print axioms arm_landing
#print axioms physical_cycle_flag
#print axioms physical_keep_bound
#print axioms kept_segment_budget
end Berstein.HazelRankPilot
