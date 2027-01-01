import HazelStateShape19

namespace Berstein.HazelOrdinaryHoleWitness19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveWidthGeometry Berstein.HazelRootedShape19
open Berstein.HazelStateShape19 Berstein.HazelPhysicalCut19
open Berstein.HazelReachableShape19 Berstein.HazelEntryGeometry

set_option maxRecDepth 50000
set_option maxHeartbeats 8000000


theorem finite0 :
    ∃ w : List Nat, goodDigits w ∧ (∃ t, w=rightSeed++t) ∧
      WalkWitness 31 w ∧
      wordImage w.reverse 0 = (230728/762853:ℝ) ∧
      (332551774525/1099511627776:ℝ) ≤ wordImage w.reverse 0 ∧ wordImage w.reverse 0 ≤ (89268687242441964087/295147905179352825856:ℝ) := by
  refine ⟨[1,2,3,1,3,2,3,1,3,2,3,1,3,3,3], ?_, ⟨[3,2,3,1,3,2,3,1,3,3,3],rfl⟩, ?_, ?_, ?_, ?_⟩
  · intro d hd
    simp only [List.mem_cons,List.not_mem_nil,or_false] at hd
    rcases hd with rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl <;> decide
  · refine ⟨0,31,by decide,by decide,Or.inl rfl⟩
  · norm_num [wordImage]
  · norm_num [wordImage]
  · norm_num [wordImage]

#print axioms finite0

theorem finite1 :
    ∃ w : List Nat, goodDigits w ∧ (∃ t, w=rightSeed++t) ∧
      WalkWitness 5 w ∧
      wordImage w.reverse 0 = (550846/1492479:ℝ) ∧
      (108933554824021373305/295147905179352825856:ℝ) ≤ wordImage w.reverse 0 ∧ wordImage w.reverse 0 ≤ (54466777415129804581/147573952589676412928:ℝ) := by
  refine ⟨[1,2,3,1,3,2,3,1,3,2,3,1,3,2,2,1,2], ?_, ⟨[3,2,3,1,3,2,3,1,3,2,2,1,2],rfl⟩, ?_, ?_, ?_, ?_⟩
  · intro d hd
    simp only [List.mem_cons,List.not_mem_nil,or_false] at hd
    rcases hd with rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl <;> decide
  · refine ⟨0,5,by decide,by decide,Or.inl rfl⟩
  · norm_num [wordImage]
  · norm_num [wordImage]
  · norm_num [wordImage]

#print axioms finite1

theorem leftseed0 :
    ∃ w : List Nat, goodDigits w ∧ (∃ t, w=leftSeed++t) ∧
      WalkWitness 31 w ∧
      wordImage w.reverse 0 = (2646119/8748829:ℝ) ∧
      (332551774525/1099511627776:ℝ) ≤ wordImage w.reverse 0 ∧ wordImage w.reverse 0 ≤ (89268687242441964087/295147905179352825856:ℝ) := by
  refine ⟨[1,1,1,1,1,1,2,3,1,3,2,3,1,3,2,3,1,3,3,3], ?_, ⟨[2,3,1,3,2,3,1,3,2,3,1,3,3,3],rfl⟩, ?_, ?_, ?_, ?_⟩
  · intro d hd
    simp only [List.mem_cons,List.not_mem_nil,or_false] at hd
    rcases hd with rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl <;> decide
  · refine ⟨0,31,by decide,by decide,Or.inl rfl⟩
  · norm_num [wordImage]
  · norm_num [wordImage]
  · norm_num [wordImage]

#print axioms leftseed0

theorem leftseed1 :
    ∃ w : List Nat, goodDigits w ∧ (∃ t, w=leftSeed++t) ∧
      WalkWitness 5 w ∧
      wordImage w.reverse 0 = (1969846/5337161:ℝ) ∧
      (108933554824021373305/295147905179352825856:ℝ) ≤ wordImage w.reverse 0 ∧ wordImage w.reverse 0 ≤ (54466777415129804581/147573952589676412928:ℝ) := by
  refine ⟨[1,1,1,1,1,1,2,1,3,2,3,1,3,2,3,1,3,2,2,1,2], ?_, ⟨[2,1,3,2,3,1,3,2,3,1,3,2,2,1,2],rfl⟩, ?_, ?_, ?_, ?_⟩
  · intro d hd
    simp only [List.mem_cons,List.not_mem_nil,or_false] at hd
    rcases hd with rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl <;> decide
  · refine ⟨0,5,by decide,by decide,Or.inl rfl⟩
  · norm_num [wordImage]
  · norm_num [wordImage]
  · norm_num [wordImage]

#print axioms leftseed1

end Berstein.HazelOrdinaryHoleWitness19
