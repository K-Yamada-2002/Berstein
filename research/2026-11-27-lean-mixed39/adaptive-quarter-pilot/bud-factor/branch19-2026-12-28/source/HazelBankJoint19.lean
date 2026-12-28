import HazelHybridSafe19

/-! The hybrid rule's per-duty lookup must not silently select different
protection jobs. The parser enforces unique (row,atom) identity. Under
that explicit invariant, all fired obligations are contained in one
and the same bank job, or the duty list is empty. -/
namespace Berstein.HazelBankJoint19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.HazelProtectOne19 Berstein.HazelDuties35
open Berstein.HazelLandingSafety19 Berstein.HazelHybridSafe19
set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

def UniqueBank (bank : Bank) : Prop :=
  ∀ (id z : Nat) (ps qs : List Duty), (z,ps) ∈ (bank[id]?.getD []) →
    (z,qs) ∈ (bank[id]?.getD []) → ps=qs

theorem bank_has_entry {bank : Bank} {id z : Nat} {d : Duty}
    (h : bankHas bank id z d=true) :
    ∃ ps, (z,ps) ∈ (bank[id]?.getD []) ∧ d∈ps := by
  obtain ⟨e,he,h⟩ := List.any_eq_true.mp h
  obtain ⟨hz,hd⟩ := Bool.and_eq_true_iff.mp h
  have hz' : e.1=z := of_decide_eq_true hz
  refine ⟨e.2,?_,by simpa using hd⟩
  simpa [← hz'] using he

theorem individual_lookup {flags : Flags} {bank : Bank} {row : RowData} {d : TraceDonor}
    {k : Int} {z : Nat} (h : hybridBand flags bank row d=true)
    (hklo : d.first≤k) (hkhi : k≤d.last)
    (hz : bandLo row d k≤z ∧ z<bandHi row d k) :
    ∀ p∈landingDuties flags row d k z, bankHas bank (childId row d k) z p=true := by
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
  have hF := List.all_eq_true.mp hrow f hm
  have htest : (decide (bandLo row d k≤f.z ∧ f.z<bandHi row d k) && fires row d k f)=true := by
    simp [E,hz,H.2]
  simp only [htest,if_true,Bool.and_eq_true] at hF
  simpa [E] using hF.2

theorem joint_bank_landing {flags : Flags} {bank : Bank} {row : RowData} {d : TraceDonor}
    {k : Int} {z : Nat} (hu : UniqueBank bank)
    (h : hybridBand flags bank row d=true)
    (hklo : d.first≤k) (hkhi : k≤d.last)
    (hz : bandLo row d k≤z ∧ z<bandHi row d k) :
    landingDuties flags row d k z=[] ∨
      ∃ ps, (z,ps)∈(bank[childId row d k]?.getD []) ∧
        ∀ p∈landingDuties flags row d k z, p∈ps := by
  let ds := landingDuties flags row d k z
  have hlookup := individual_lookup h hklo hkhi hz
  cases he : ds with
  | nil => exact Or.inl he
  | cons q qs =>
    have hq : q∈landingDuties flags row d k z := by change q∈ds; simp [he]
    obtain ⟨ps,hps,hqp⟩ := bank_has_entry (hlookup q hq)
    right
    refine ⟨ps,hps,?_⟩
    intro p hp
    obtain ⟨bs,hbs,hpb⟩ := bank_has_entry (hlookup p hp)
    have eq := hu _ _ _ _ hbs hps
    simpa [eq] using hpb

#print axioms bank_has_entry
#print axioms individual_lookup
#print axioms joint_bank_landing
end Berstein.HazelBankJoint19
