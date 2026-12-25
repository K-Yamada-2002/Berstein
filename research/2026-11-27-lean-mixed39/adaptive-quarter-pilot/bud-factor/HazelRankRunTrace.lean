import HazelRankStartWord
import HazelRankRunBudget

/-! Abstract finite-stage physical-arm proof. All hypotheses are
local checks on the actual chosen path. It will be instantiated
with the ranked row/geometry results, not with a different path. -/
namespace Berstein.HazelRankPilot
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.HazelPeriodPilot

structure ControlledArm where
  words : Nat → List Nat
  state : Nat → Nat
  rank : Nat → Nat
  added : Nat → List Nat
  stateOK : ∀ n, state n < 42
  rankOK : ∀ n, 0 < rank n ∧ rank n ≤ 13
  append_eq : ∀ n, words (n+1) = words n ++ added n
  legal : ∀ n, AdaptiveHazelPacket.legal (state n) (added n) (state (n+1)) = true
  append_cap : ∀ n, (added n).length ≤ 8
  start_bound : ∀ n z, startMatch ⟨state n,added n,state (n+1)⟩ z = true →
    z ≤ startLimit (rank (n+1))
  keep_bound : ∀ n, monitored (state n) = true →
    extremeFlag (state n) (added n) (state (n+1)) (low (state n)) = true →
    monitored (state (n+1)) = true ∧
    phase (state (n+1)) = (phase (state n)+(added n).length)%4 ∧
    rank (n+1)+(added n).length ≤ rank n
  exit_bound : ∀ n, monitored (state n) = true →
    extremeFlag (state n) (added n) (state (n+1)) (low (state n)) = false →
    exitMatch ⟨state n,added n,state (n+1)⟩ ≤ exitLimit (state n) (rank n)
  initialLegal : AnyLegal (words 0) (state 0)
  initial : words 0 = [1,1,1,1,1,1] ∨
    (words 0 = [1,2,3,1] ∧ monitored (state 0) = true ∧ phase (state 0) = 3)

abbrev ControlledArm.length (a : ControlledArm) (n : Nat) := (a.words n).length

theorem ControlledArm.length_step (a : ControlledArm) (n : Nat) :
    a.length (n+1) = a.length n + (a.added n).length := by simp [ControlledArm.length,a.append_eq]

theorem ControlledArm.legal_segment (a : ControlledArm) {n m : Nat} (h : n≤m) :
    ∃ v, a.words m = a.words n++v ∧
      AdaptiveHazelPacket.legal (a.state n) v (a.state m) = true := by
  induction m,h using Nat.le_induction with
  | base =>
    refine ⟨[],by simp,?_⟩
    change (a.state n == a.state n || sides[a.state n]!.restrictTo == some (a.state n)) = true
    simp
  | succ m _ ih =>
    obtain ⟨v,hv,hl⟩ := ih
    exact ⟨v++a.added m, by rw [a.append_eq,hv,List.append_assoc],
      legal_append (a.stateOK n) hl (a.legal m)⟩

theorem ControlledArm.anyLegal (a : ControlledArm) (n : Nat) :
    AnyLegal (a.words n) (a.state n) := by
  obtain ⟨v,hv,hl⟩ := a.legal_segment (Nat.zero_le n)
  rw [hv]
  exact anyLegal_append a.initialLegal hl

theorem ControlledArm.length_le (a : ControlledArm) {n m : Nat} (h : n≤m) :
    a.length n ≤ a.length m := by
  obtain ⟨v,hv,_⟩ := a.legal_segment h
  simp [ControlledArm.length,hv]

theorem ControlledArm.prefix_take (a : ControlledArm) {n m : Nat} (h : n≤m) :
    a.words n = (a.words m).take (a.length n) := by
  obtain ⟨v,hv,_⟩ := a.legal_segment h
  simp [ControlledArm.length,hv]

theorem ControlledArm.future_edge (a : ControlledArm) {n m d : Nat} {v : List Nat}
    (h : n≤m) (hv : (a.words m).drop (a.length n) = d::v) :
    (edge (a.state n) d).isSome = true := by
  obtain ⟨w,hw,hleg⟩ := a.legal_segment h
  rw [hw,List.drop_left] at hv
  subst w
  unfold AdaptiveHazelPacket.legal at hleg
  cases he : edge (a.state n) d
  · have hw0 : walk (a.state n) (d::v) = none := by
      change (edge (a.state n) d).bind (fun k => walk k v) = none
      simp [he]
    rw [hw0] at hleg
    contradiction
  · rfl

/-- The occurrence at a later stage, restricted to an earlier
prefix ending inside that occurrence. -/
theorem ControlledArm.matched_suffix (a : ControlledArm) {n m : Nat}
    {pre suf : List Nat} (hn : n≤m)
    (hocc : a.words m = pre++cycleWord 0 20++suf)
    (hp : pre.length≤a.length n) (h20 : a.length n≤pre.length+20) :
    (a.words n).drop pre.length = cycleWord 0 (a.length n-pre.length) := by
  rw [a.prefix_take hn,List.drop_take,hocc,List.append_assoc,List.drop_left]
  rw [List.take_append_of_le_length (by rw [cycleWord_length]; omega)]
  exact cycleWord_take (by decide) (by omega)

theorem ControlledArm.next_cycle_edge (a : ControlledArm) {n m : Nat}
    {pre suf : List Nat} (hn : n≤m)
    (hocc : a.words m = pre++cycleWord 0 20++suf)
    (hp : pre.length≤a.length n) (h20 : a.length n<pre.length+20) :
    (edge (a.state n) (phaseDigit ((a.length n-pre.length)%4))).isSome = true := by
  let s := a.length n-pre.length
  have hs : s<20 := by dsimp [s]; omega
  have hd : (a.words m).drop (a.length n) = (cycleWord 0 20).drop s ++ suf := by
    rw [hocc,List.append_assoc,List.drop_append]
    have H : pre.drop (a.length n) = [] := List.drop_eq_nil_of_le hp
    rw [H,List.nil_append]
    change ((cycleWord 0 20)++suf).drop s = _
    exact List.drop_append_of_le_length (by rw [cycleWord_length]; omega)
  rw [cycleWord_drop (by decide) hs.le] at hd
  have h20s : 20-s = (20-s-1)+1 := by omega
  rw [h20s] at hd
  change (a.words m).drop (a.length n) =
    phaseDigit ((0+s)%4) :: (cycleWord (((0+s)%4+1)%4) (20-s-1) ++ suf) at hd
  exact a.future_edge hn (by simpa [s] using hd)

theorem ControlledArm.matched_append (a : ControlledArm) {n m : Nat}
    {pre suf : List Nat} (hn : n+1≤m)
    (hocc : a.words m = pre++cycleWord 0 20++suf)
    (hp : pre.length≤a.length n) (h20 : a.length (n+1)≤pre.length+20) :
    a.added n = cycleWord ((a.length n-pre.length)%4) (a.added n).length := by
  have hp' := hp.trans (a.length_le (Nat.le_succ n))
  have h20' := (a.length_le (Nat.le_succ n)).trans h20
  have H1 := a.matched_suffix (Nat.le_trans (Nat.le_succ n) hn) hocc hp h20'
  have H2 := a.matched_suffix hn hocc hp' h20
  rw [a.append_eq,List.drop_append_of_le_length hp,H1,a.length_step] at H2
  have he : a.length n+(a.added n).length-pre.length =
      (a.length n-pre.length)+(a.added n).length := by omega
  rw [he,cycleWord_add (by decide)] at H2
  simpa only [Nat.zero_add] using List.append_cancel_left H2

/-- Prefix of the final move matching the remainder of the 20-digit
word, even when the move appends additional nonperiodic digits. -/
theorem ControlledArm.final_append_prefix (a : ControlledArm) {n m : Nat}
    {pre suf : List Nat} (hn : n+1≤m)
    (hocc : a.words m = pre++cycleWord 0 20++suf)
    (hp : pre.length≤a.length n) (h20 : a.length n<pre.length+20)
    (hafter : pre.length+20≤a.length (n+1)) :
    let s := a.length n-pre.length
    let r := 20-s
    r ≤ (a.added n).length ∧
      (a.added n).take r = cycleWord (s%4) r := by
  let s := a.length n-pre.length
  let r := 20-s
  have hs : s<20 := by dsimp [s]; omega
  have hr : r≤(a.added n).length := by
    dsimp [r,s]; rw [a.length_step] at hafter; omega
  have H := a.prefix_take hn
  rw [a.append_eq] at H
  have Hdrop := congrArg (fun w : List Nat => w.drop (a.length n)) H
  change (a.words n++a.added n).drop (a.length n) =
    ((a.words m).take (a.length (n+1))).drop (a.length n) at Hdrop
  rw [List.drop_left,List.drop_take,a.length_step] at Hdrop
  have he : a.length n+(a.added n).length-a.length n=(a.added n).length := by omega
  rw [he] at Hdrop
  have Htake := congrArg (fun w : List Nat => w.take r) Hdrop
  simp only [List.take_take,min_eq_left hr] at Htake
  have hd : (a.words m).drop (a.length n) = (cycleWord 0 20).drop s ++ suf := by
    rw [hocc,List.append_assoc,List.drop_append,List.drop_eq_nil_of_le hp,List.nil_append]
    change ((cycleWord 0 20)++suf).drop s = _
    exact List.drop_append_of_le_length (by rw [cycleWord_length]; omega)
  rw [hd,cycleWord_drop (by decide) hs.le] at Htake
  simp only [Nat.zero_add] at Htake
  change (a.added n).take r = (cycleWord (s%4) r ++ suf).take r at Htake
  have H := List.take_append_length (l₁:=cycleWord (s%4) r) (l₂:=suf)
  rw [cycleWord_length] at H
  exact ⟨hr,Htake.trans H⟩

theorem ControlledArm.initial_budget (a : ControlledArm) {p : Nat}
    (hp : p+2≤a.length 0)
    (h : (a.words 0).drop p = cycleWord 0 (a.length 0-p)) :
    monitored (a.state 0) = true ∧ phase (a.state 0) = (a.length 0-p)%4 ∧
      a.length 0-p+a.rank 0≤18 := by
  have Htake : ((a.words 0).drop p).take 2 = [2,3] := by
    rw [h,cycleWord_take (by decide) (by omega : 2≤a.length 0-p)]
    rfl
  rcases a.initial with hleft|⟨hright,hm,hphase⟩
  · have hlen : a.length 0=6 := by simp [ControlledArm.length,hleft]
    have H : p=0 ∨ p=1 ∨ p=2 ∨ p=3 ∨ p=4 := by omega
    rcases H with rfl|rfl|rfl|rfl|rfl <;> simp [hleft] at Htake
  · have hlen : a.length 0=4 := by simp [ControlledArm.length,hright]
    have H : p=0 ∨ p=1 ∨ p=2 := by omega
    rcases H with rfl|rfl|rfl
    · simp [hright] at Htake
    · have h13 := (a.rankOK 0).2
      exact ⟨hm,by omega,by omega⟩
    · simp [hright] at Htake

theorem ControlledArm.started_budget (a : ControlledArm) {n m : Nat}
    {pre suf : List Nat} (hn : n+1≤m)
    (hocc : a.words m = pre++cycleWord 0 20++suf)
    (hbefore : a.length n<pre.length+2)
    (hafter : pre.length+2≤a.length (n+1)) :
    monitored (a.state (n+1)) = true ∧
      phase (a.state (n+1)) = (a.length (n+1)-pre.length)%4 ∧
      a.length (n+1)-pre.length+a.rank (n+1)≤18 := by
  let z := a.length (n+1)-pre.length
  have hz : 2≤z := by dsimp [z]; omega
  have hcap := a.append_cap n
  have hlen := a.length_step n
  have hz9 : z≤9 := by dsimp [z]; omega
  have h20 : a.length (n+1)<pre.length+20 := by omega
  have H := a.matched_suffix hn hocc (by omega) h20.le
  have Hnext := a.next_cycle_edge hn hocc (by omega) h20
  have hmatch : startMatch ⟨a.state n,a.added n,a.state (n+1)⟩ z = true := by
    by_cases hp : a.length n≤pre.length
    · have hzlen : z≤(a.added n).length := by dsimp [z]; omega
      have hdrop : (a.added n).length-z = pre.length-a.length n := by
        dsimp [z]; omega
      rw [a.append_eq,List.drop_append,List.drop_eq_nil_of_le hp,List.nil_append,← hdrop] at H
      exact start_match_suffix (a.stateOK n) (a.legal n) hz hzlen H Hnext
    · have hep : a.length n=pre.length+1 := by omega
      have Hpre := a.matched_suffix (Nat.le_trans (Nat.le_succ n) hn) hocc (by omega) (by omega)
      have Hpre' : (a.words n).drop pre.length = [2] := by
        rw [Hpre,show a.length n-pre.length=1 by omega]
        rfl
      have hany := a.anyLegal n
      have Hword : a.words n = (a.words n).take pre.length++[2] := by
        rw [← Hpre',List.take_append_drop]
      rw [Hword] at hany
      have Htwo := end_two_afterTwo hany
      have hzEq : z=(a.added n).length+1 := by dsimp [z]; omega
      rw [a.append_eq,List.drop_append_of_le_length (by change pre.length≤a.length n; omega),Hpre'] at H
      change [2]++a.added n = cycleWord 0 z at H
      rw [hzEq] at H
      change 2::a.added n = 2::cycleWord 1 (a.added n).length at H
      have Hword' := (List.cons.inj H).2
      change (edge (a.state (n+1)) (phaseDigit (z%4))).isSome = true at Hnext
      rw [hzEq] at Hnext ⊢
      exact start_match_previous_two (a.stateOK n) (a.legal n) (by omega) Htwo Hword' Hnext
  have Hm := start_match_length hmatch
  simp only [startMatch,Bool.and_eq_true,decide_eq_true_eq] at hmatch
  have hr := a.start_bound n z (by
    simp only [startMatch,Bool.and_eq_true,decide_eq_true_eq]
    exact hmatch)
  exact ⟨Hm.2.2,hmatch.1.2.1,start_run_budget (a.rankOK (n+1)).2 hr⟩

/-- Every finite prefix of a controlled physical arm avoids five
complete repetitions of 2313. This is independent of how long the
arm takes to grow, and permits legal empty restrictions. -/
theorem ControlledArm.no_period20 (a : ControlledArm) (m : Nat) :
    ¬ cycleWord 0 20 <:+: a.words m := by
  intro hocc'
  obtain ⟨pre,suf,hocc0⟩ := hocc'
  have hocc : a.words m = pre++cycleWord 0 20++suf := hocc0.symm
  -- List.IsInfix presents the ambient word as a prefix, infix and suffix.
  have hfull : pre.length+20≤a.length m := by
    dsimp [ControlledArm.length]; rw [hocc,List.length_append,List.length_append,cycleWord_length]; omega
  let P2 (n : Nat) := pre.length+2≤a.length n
  let P20 (n : Nat) := pre.length+20≤a.length n
  have hex2 : ∃ n, P2 n := ⟨m,by dsimp [P2]; omega⟩
  have hex20 : ∃ n, P20 n := ⟨m,hfull⟩
  let K := Nat.find hex2
  let N := Nat.find hex20
  have hK : pre.length+2≤a.length K := Nat.find_spec hex2
  have hN : pre.length+20≤a.length N := Nat.find_spec hex20
  have hNm : N≤m := Nat.find_min' hex20 hfull
  have hKN : K≤N := Nat.find_min' hex2 (by dsimp [P2]; omega)
  have hbefore2 (n : Nat) (hn : n<K) : a.length n<pre.length+2 :=
    Nat.lt_of_not_ge (Nat.find_min hex2 hn)
  have hbefore20 (n : Nat) (hn : n<N) : a.length n<pre.length+20 :=
    Nat.lt_of_not_ge (Nat.find_min hex20 hn)
  have hlen0 : a.length 0≤6 := by
    rcases a.initial with H|⟨H,_,_⟩ <;> simp [ControlledArm.length,H]
  have hNpos : 0<N := by
    by_contra! H
    have hN0 : N=0 := by omega
    rw [hN0] at hN
    omega
  have hKlt : K<N := by
    by_contra! H
    have he : K=N := by omega
    by_cases hk : K=0
    · rw [← he,hk] at hN
      omega
    · let n := K-1
      have hnk : n+1=K := by dsimp [n]; omega
      have Hb := hbefore2 n (by dsimp [n]; omega)
      have HC := a.append_cap n
      have HL := a.length_step n
      rw [hnk] at HL
      rw [← he] at hN
      omega
  have hstart : monitored (a.state K) = true ∧
      phase (a.state K) = (a.length K-pre.length)%4 ∧
      a.length K-pre.length+a.rank K≤18 := by
    by_cases hk : K=0
    · rw [hk] at hK ⊢
      exact a.initial_budget hK (a.matched_suffix (Nat.zero_le m) hocc (by omega) (by omega))
    · let n := K-1
      have hnk : n+1=K := by dsimp [n]; omega
      have H := a.started_budget (n:=n) (m:=m) (by rw [hnk]; exact hKN.trans hNm) hocc
        (hbefore2 n (by dsimp [n]; omega)) (by rw [hnk]; exact hK)
      simpa only [hnk] using H
  have hrun (n : Nat) (hkn : K≤n) (hn : n<N) :
      monitored (a.state n) = true ∧
      phase (a.state n) = (a.length n-pre.length)%4 ∧
      a.length n-pre.length+a.rank n≤18 := by
    induction n,hkn using Nat.le_induction with
    | base => exact hstart
    | succ n hkn ih =>
      obtain ⟨hm,hphase,hbudget⟩ := ih (by omega)
      have hp : pre.length≤a.length n := (show pre.length≤a.length K by omega).trans (a.length_le hkn)
      have Hword := a.matched_append (n:=n) (m:=m) (by omega) hocc hp (hbefore20 (n+1) hn).le
      have Hnext := a.next_cycle_edge (n:=n+1) (m:=m) (by omega) hocc
        (hp.trans (a.length_le (Nat.le_succ n))) (hbefore20 (n+1) hn)
      have hf : extremeFlag (a.state n) (a.added n) (a.state (n+1)) (low (a.state n)) = true := by
        apply (extremeFlag_iff_cycle (a.stateOK n) hm (a.legal n)).mpr
        refine ⟨?_,?_⟩
        · simpa [hphase] using Hword
        · rw [hphase]
          have he : ((a.length n-pre.length)%4+(a.added n).length)%4 =
              (a.length (n+1)-pre.length)%4 := by rw [a.length_step]; omega
          rw [he]
          exact Hnext
      obtain ⟨hm',hphase',hcost⟩ := a.keep_bound n hm hf
      exact ⟨hm',by rw [hphase',hphase,a.length_step]; omega,by rw [a.length_step]; omega⟩
  let n := N-1
  have hnN : n+1=N := by dsimp [n]; omega
  have hnlt : n<N := by dsimp [n]; omega
  have hnK : K≤n := by dsimp [n]; omega
  obtain ⟨hm,hphase,hbudget⟩ := hrun n hnK hnlt
  have hp : pre.length≤a.length n := (show pre.length≤a.length K by omega).trans (a.length_le hnK)
  have h20 := hbefore20 n hnlt
  obtain ⟨hrem,Hprefix⟩ := a.final_append_prefix (n:=n) (m:=m) (by rw [hnN]; exact hNm) hocc hp h20 (by rw [hnN]; exact hN)
  by_cases hf : extremeFlag (a.state n) (a.added n) (a.state (n+1)) (low (a.state n)) = true
  · have H := (a.keep_bound n hm hf).2.2
    omega
  · have he := a.exit_bound n hm (Bool.eq_false_iff.mpr hf)
    have Hprefix' : (a.added n).take (20-(a.length n-pre.length)) =
        (cycleWord (phase (a.state n)) (a.added n).length).take (20-(a.length n-pre.length)) := by
      rw [Hprefix,hphase,cycleWord_take (Nat.mod_lt _ (by decide)) hrem]
    have Hmatch := common_prefix_lower hrem
      (by rw [cycleWord_length]; exact hrem) Hprefix'
    change 20-(a.length n-pre.length) ≤
      exitMatch ⟨a.state n,a.added n,a.state (n+1)⟩ at Hmatch
    have H := exit_run_budget hbudget (a.rankOK n).1 hphase (Hmatch.trans he)
    omega

#print axioms ControlledArm.no_period20
#print axioms ControlledArm.legal_segment
#print axioms ControlledArm.next_cycle_edge
#print axioms ControlledArm.matched_append
#print axioms ControlledArm.final_append_prefix
end Berstein.HazelRankPilot
