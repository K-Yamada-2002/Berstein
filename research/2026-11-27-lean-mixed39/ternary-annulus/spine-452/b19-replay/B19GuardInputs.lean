import B19SharpUpperGen

namespace Berstein.B19Sharp
open Berstein.OutwardGuard

def offsets : List ℤ :=
  ((List.range 65).map (fun i => (i : ℤ)-32)).filter (· != 0)

def caseAt (cert : List (ℤ × String)) (k : ℤ) : Bool :=
  match cert.lookup k with
  | none => false
  | some t => validate (pointBad k) t

def checkInputs (cert : List (ℤ × String)) : Bool :=
  (SecondGuard.greedyReceipt (reversed profile) inwardLabel &&
    SecondGuard.greedyReceipt profile commonLabel) && offsets.all (caseAt cert)

theorem checkInputs_sound (cert : List (ℤ × String))
    (ok : checkInputs cert = true) : GuardInputs := by
  obtain ⟨g,h⟩ := Bool.and_eq_true_iff.mp ok
  obtain ⟨l,r⟩ := Bool.and_eq_true_iff.mp g
  refine ⟨l,r,?_⟩
  intro k lo hi nz
  have hm : k ∈ offsets := by
    unfold offsets
    apply List.mem_filter.mpr
    have H : ((k+32).toNat : ℤ) = k+32 := Int.toNat_of_nonneg (by omega)
    have hn : (k+32).toNat < 65 := by omega
    have e : ((k+32).toNat : ℤ)-32 = k := by omega
    have Hmem : ((k+32).toNat : ℤ)-32 ∈
        List.map (fun i : Nat => (i : ℤ)-32) (List.range 65) :=
      List.mem_map_of_mem (List.mem_range.mpr hn)
    rw [e] at Hmem
    exact ⟨Hmem, by simp [nz]⟩
  have p := List.all_eq_true.mp h k hm
  unfold caseAt at p
  split at p
  · contradiction
  · rename_i t _
    exact ⟨t,p⟩

#print axioms checkInputs_sound
end Berstein.B19Sharp
