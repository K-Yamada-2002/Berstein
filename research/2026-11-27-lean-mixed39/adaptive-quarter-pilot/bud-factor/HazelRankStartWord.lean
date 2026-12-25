import HazelRankStartPhysical
import HazelLanguageConcat

/-! Local word facts for entering the monitored 2313 cycle. These
are chart-specific finite checks plus symbolic walks, including the
zero-digit restrictions. They make the numerical start test refer to
an actual physical matching suffix, not just a row label. -/
namespace Berstein.HazelRankPilot
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.HazelPeriodPilot

def afterTwoCheck : Bool :=
  (List.range 42).all fun i =>
    if afterTwo i then edge i 3 == some 30 else true

theorem after_two_checked : afterTwoCheck = true := by decide +kernel

theorem after_two_edge {i : Nat} (hi : i<42) (h : afterTwo i = true) :
    edge i 3 = some 30 := by
  have H := List.all_eq_true.mp after_two_checked i (List.mem_range.mpr hi)
  simpa [h,beq_iff_eq] using H

theorem after_two_of_legal {i j : Nat} (hi : i<42)
    (h : legal i [2] j = true) : afterTwo j = true :=
  List.any_eq_true.mpr ⟨i,List.mem_range.mpr hi,h⟩

theorem end_two_afterTwo {u : List Nat} {j : Nat} (h : AnyLegal (u++[2]) j) :
    afterTwo j = true := by
  obtain ⟨i,hi,hl⟩ := h
  unfold legal at hl
  rw [walk_append] at hl
  cases hw : walk i u with
  | none => simp [hw] at hl
  | some a =>
    simp only [hw,Option.bind_some] at hl
    exact after_two_of_legal (walk_valid_state hi hw) hl

theorem cycle_walk_phase {i j n : Nat} (hi : i<42) (hm : monitored i = true)
    (hw : walk i (cycleWord (phase i) n) = some j) :
    j<42 ∧ monitored j = true ∧ phase j = (phase i+n)%4 := by
  obtain ⟨k,hk⟩ := cycle_greedy hi hm n
  obtain ⟨hki,hkm,_,hphase,_,hwalk⟩ := greedy_monitored hi hm hk
  rw [cycleWord_length] at hphase
  rw [hw] at hwalk
  have he := Option.some.inj hwalk
  simpa [← he] using (show k<42 ∧ monitored k = true ∧ phase k = (phase i+n)%4 from
    ⟨hki,hkm,hphase⟩)

theorem after_two_cycle_walk {i j n : Nat} (hi : i<42) (ha : afterTwo i = true)
    (hn : 0<n) (hw : walk i (cycleWord 1 n) = some j) :
    j<42 ∧ monitored j = true ∧ phase j = (1+n)%4 := by
  obtain ⟨l,rfl⟩ : ∃ l, n=l+1 := ⟨n-1,by omega⟩
  change walk i (3::cycleWord 2 l) = some j at hw
  change (edge i 3).bind (fun k => walk k (cycleWord 2 l)) = some j at hw
  rw [after_two_edge hi ha] at hw
  have H := cycle_walk_phase (i:=30) (by decide) (by decide) (by simpa [phase] using hw)
  obtain ⟨hji,hjm,hp⟩ := H
  change phase j = (2+l)%4 at hp
  exact ⟨hji,hjm,by omega⟩

theorem start_cycle_walk {i j z : Nat} (hi : i<42) (hz : 2≤z)
    (hw : walk i (cycleWord 0 z) = some j) :
    j<42 ∧ monitored j = true ∧ phase j = z%4 := by
  obtain ⟨l,rfl⟩ : ∃ l, z=l+1 := ⟨z-1,by omega⟩
  change (edge i 2).bind (fun k => walk k (cycleWord 1 l)) = some j at hw
  cases he : edge i 2 with
  | none => simp [he] at hw
  | some k =>
    have hk := (edge_state he).2.2
    have hw2 : walk i [2] = some k := by
      change (edge i 2).bind (fun a => some a) = some k
      simp [he]
    have hl : legal i [2] k = true := by
      unfold legal
      rw [hw2]
      simp
    have hafter := after_two_of_legal hi hl
    have H := after_two_cycle_walk hk hafter (by omega : 0<l) (by simpa [he] using hw)
    exact ⟨H.1,H.2.1,by omega⟩

theorem finish_staying_phase {i j k z : Nat} {w : List Nat}
    (hwalk : walk i w = some k) (hk : k<42)
    (hm : monitored k = true) (hp : phase k = z%4)
    (hl : legal i w j = true)
    (hn : (edge j (phaseDigit (z%4))).isSome = true) :
    monitored j = true ∧ phase j = z%4 := by
  unfold legal at hl
  simp only [hwalk,Bool.or_eq_true,beq_iff_eq] at hl
  rcases hl with rfl|hr
  · exact ⟨hm,hp⟩
  · have he := restrict_next_equiv hk hm hr
    rw [hp,hn] at he
    obtain ⟨h1,h2⟩ := monitored_restriction hk hm hr he
    exact ⟨h1,h2.trans hp⟩

/-- A matching suffix of the actual appended word, with its next
periodic digit still legal, enters exactly the chart phase used by
the finite first-match reach test. -/
theorem start_match_suffix {i j z : Nat} {w : List Nat}
    (hi : i<42) (hl : legal i w j = true) (hz : 2≤z) (hzlen : z≤w.length)
    (hs : w.drop (w.length-z) = cycleWord 0 z)
    (hn : (edge j (phaseDigit (z%4))).isSome = true) :
    startMatch ⟨i,w,j⟩ z = true := by
  have hw : w = w.take (w.length-z) ++ cycleWord 0 z := by
    rw [← hs,List.take_append_drop]
  have hl' := hl
  unfold legal at hl'
  cases hwalk : walk i w with
  | none => simp [hwalk] at hl'
  | some k =>
    have H := hwalk
    rw [hw,walk_append] at H
    cases hpre : walk i (w.take (w.length-z)) with
    | none => simp [hpre] at H
    | some a =>
      have ha := walk_valid_state hi hpre
      obtain ⟨hk,hm,hp⟩ := start_cycle_walk ha hz (by simpa [hpre] using H)
      obtain ⟨hm',hp'⟩ := finish_staying_phase hwalk hk hm hp hl hn
      simp [startMatch,hm',hp',hz,hzlen,hs,show z≤w.length+1 by omega]

/-- The first 2 was the last letter of an earlier physical word.
The next nonempty move begins with 3; any zero restrictions made
after the 2 are already included in afterTwo. -/
theorem start_match_previous_two {i j : Nat} {w : List Nat}
    (hi : i<42) (hl : legal i w j = true) (hw : 0<w.length)
    (ha : afterTwo i = true) (hs : w=cycleWord 1 w.length)
    (hn : (edge j (phaseDigit ((w.length+1)%4))).isSome = true) :
    startMatch ⟨i,w,j⟩ (w.length+1) = true := by
  have hl' := hl
  unfold legal at hl'
  cases hwalk : walk i w with
  | none => simp [hwalk] at hl'
  | some k =>
    have H := hwalk
    conv at H => lhs; arg 2; rw [hs]
    obtain ⟨hk,hm,hp⟩ := after_two_cycle_walk hi ha hw H
    have hp' : phase k = (w.length+1)%4 := by omega
    obtain ⟨hm',hp''⟩ := finish_staying_phase hwalk hk hm hp' hl hn
    have hword : (w == cycleWord 1 w.length) = true := beq_iff_eq.mpr hs
    simp [startMatch,hm',hp'',ha,hword,show 2≤w.length+1 by omega]

#print axioms after_two_checked
#print axioms end_two_afterTwo
#print axioms start_match_suffix
#print axioms start_match_previous_two
end Berstein.HazelRankPilot
