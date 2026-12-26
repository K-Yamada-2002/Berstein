import HazelBranchPartition19

/-! Rank is assigned to a closed elementary height atom, not to a
floating-point coordinate. At a shared endpoint either certified
atom may be chosen. A midpoint argument recovers whole-atom
membership from closed interval checks, without discarding endpoints. -/
namespace Berstein.HazelBranch19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveBudCoverTree
set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

def atomIn (xs : Runs) (z : Nat) : Bool :=
  xs.any fun p => decide (p.1≤z ∧ z+1≤p.2)

theorem atomIn_midpoint {xs : Runs} {z : Nat} :
    atomIn xs z=true ↔ Covers (toBands xs) (((z:ℝ)+1/2)/208) := by
  constructor
  · intro h
    obtain ⟨p,hp,hbounds⟩ := List.any_eq_true.mp h
    have H := of_decide_eq_true hbounds
    refine ⟨((p.1:Rat)/208,(p.2:Rat)/208),List.mem_map.mpr ⟨p,hp,rfl⟩,?_⟩
    have h₁ : (p.1:ℝ)≤z := by exact_mod_cast H.1
    have h₂ : (z:ℝ)+1≤p.2 := by exact_mod_cast H.2
    unfold Contains
    push_cast
    constructor <;> linarith
  · intro h
    obtain ⟨band,hp,hx⟩ := h
    change band ∈ xs.map (fun p : Nat × Nat => ((p.1:Rat)/208,(p.2:Rat)/208)) at hp
    obtain ⟨p,hp,he⟩ := List.mem_map.mp hp
    rw [← he] at hx
    unfold Contains at hx
    push_cast at hx
    have hl : p.1≤z := by
      by_contra H
      have H' : (z:ℝ)+1≤p.1 := by exact_mod_cast (Nat.succ_le_of_lt (Nat.lt_of_not_ge H))
      linarith [hx.1]
    have hu : z+1≤p.2 := by
      by_contra H
      have H' : (p.2:ℝ)≤z := by exact_mod_cast (show p.2≤z by omega)
      linarith [hx.2]
    exact List.any_eq_true.mpr ⟨p,hp,decide_eq_true ⟨hl,hu⟩⟩

theorem atomIn_covers {xs : Runs} {z : Nat} {x : ℝ}
    (h : atomIn xs z=true) (hx : (z:ℝ)/208≤x ∧ x≤((z:ℝ)+1)/208) :
    Covers (toBands xs) x := by
  obtain ⟨p,hp,hbounds⟩ := List.any_eq_true.mp h
  have H := of_decide_eq_true hbounds
  have h₁ : (p.1:ℝ)≤z := by exact_mod_cast H.1
  have h₂ : (z:ℝ)+1≤p.2 := by exact_mod_cast H.2
  refine ⟨((p.1:Rat)/208,(p.2:Rat)/208),List.mem_map.mpr ⟨p,hp,rfl⟩,?_⟩
  unfold Contains
  push_cast
  constructor <;> linarith [hx.1,hx.2]

theorem atom_in_subsumed {xs ys : Runs} {z : Nat}
    (hc : runsSubsumed xs ys=true) (hx : atomIn xs z=true) : atomIn ys z=true := by
  obtain ⟨p,hp,hbounds⟩ := List.any_eq_true.mp hx
  obtain ⟨q,hq,hl,hh⟩ := runs_subsumed_sound hc hp
  have H := of_decide_eq_true hbounds
  exact List.any_eq_true.mpr ⟨q,hq,decide_eq_true ⟨hl.trans H.1,H.2.trans hh⟩⟩

theorem disjoint_atoms {xs ys : Runs} {z : Nat}
    (hd : runsDisjoint xs ys=true) (hx : atomIn xs z=true) : atomIn ys z=false := by
  by_contra H
  have hy : atomIn ys z=true := Bool.eq_true_of_not_eq_false H
  obtain ⟨p,hp,hp'⟩ := List.any_eq_true.mp hx
  obtain ⟨q,hq,hq'⟩ := List.any_eq_true.mp hy
  have hp'' := of_decide_eq_true hp'
  have hq'' := of_decide_eq_true hq'
  have E := of_decide_eq_true (List.all_eq_true.mp (List.all_eq_true.mp hd p hp) q hq)
  rcases E with E|E <;> omega

theorem first_atom_unearned {p : RankPack} {rows : Rows}
    (hs : sizesCheck p=true) (ht : stepCheck p rows=true)
    {id l r z : Nat} (hid : id<rowCount) (hl : 0<l) (h19 : l≤19) (hr : r<l)
    (ha : atomIn ((packFirst p l)[id]?.getD []) z=true) :
    atomIn ((packMasks p r)[id]?.getD []) z=false := by
  have H := pack_step_at ht (l:=l-1) (by omega) hid
  have hEq : l-1+1=l := by omega
  rw [hEq] at H
  simp only [stepRowCheck,Bool.and_eq_true] at H
  by_contra hn
  have H' : atomIn ((packMasks p r)[id]?.getD []) z=true := Bool.eq_true_of_not_eq_false hn
  obtain ⟨b,hb,hbb⟩ := List.any_eq_true.mp H'
  obtain ⟨q,hq,hlo,hhi⟩ := pack_mono hs ht r (l-1) (by omega) id b hb
  have hb' := of_decide_eq_true hbb
  have H'' : atomIn ((packMasks p (l-1))[id]?.getD []) z=true :=
    List.any_eq_true.mpr ⟨q,hq,decide_eq_true ⟨hlo.trans hb'.1,hb'.2.trans hhi⟩⟩
  have E := disjoint_atoms H.1.2 H''
  rw [ha] at E
  exact (by decide : true ≠ false) E

theorem residual_atom {base current missing : Runs} {z : Nat}
    (hc : stepRowCheck current base missing=true)
    (hbase : atomIn base z=true) (hn : atomIn current z=false) :
    atomIn missing z=true := by
  have H := (atomIn_midpoint.mp hbase)
  rcases step_row_cover hc H with old|new
  · have E := atomIn_midpoint.mpr old
    rw [hn] at E
    exact False.elim ((by decide : false ≠ true) E)
  · exact atomIn_midpoint.mpr new

#print axioms atomIn_midpoint
#print axioms atomIn_covers
#print axioms first_atom_unearned
#print axioms residual_atom
end Berstein.HazelBranch19
