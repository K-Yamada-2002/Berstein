import HazelBranch19

namespace Berstein.HazelBranch19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket

def monitorCheck : Bool :=
  (List.range 42).all (fun i => [1,2,3].all (fun d =>
    (!active i d || (edge i d).any monitored))) &&
  (List.range 42).all (fun i =>
    match sides[i]!.restrictTo with
    | none => true
    | some j => [1,2,3].all (fun d =>
       !(active i d && (edge j d).isSome) ||
       (active j d && edge i d == edge j d)))

theorem monitor_checked : monitorCheck = true := by decide +kernel

theorem active_edge_target {i d : Nat} (hi : i<42) (hd : d∈[1,2,3])
    (ha : active i d=true) : ∃ j, edge i d=some j ∧ monitored j=true := by
  have H := List.all_eq_true.mp
    (List.all_eq_true.mp (Bool.and_eq_true_iff.mp monitor_checked).1 i (List.mem_range.mpr hi)) d hd
  rw [ha] at H
  cases he : edge i d with
  | none => simp [he] at H
  | some j => exact ⟨j,rfl,by simpa [he] using H⟩

theorem restriction_active {i j d k : Nat} (hi : i<42)
    (hr : sides[i]!.restrictTo=some j) (hd : d∈[1,2,3])
    (ha : active i d=true) (he : edge j d=some k) :
    active j d=true ∧ edge i d=some k := by
  have H := List.all_eq_true.mp (Bool.and_eq_true_iff.mp monitor_checked).2 i (List.mem_range.mpr hi)
  rw [hr] at H
  have D := List.all_eq_true.mp H d hd
  simpa [ha,he,Bool.and_eq_true] using D

/-- The active prefix length counted by the checker. An empty path
ending in an active state is legitimate, but continuation pays one. -/
theorem scan_some_count {i j n : Nat} {w : List Nat}
    (h : scan i w=(n,some j)) : n=w.length ∧ walk i w=some j := by
  induction w generalizing i j n with
  | nil =>
    simp [scan] at h
    obtain ⟨rfl,rfl⟩ := h
    exact ⟨rfl,rfl⟩
  | cons d ds ih =>
    simp only [scan] at h
    split at h <;> rename_i ha
    · cases he : edge i d with
      | none => simp [he] at h
      | some k =>
        rw [he] at h
        change ((scan k ds).1+1,(scan k ds).2)=(n,some j) at h
        cases hs : scan k ds with
        | mk m t =>
          rw [hs] at h
          simp only [Prod.mk.injEq] at h
          obtain ⟨hm,ht⟩ := h
          subst t
          have H := ih hs
          constructor
          · simp; omega
          · change (edge i d).bind (fun z => walk z ds)=some j
            simp [he,H.2]
    · simp at h

theorem progress_continued {i k j : Nat} {w : List Nat}
    (hi : monitored i=true) (hs : scan i w=(w.length,some k))
    (hc : continuation k j=true) :
    (progress i w j).1=w.length ∧
    (progress i w j).2=max 1 w.length := by
  simp [progress,hi,hs,hc]

theorem positive_empty_continuation (i j : Nat) (hi : monitored i=true)
    (hc : continuation i j=true) : progress i [] j = (0,1) := by
  simp [progress,hi,scan,hc]

/-- Arithmetic endgame for a single arm: stopping in a chunk requires
m<j; continuing consumes at least m and at least one rank. This
abstracts the induction independently of the geometric replay. -/
inductive RunBound : Nat → Nat → Prop
  | stop {j m : Nat} : m<j → RunBound j m
  | next {j c m r q : Nat} : 0<c → m≤c → r≤j-c → 0<r →
      c<j → RunBound r q → RunBound j (m+q)

theorem run_lt_rank {j m : Nat} (h : RunBound j m) : m<j := by
  induction h with
  | stop hm => exact hm
  | next hc hm hr hrp hj _ ih => omega

theorem impossible_infinite_decreases (rank : Nat → Nat) (h : ∀ n, rank (n+1)<rank n) : False := by
  have H (n : Nat) : rank n+n≤rank 0 := by
    induction n with
    | zero => simp
    | succ n ih => have := h n; omega
  have H' := H (rank 0+1)
  omega

#print axioms monitor_checked
#print axioms restriction_active
#print axioms scan_some_count
#print axioms run_lt_rank
end Berstein.HazelBranch19
