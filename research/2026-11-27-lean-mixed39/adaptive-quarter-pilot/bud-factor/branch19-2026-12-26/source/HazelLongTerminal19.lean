import HazelActiveRun19
import HazelProtectRecursiveCached19

namespace Berstein.HazelProtectRecursive19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudCoverTree Berstein.AdaptiveWidthGeometry
open Berstein.HazelBranch19 Berstein.HazelDuties35 Berstein.HazelProtectOne19
set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

/-- All monitored terminal suffixes beginning strictly inside the
hand have length at most two. Unlike the short-hand bound this is
checked even if there is no active edge after landing. -/
def terminalSafe (i : Nat) (w : List Nat) : Bool :=
  (List.range w.length).all fun k =>
    if 0<k then
      match walk i (w.take k) with
      | none => false
      | some j =>
        if (scan j (w.drop k)).2.isSome then decide ((w.drop k).length≤2) else true
    else true

theorem terminal_safe_sound {i j k t : Nat} {w : List Nat}
    (hc : terminalSafe i w=true) (hk : 0<k) (hk' : k<w.length)
    (hw : walk i (w.take k)=some j) (ha : ActiveWord j (w.drop k) t) :
    (w.drop k).length≤2 := by
  have H := List.all_eq_true.mp hc k (List.mem_range.mpr hk')
  simpa [hk,hw,ha.scanned] using H

def terminalOk (row : RowData) (d : TraceDonor) : Bool :=
  decide (d.left.length+d.right.length≤8) ||
  (terminalSafe row.i d.left && terminalSafe row.j d.right)

def checkLongRecursive (limit : Nat) (grid : RankGrid) (accepted : JobKey → Bool)
    (flags : Flags) (row : RowData) (rank : Nat) (ps : List Duty)
    (box : Box) (don : Donated TraceDonor) : Bool :=
  checkRecursive limit grid accepted flags row rank ps box don &&
    terminalOk row don.certificate

def LongRecursiveGood (grid : RankGrid) (accepted : JobKey → Bool) (flags : Flags)
    (row : RowData) (rank : Nat) (ps : List Duty) (a b r x : ℝ) : Prop :=
  ∃ d q k, GoodAt row d q k a b r x ∧ d.first≤k ∧ k≤d.last ∧
    follow row d<rank ∧ checkChild grid accepted flags row rank ps d k=true ∧ terminalOk row d=true

theorem checkLongRecursive_sound {limit : Nat} {grid : RankGrid} {accepted : JobKey → Bool}
    {flags : Flags} {row : RowData} {rank : Nat} {ps : List Duty} {box : Box}
    {don : Donated TraceDonor} {a b r x : ℝ}
    (hc : checkLongRecursive limit grid accepted flags row rank ps box don=true)
    (hbox : InBox box a b r) (hx : Contains don.band x)
    (hS1 : Encl sides[row.i]!.shape a) (hS2 : Encl sides[row.j]!.shape b) :
    LongRecursiveGood grid accepted flags row rank ps a b r x := by
  obtain ⟨hrec,ht⟩ := Bool.and_eq_true_iff.mp hc
  obtain ⟨⟨ho,hf⟩,hchild⟩ := (Bool.and_eq_true_iff.mp hrec).imp_left Bool.and_eq_true_iff.mp
  obtain ⟨q,k,hgood,hl,hh⟩ := checkDonorLong_sound_witness ho hbox hx hS1 hS2
  let j := (k-don.certificate.first).toNat
  have hj : j<(don.certificate.last-don.certificate.first+1).toNat := by dsimp [j]; omega
  have he : don.certificate.first+(j:Int)=k := by dsimp [j]; omega
  refine ⟨don.certificate,q,k,hgood,hl,hh,of_decide_eq_true hf,?_,ht⟩
  rw [← he]; exact List.all_eq_true.mp hchild j (List.mem_range.mpr hj)

theorem treeLongRecursive_sound {limit : Nat} {grid : RankGrid} {accepted : JobKey → Bool}
    {flags : Flags} {row : RowData} {rank : Nat} {ps : List Duty}
    {box : Box} {need : List Band} {tree : CoverTree TraceDonor} {a b r x : ℝ}
    (hc : check (checkLongRecursive limit grid accepted flags row rank ps) box need tree=true)
    (hbox : InBox box a b r) (hx : Covers need x)
    (hS1 : Encl sides[row.i]!.shape a) (hS2 : Encl sides[row.j]!.shape b) :
    LongRecursiveGood grid accepted flags row rank ps a b r x := by
  let G := fun a b r x =>
    Encl sides[row.i]!.shape a → Encl sides[row.j]!.shape b →
      LongRecursiveGood grid accepted flags row rank ps a b r x
  have H := Berstein.AdaptiveBudCoverTree.check_sound (Good:=G)
    (fun _ _ _ _ _ _ h hb hx h1 h2 => checkLongRecursive_sound h hb hx h1 h2)
    hbox hx hc
  exact H hS1 hS2

#print axioms terminal_safe_sound
#print axioms treeLongRecursive_sound
end Berstein.HazelProtectRecursive19
