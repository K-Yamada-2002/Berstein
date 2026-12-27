import HazelHybridCore19
import HazelLandingSafety19

namespace Berstein.HazelHybridSafe19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.HazelBranch19 Berstein.HazelProtectOne19 Berstein.HazelDuties35
open Berstein.HazelLandingSafety19
set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

def bankSafe (bank : Bank) (id z : Nat) (tail : Bool → List Nat) : Prop :=
  ∀ e∈(bank[id]?.getD []), e.1=z → Avoids tail e.2

theorem bank_has_sound {bank : Bank} {id z : Nat} {d : Duty} {tail : Bool → List Nat}
    (h : bankHas bank id z d=true) (hs : bankSafe bank id z tail) :
    ¬ d.word <+: tail d.side := by
  obtain ⟨e,he,h⟩ := List.any_eq_true.mp h
  obtain ⟨hz,hd⟩ := Bool.and_eq_true_iff.mp h
  exact hs e he (of_decide_eq_true hz) d (by simpa using hd)

theorem hybrid_landing_safe {flags : Flags} {bank : Bank} {row : RowData} {d : TraceDonor}
    {k : Int} {z : Nat} {tail : Bool → List Nat}
    (h : hybridBand flags bank row d=true)
    (hklo : d.first≤k) (hkhi : k≤d.last)
    (hz : bandLo row d k≤z ∧ z<bandHi row d k)
    (hs : bankSafe bank (childId row d k) z tail) :
    Avoids tail (landingDuties flags row d k z) := by
  intro p hp
  unfold landingDuties firedFlags at hp
  obtain ⟨f,hf,rfl⟩ := List.mem_map.mp hp
  obtain ⟨hm,hfire⟩ := List.mem_filter.mp hf
  have H := Bool.and_eq_true_iff.mp hfire
  have E : f.z=z := of_decide_eq_true H.1
  let j := (k-d.first).toNat
  have hj : j<(d.last-d.first+1).toNat := by dsimp [j]; omega
  have he : d.first+(j:Int)=k := by dsimp [j]; omega
  have hrow := List.all_eq_true.mp h j (List.mem_range.mpr hj)
  rw [he] at hrow
  unfold hybridRow at hrow
  have hF := List.all_eq_true.mp hrow f hm
  have hb : decide (bandLo row d k≤f.z ∧ f.z<bandHi row d k)=true := by simpa [E] using hz
  rw [hb,H.2] at hF
  simp only [Bool.and_self,if_true,Bool.and_eq_true] at hF
  apply bank_has_sound
  · simpa [E] using hF.2
  · exact hs

#print axioms bank_has_sound
#print axioms hybrid_landing_safe
end Berstein.HazelHybridSafe19
