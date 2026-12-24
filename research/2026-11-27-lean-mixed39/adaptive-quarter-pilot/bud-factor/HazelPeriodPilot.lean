import HazelWordGeometry
import HazelZeroGrowthPilot

/-! The six-state monitored periodic tail used by the ranked Hazel
departure argument. These are kernel checks on the exact chart, not
acceptance of the later rank table or noncentral guard. -/
namespace Berstein.HazelPeriodPilot
open Berstein.AdaptiveHazelPacket

def phase (i : Nat) : Nat :=
  if i = 33 then 0 else if i = 17 ∨ i = 36 then 1 else
  if i = 30 then 2 else if i = 32 ∨ i = 41 then 3 else 4
def monitored (i : Nat) : Bool := decide (phase i < 4)
def low (i : Nat) : Bool := decide (phase i % 2 = 1)
def phaseDigit : Nat → Nat
  | 0 => 2
  | 1 => 3
  | 2 => 1
  | _ => 3
def cycleWord (p : Nat) : Nat → List Nat
  | 0 => []
  | n+1 => phaseDigit p :: cycleWord ((p+1)%4) n

def stepCheck (i : Nat) : Bool :=
  if monitored i then
    let j := child i (low i)
    decide (j < 42 ∧ phase j = (phase i+1)%4 ∧ choice i (low i)=phaseDigit (phase i)) &&
      monitored j && (low j == !low i)
  else true

theorem steps_checked : (List.range 42).all stepCheck = true := by decide +kernel

theorem monitored_step {i : Nat} (hi : i < 42) (hm : monitored i = true) :
    let j := child i (low i)
    j < 42 ∧ phase j = (phase i+1)%4 ∧
      choice i (low i) = phaseDigit (phase i) ∧
      monitored j = true ∧ low j = !low i := by
  have H := List.all_eq_true.mp steps_checked i (List.mem_range.mpr hi)
  simp [stepCheck,hm,Bool.and_eq_true,decide_eq_true_eq] at H
  exact ⟨H.1.1.1,H.1.1.2.1,H.1.1.2.2,H.1.2,H.2⟩

def restrictCheck (i : Nat) : Bool :=
  if monitored i then
    match sides[i]!.restrictTo with
    | none => true
    | some j => if (endpointQuad i (low i)).sameCheck (endpointQuad j (low i)) then
      monitored j && decide (phase j = phase i) else true
  else true

theorem restrictions_checked : (List.range 42).all restrictCheck = true := by decide +kernel

theorem monitored_restriction {i j : Nat} (hi : i < 42) (hm : monitored i = true)
    (hr : sides[i]!.restrictTo = some j)
    (he : (endpointQuad i (low i)).sameCheck (endpointQuad j (low i)) = true) :
    monitored j = true ∧ phase j = phase i := by
  have H := List.all_eq_true.mp restrictions_checked i (List.mem_range.mpr hi)
  simpa [restrictCheck,hm,hr,he,Bool.and_eq_true,decide_eq_true_eq] using H

theorem cycleWord_length (p n : Nat) : (cycleWord p n).length = n := by
  induction n generalizing p with
  | zero => rfl
  | succ n ih => simp [cycleWord,ih]

/-- Following the selected extremum in a monitored state really appends
the corresponding segment of the 2313 cycle, and stays in its phases. -/
theorem greedy_monitored {i k : Nat} {t : Bool} {w : List Nat}
    (hi : i < 42) (hm : monitored i = true)
    (h : greedyFollow i (low i) w = some (k,t)) :
    k < 42 ∧ monitored k = true ∧ t = low k ∧
      phase k = (phase i+w.length)%4 ∧
      w = cycleWord (phase i) w.length ∧ walk i w = some k := by
  induction w generalizing i k t with
  | nil =>
    simp [greedyFollow] at h
    obtain ⟨rfl,rfl⟩ := h
    have hphase : phase i < 4 := of_decide_eq_true hm
    exact ⟨hi,hm,rfl,by simp [Nat.mod_eq_of_lt hphase],rfl,rfl⟩
  | cons a w ih =>
    unfold greedyFollow at h
    split at h
    · rename_i hd
      let j := child i (low i)
      obtain ⟨hj,hphase,hchoice,hmon,hlow⟩ := monitored_step hi hm
      change greedyFollow j (!low i) w = some (k,t) at h
      rw [← hlow] at h
      obtain ⟨hk,hmk,ht,hp,hw,hwalk⟩ := ih hj hmon h
      refine ⟨hk,hmk,ht,?_,?_,?_⟩
      · rw [hp,hphase]
        simp only [List.length_cons]
        omega
      · change a :: w = phaseDigit (phase i) :: cycleWord ((phase i+1)%4) w.length
        have hh : a = phaseDigit (phase i) := hd.trans hchoice
        rw [hh]
        apply congrArg (List.cons (phaseDigit (phase i)))
        rw [← hphase]
        exact hw
      · change (edge i a).bind (fun j => walk j w) = some k
        have he := (ExactTailChart.choices_valid HazelChart.checked (state_size hi) (low i)).2.2
        change edge i (choice i (low i)) = some (child i (low i)) at he
        rw [hd,he]
        simpa [j] using hwalk
    · contradiction

/-- On each monitored state's optional restriction, retaining the
selected quadratic endpoint is equivalent to retaining the next
periodic digit. This is a finite chart fact, not a numerical tolerance. -/
def restrictNextCheck (i : Nat) : Bool :=
  if monitored i then
    match sides[i]!.restrictTo with
    | none => true
    | some j =>
      (endpointQuad i (low i)).sameCheck (endpointQuad j (low i)) ==
        (edge j (phaseDigit (phase i))).isSome
  else true

theorem restrict_next_checked : (List.range 42).all restrictNextCheck = true := by decide +kernel

theorem restrict_next_equiv {i j : Nat} (hi : i < 42) (hm : monitored i = true)
    (hr : sides[i]!.restrictTo = some j) :
    (endpointQuad i (low i)).sameCheck (endpointQuad j (low i)) =
      (edge j (phaseDigit (phase i))).isSome := by
  have H := List.all_eq_true.mp restrict_next_checked i (List.mem_range.mpr hi)
  simpa [restrictNextCheck,hm,hr,beq_iff_eq] using H

theorem cycle_greedy {i : Nat} (hi : i < 42) (hm : monitored i = true) (n : Nat) :
    ∃ j, greedyFollow i (low i) (cycleWord (phase i) n) = some (j,low j) := by
  induction n generalizing i with
  | zero => exact ⟨i,rfl⟩
  | succ n ih =>
    obtain ⟨hj,hphase,hchoice,hmon,hlow⟩ := monitored_step hi hm
    obtain ⟨k,hk⟩ := ih hj hmon
    refine ⟨k,?_⟩
    simp only [cycleWord,greedyFollow]
    rw [← hchoice,if_pos rfl,← hlow,← hphase]
    exact hk

theorem monitored_next {i : Nat} (hi : i < 42) (hm : monitored i = true) :
    (edge i (phaseDigit (phase i))).isSome = true := by
  have hstep := monitored_step hi hm
  have he := (ExactTailChart.choices_valid HazelChart.checked (state_size hi) (low i)).2.2
  change edge i (choice i (low i)) = some (child i (low i)) at he
  rw [hstep.2.2.1] at he
  simp [he]

/-- The exact extremal flag used in the width checker characterizes
continuation of the selected cycle: the full appended word agrees with
the cycle and the landing state allows its next digit. A zero-digit
restriction is included. -/
theorem extremeFlag_iff_cycle {i j : Nat} {w : List Nat}
    (hi : i < 42) (hm : monitored i = true) (hleg : legal i w j = true) :
    extremeFlag i w j (low i) = true ↔
      w = cycleWord (phase i) w.length ∧
        (edge j (phaseDigit ((phase i+w.length)%4))).isSome = true := by
  constructor
  · intro hf
    cases hg : greedyFollow i (low i) w with
    | none => simp [extremeFlag,hg] at hf
    | some v =>
      obtain ⟨k,t⟩ := v
      obtain ⟨hk,hmk,ht,hp,hw,hwalk⟩ := greedy_monitored hi hm hg
      have he : (endpointQuad k (low k)).sameCheck (endpointQuad j (low k)) = true := by
        simpa [extremeFlag,hg,ht] using hf
      unfold legal at hleg
      simp only [hwalk,Bool.or_eq_true,beq_iff_eq] at hleg
      refine ⟨hw,?_⟩
      rw [← hp]
      rcases hleg with rfl|hr
      · exact monitored_next hk hmk
      · rwa [← restrict_next_equiv hk hmk hr]
  · rintro ⟨hw,hn⟩
    obtain ⟨k,hg⟩ := cycle_greedy hi hm w.length
    rw [← hw] at hg
    obtain ⟨hk,hmk,_,hp,_,hwalk⟩ := greedy_monitored hi hm hg
    unfold legal at hleg
    simp only [hwalk,Bool.or_eq_true,beq_iff_eq] at hleg
    unfold extremeFlag
    rw [hg]
    change (endpointQuad k (low k)).sameCheck (endpointQuad j (low k)) = true
    rcases hleg with rfl|hr
    · simp [ExactTailChart.Quad.sameCheck]
    · rw [restrict_next_equiv hk hmk hr,hp]
      exact hn

theorem extremeFlag_monitored_landing {i j : Nat} {w : List Nat}
    (hi : i < 42) (hm : monitored i = true) (hleg : legal i w j = true)
    (hf : extremeFlag i w j (low i) = true) :
    monitored j = true ∧ phase j = (phase i+w.length)%4 := by
  cases hg : greedyFollow i (low i) w with
  | none => simp [extremeFlag,hg] at hf
  | some v =>
    obtain ⟨k,t⟩ := v
    obtain ⟨hk,hmk,ht,hp,_,hwalk⟩ := greedy_monitored hi hm hg
    have he : (endpointQuad k (low k)).sameCheck (endpointQuad j (low k)) = true := by
      simpa [extremeFlag,hg,ht] using hf
    unfold legal at hleg
    simp only [hwalk,Bool.or_eq_true,beq_iff_eq] at hleg
    rcases hleg with rfl|hr
    · exact ⟨hmk,hp⟩
    · obtain ⟨hmj,hpj⟩ := monitored_restriction hk hmk hr he
      exact ⟨hmj,hpj.trans hp⟩

#print axioms steps_checked
#print axioms monitored_step
#print axioms monitored_restriction
#print axioms greedy_monitored
#print axioms restrict_next_equiv
#print axioms extremeFlag_iff_cycle
#print axioms extremeFlag_monitored_landing
end Berstein.HazelPeriodPilot
