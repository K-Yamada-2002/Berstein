import HazelDuties35
import HazelBranchCached19

/-! A conservative one-step local protection checker. It validates
the entire threatened band, rejects every newly fired landing flag,
and requires every existing obligation to be broken or made illegal
by the destination edge. Recursive carry is deliberately not accepted
by this pilot; the separate duties theorem gives its required semantics. -/
namespace Berstein.HazelProtectOne19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudCoverTree Berstein.AdaptiveWidthGeometry
open Berstein.HazelBranch19 Berstein.HazelDuties35
open Berstein.HazelRankPilot (RankMasks)
set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

structure Flag where
  z : Nat
  side : Bool
  s : Nat
  origin : Nat
  word : List Nat
  deriving DecidableEq, Repr

abbrev Flags := Array (List Flag)

def source (row : RowData) (side : Bool) := if side then row.j else row.i
def dest (d : TraceDonor) (side : Bool) := if side then d.j else d.i
def added (d : TraceDonor) (side : Bool) := if side then d.right else d.left

def fires (row : RowData) (d : TraceDonor) (k : Int) (f : Flag) : Bool :=
  if f.s=0 then true else
    let side := xor f.side (decide (0≤k))
    let w := added d side
    let atCut := w.length-f.s
    decide (f.s<w.length) &&
    (w.drop atCut == f.word.take f.s) &&
    (walk (source row side) (w.take atCut) == some f.origin)

def bandLo (row : RowData) (d : TraceDonor) (k : Int) : Nat :=
  if actualFlip row d k then 208-d.band.2 else d.band.1
def bandHi (row : RowData) (d : TraceDonor) (k : Int) : Nat :=
  if actualFlip row d k then 208-d.band.1 else d.band.2

def rowNoFlags (flags : Flags) (row : RowData) (d : TraceDonor) (k : Int) : Bool :=
  (flags[childId row d k]?.getD []).all fun f =>
    !(decide (bandLo row d k ≤ f.z ∧ f.z < bandHi row d k) && fires row d k f)

def noFlagBand (flags : Flags) (row : RowData) (d : TraceDonor) : Bool :=
  (List.range (d.last-d.first+1).toNat).all fun j => rowNoFlags flags row d (d.first+j)

theorem no_flag_sound {flags : Flags} {row : RowData} {d : TraceDonor}
    (h : noFlagBand flags row d=true) {j : Nat} (hj : j<(d.last-d.first+1).toNat)
    {f : Flag} (hf : f ∈ (flags[childId row d (d.first+j)]?.getD []))
    (hz : bandLo row d (d.first+j)≤f.z ∧ f.z<bandHi row d (d.first+j)) :
    fires row d (d.first+j) f=false := by
  have H := List.all_eq_true.mp (List.all_eq_true.mp h j (List.mem_range.mpr hj)) f hf
  simpa [hz] using H

def clearsOne (d : TraceDonor) (p : Duty) : Bool :=
  let w := added d p.side
  if p.word.isPrefixOf w then false
  else if w.isPrefixOf p.word then
    ((p.word.drop w.length).head?).any fun a => (edge (dest d p.side) a).isNone
  else true

def clearsAll (d : TraceDonor) (ps : List Duty) : Bool := ps.all (clearsOne d)

theorem clearsOne_sound {d : TraceDonor} {p : Duty} (hc : clearsOne d p=true)
    {u : List Nat} {j : Nat} (hu : walk (dest d p.side) u = some j) :
    ¬ p.word <+: added d p.side ++ u := by
  intro hf
  let w := added d p.side
  unfold clearsOne at hc
  dsimp only at hc
  split at hc <;> rename_i h
  · contradiction
  · have hn : ¬ p.word <+: w := fun H => h (List.isPrefixOf_iff_prefix.mpr H)
    split at hc <;> rename_i he
    · have hp := List.isPrefixOf_iff_prefix.mp he
      have H := List.prefix_iff_eq_append.mp hp
      have H' : w++p.word.drop w.length <+: w++u := by rw [H]; exact hf
      have hf' := (List.prefix_append_right_inj w).mp H'
      cases hs : p.word.drop w.length with
      | nil => simp [w,hs] at hc
      | cons a rest =>
        have HH : a::rest <+: u := by simpa [hs] using hf'
        obtain ⟨tail,hut⟩ := HH
        rw [← hut] at hu
        change (edge (dest d p.side) a).bind (fun t => walk t (rest++tail))=some j at hu
        have E : (edge (dest d p.side) a).isNone=true := by simpa [w,hs] using hc
        cases hE : edge (dest d p.side) a <;> simp_all
    · have hp : ¬ w <+: p.word := fun H => he (List.isPrefixOf_iff_prefix.mpr H)
      have hw : w <+: w++u := List.prefix_append _ _
      by_cases hlen : p.word.length≤w.length
      · exact hn (List.prefix_of_prefix_length_le hf hw hlen)
      · exact hp (List.prefix_of_prefix_length_le hw hf (by omega))

def checkProtect (limit : Nat) (flags : Flags) (row : RowData) (ms : RankMasks)
    (rank : Nat) (duties : List Duty) (box : Box) (don : Donated TraceDonor) : Bool :=
  checkDonorLong limit row box don &&
  rankBandCheck row ms rank don.certificate &&
  clearsAll don.certificate duties &&
  noFlagBand flags row don.certificate

def ProtectedGood (flags : Flags) (row : RowData) (ms : RankMasks) (rank : Nat)
    (duties : List Duty) (a b r x : ℝ) : Prop :=
  ∃ d q k, GoodAt row d q k a b r x ∧
    d.first≤k ∧ k≤d.last ∧
    rankBandCheck row ms rank d=true ∧
    clearsAll d duties=true ∧ noFlagBand flags row d=true

theorem checkProtect_sound {limit : Nat} {flags : Flags} {row : RowData} {ms : RankMasks}
    {rank : Nat} {duties : List Duty} {box : Box} {don : Donated TraceDonor} {a b r x : ℝ}
    (hc : checkProtect limit flags row ms rank duties box don=true)
    (hbox : InBox box a b r) (hx : Contains don.band x)
    (hS1 : Encl sides[row.i]!.shape a) (hS2 : Encl sides[row.j]!.shape b) :
    ProtectedGood flags row ms rank duties a b r x := by
  obtain ⟨⟨⟨hg,hr⟩,hd⟩,hf⟩ := (Bool.and_eq_true_iff.mp hc).imp_left
     (fun h => (Bool.and_eq_true_iff.mp h).imp_left Bool.and_eq_true_iff.mp)
  obtain ⟨q,k,hgood,hl,hh⟩ := checkDonorLong_sound_witness hg hbox hx hS1 hS2
  exact ⟨don.certificate,q,k,hgood,hl,hh,hr,hd,hf⟩

theorem treeProtect_sound {limit : Nat} {flags : Flags} {row : RowData} {ms : RankMasks}
    {rank : Nat} {duties : List Duty} {box : Box} {need : List Band}
    {tree : CoverTree TraceDonor} {a b r x : ℝ}
    (hc : check (checkProtect limit flags row ms rank duties) box need tree=true)
    (hbox : InBox box a b r) (hx : Covers need x)
    (hS1 : Encl sides[row.i]!.shape a) (hS2 : Encl sides[row.j]!.shape b) :
    ProtectedGood flags row ms rank duties a b r x := by
  let G := fun a b r x =>
    Encl sides[row.i]!.shape a → Encl sides[row.j]!.shape b →
      ProtectedGood flags row ms rank duties a b r x
  have H := Berstein.AdaptiveBudCoverTree.check_sound (Good:=G)
    (fun _ _ _ _ _ _ h hb hx h1 h2 => checkProtect_sound h hb hx h1 h2)
    hbox hx hc
  exact H hS1 hS2

#print axioms no_flag_sound
#print axioms clearsOne_sound
#print axioms treeProtect_sound
end Berstein.HazelProtectOne19
