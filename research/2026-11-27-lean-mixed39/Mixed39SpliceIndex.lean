import Mixed39Guard
import Mathlib.Order.LiminfLimsup

namespace Berstein.Mixed39.Splice
open HallRay.ContinuedFraction
open Filter
open Berstein.Mixed39.Cell4 (pq)

def radius (k : Nat) : Nat := 2*k + 12
def blockLength (k : Nat) : Nat := 2 * radius k + 8
def start (k : Nat) : Nat := 2*k*k + 30*k
def mark (k : Nat) : Nat := start k + radius k + 1

theorem start_succ (k : Nat) : start (k+1) = start k + blockLength k := by
  unfold start blockLength radius
  ring

theorem strict_start : StrictMono start := by
  apply strictMono_nat_of_lt_succ
  intro k
  rw [start_succ]
  unfold blockLength
  omega

theorem self_le_start (k : Nat) : k ≤ start k := by
  unfold start
  omega

theorem mark_in_block (k : Nat) : start k ≤ mark k ∧ mark k < start (k+1) := by
  rw [start_succ]
  unfold mark blockLength
  omega

theorem exists_owner (n : Nat) : ∃ k, n < start (k+1) :=
  ⟨n, lt_of_lt_of_le (by omega) (self_le_start (n+1))⟩

def owner (n : Nat) : Nat := Nat.find (exists_owner n)

theorem owner_interval (n : Nat) :
    start (owner n) ≤ n ∧ n < start (owner n + 1) := by
  refine ⟨?_,Nat.find_spec (exists_owner n)⟩
  cases he : owner n with
  | zero => simp [start]
  | succ k =>
      have hd : k < Nat.find (exists_owner n) := by change k < owner n; omega
      exact le_of_not_gt (Nat.find_min (exists_owner n) hd)

theorem owner_unique (n k : Nat) (hl : start k ≤ n) (hr : n < start (k+1)) :
    owner n = k := by
  have ho := owner_interval n
  by_contra hne
  rcases lt_or_gt_of_ne hne with hlt | hgt
  · have hh : start (owner n+1) ≤ start k := strict_start.monotone (by omega)
    omega
  · have hh : start (k+1) ≤ start (owner n) := strict_start.monotone (by omega)
    omega

theorem owner_mark (k : Nat) : owner (mark k) = k :=
  owner_unique _ _ (mark_in_block k).1 (mark_in_block k).2

theorem mark_ge (k : Nat) : k ≤ mark k :=
  (self_le_start k).trans (mark_in_block k).1

theorem mark_strict : StrictMono mark := by
  apply strictMono_nat_of_lt_succ
  intro k
  exact (mark_in_block k).2.trans_le (mark_in_block (k+1)).1

/-- A marked window far enough into the concatenation lies wholly in the
copied part of its block. Its left endpoints are written without Nat subtraction. -/
theorem marked_window_inside (N n k : Nat)
    (hfar : start N + N ≤ n) (hnear₁ : n ≤ mark k + N) (hnear₂ : mark k ≤ n + N) :
    N ≤ k ∧ start k + 1 + N ≤ n ∧ n + N ≤ mark k + radius k := by
  have hNk : N ≤ k := by
    by_contra hb
    have hs : start (k+1) ≤ start N := strict_start.monotone (by omega)
    have hm := (mark_in_block k).2
    omega
  exact ⟨hNk, by unfold mark radius at *; omega, by unfold radius at *; omega⟩

theorem eventual_limsup_eq (U : Nat → ℝ) (t : ℝ) (a b : ℝ)
    (hlo : ∀ n, a ≤ U n) (hhi : ∀ n, U n ≤ b)
    (upper : ∀ ε > 0, ∃ n₀, ∀ n ≥ n₀, U n ≤ t + ε)
    (marks : ∀ ε > 0, ∃ k₀, ∀ k ≥ k₀, t - ε ≤ U (mark k)) :
    Filter.limsup U atTop = t := by
  have hbounded : atTop.IsBoundedUnder (· ≤ ·) U :=
    ⟨b, by rw [Filter.eventually_map]; exact Filter.Eventually.of_forall hhi⟩
  have hcobounded : atTop.IsCoboundedUnder (· ≤ ·) U :=
    Filter.IsBoundedUnder.isCoboundedUnder_le ⟨a, by rw [Filter.eventually_map]; exact Filter.Eventually.of_forall hlo⟩
  apply le_antisymm
  · refine (Filter.limsup_le_iff' hcobounded hbounded).2 ?_
    intro y hy
    obtain ⟨n,hn⟩ := upper (y-t) (by linarith)
    exact Filter.eventually_atTop.2 ⟨n,fun i hi => by linarith [hn i hi]⟩
  · refine (Filter.le_limsup_iff' hcobounded hbounded).2 ?_
    intro y hy
    obtain ⟨k,hk⟩ := marks (t-y) (by linarith)
    rw [Filter.frequently_atTop]
    intro n
    let j := max n k
    have hjn : n ≤ j := le_max_left _ _
    have hjk : k ≤ j := le_max_right _ _
    exact ⟨mark j,hjn.trans (mark_ge j),by linarith [hk j hjk]⟩

end Berstein.Mixed39.Splice
#print axioms Berstein.Mixed39.Splice.marked_window_inside
#print axioms Berstein.Mixed39.Splice.eventual_limsup_eq
