import AdaptiveBudTailSemantics
import AdaptiveBudShape

namespace Berstein.AdaptiveBudPacket
open HallRay.ContinuedFraction

def bans : List (List Nat) := [[1,3,1,3],[3,1,3,1],[2,1,3,1,2]]

theorem no_banned_walk : (List.range 15).all (fun i =>
    bans.all (fun w => (walk i w).isNone)) = true := by decide +kernel

theorem walk_edge {s : Nat → Nat} {u : Nat → PartialQuotient}
    (he : ∀ k, edge (s k) (u k).val = some (s (k+1))) (n k : Nat) :
    walk (s k) ((List.range n).map (fun j => (u (k+j)).val)) = some (s (k+n)) := by
  induction n generalizing k with
  | zero => simp [walk]
  | succ n ih =>
    have h := he k
    unfold edge at h
    split at h
    · rename_i hcond
      injection h with h'
      have hcond' : (1 ≤ (u k).val && (u k).val ≤ 3 &&
          0 ≤ sides[s k]!.next[(u k).val-1]!) = true := by
        simp only [Bool.and_eq_true, decide_eq_true_eq] at hcond ⊢
        aesop
      simp only [List.range_succ_eq_map,List.map_cons,List.map_map,Function.comp_def,Nat.add_zero,walk]
      rw [if_pos hcond', h']
      simpa [Nat.add_assoc,Nat.add_comm,Nat.add_left_comm,Nat.succ_eq_add_one] using ih (k+1)
    · contradiction

theorem paths_avoid_bans (u : Nat → PartialQuotient) (s : Nat → Nat)
    (hs : ∀ k, s k < 15) (he : ∀ k, edge (s k) (u k).val = some (s (k+1))) :
    ∀ k w, w ∈ bans → ((List.range w.length).map (fun j => (u (k+j)).val)) ≠ w := by
  intro k w hw h
  have hno := List.all_eq_true.mp (List.all_eq_true.mp no_banned_walk (s k)
    (List.mem_range.mpr (hs k))) w hw
  have hsome := walk_edge he w.length k
  rw [h] at hsome
  rw [hsome] at hno
  contradiction

#print axioms paths_avoid_bans
end Berstein.AdaptiveBudPacket
