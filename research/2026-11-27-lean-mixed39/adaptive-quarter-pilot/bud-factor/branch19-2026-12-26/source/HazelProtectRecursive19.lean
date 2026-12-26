import HazelProtectOne19
import HazelAtomRank19

/-! Recursive protection certificate checker. Each carried duty has
a checked child job at strictly smaller atom rank. A rank-discharge
is explicitly conditional on the active-run bound, rather than on
a bare word length. The checker retains every triggered flag test. -/
namespace Berstein.HazelProtectRecursive19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudCoverTree Berstein.AdaptiveWidthGeometry
open Berstein.HazelBranch19 Berstein.HazelDuties35 Berstein.HazelProtectOne19
set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

abbrev RankGrid := Nat → Nat → Nat
abbrev JobKey := Nat × Nat × Nat × List (Bool × List Nat)

def jobKey (id z r : Nat) (ps : List Duty) : JobKey :=
  (id,z,r,ps.map (fun p => (p.side,p.word)))

def activeComplete (row : RowData) (p : Duty) : Bool :=
  (scan (source row p.side) p.word).2.isSome

def prune (row : RowData) (rank : Nat) (ps : List Duty) : List Duty :=
  ps.filter (fun p => !(decide (rank≤p.word.length) && activeComplete row p))

theorem prune_sound {row : RowData} {rank : Nat} {ps : List Duty} {tail : Bool → List Nat}
    (hactive : ∀ p∈ps, activeComplete row p=true → p.word <+: tail p.side → p.word.length<rank)
    (h : Avoids tail (prune row rank ps)) : Avoids tail ps := by
  intro p hp hw
  by_cases hdrop : rank≤p.word.length ∧ activeComplete row p=true
  · exact (Nat.not_lt_of_ge hdrop.1) (hactive p hp hdrop.2 hw)
  · have H : (!(decide (rank≤p.word.length) && activeComplete row p)) = true := by
      cases hc : activeComplete row p
      · simp [hc]
      · have hh : ¬ rank≤p.word.length := fun h => hdrop ⟨h,hc⟩
        simp [hc,hh]
    exact h p (List.mem_filter.mpr ⟨hp,H⟩) hw

def movePair (d : TraceDonor) (k : Int) : AppendPair :=
  ⟨d.left,d.right,decide (0≤k)⟩

theorem added_eq (d : TraceDonor) (k : Int) (side : Bool) :
    (movePair d k).added side = added d side := by cases side <;> rfl

def advanceSafeOne (d : TraceDonor) (k : Int) (p : Duty) : Option (List Duty) :=
  (advanceOne (movePair d k) p).map
    (fun qs => qs.filter (fun q => !(q.word.head?.any (fun a => (edge (dest d p.side) a).isNone))))

def advanceSafe (d : TraceDonor) (k : Int) : List Duty → Option (List Duty)
  | [] => some []
  | p::ps => do
    let a ← advanceSafeOne d k p
    let b ← advanceSafe d k ps
    pure (a++b)

theorem advanceSafeOne_sound {d : TraceDonor} {k : Int} {p : Duty} {next : List Duty}
    (hc : advanceSafeOne d k p=some next) (tail : Bool → List Nat)
    (hleg : ∀ side, ∃ j, walk (dest d side) (tail (newSide side (movePair d k).swap))=some j)
    (ht : Avoids tail next) : ¬p.word <+: beforeTail (movePair d k) tail p.side := by
  cases he : advanceOne (movePair d k) p with
  | none => simp [advanceSafeOne,he] at hc
  | some qs =>
    have hq : Avoids tail qs := by
      intro q hq hw
      by_cases hblocked : q.word.head?.any (fun a => (edge (dest d p.side) a).isNone)=true
      · -- A nonempty output of advanceOne has exactly the transported side.
        have hside : q.side = newSide p.side (movePair d k).swap := by
          unfold advanceOne at he
          dsimp only at he
          split at he
          · contradiction
          · split at he
            · have H : qs=[⟨newSide p.side (movePair d k).swap,p.word.drop ((movePair d k).added p.side).length⟩] := by
                simpa using he.symm
              rw [H] at hq
              have H' := List.mem_singleton.mp hq
              rw [H']
            · have H : qs=[] := by simpa using he.symm
              rw [H] at hq
              simp at hq
        cases hword : q.word with
        | nil => simp [hword] at hblocked
        | cons a rest =>
          have he' : edge (dest d p.side) a=none := by simpa [hword] using hblocked
          obtain ⟨j,hj⟩ := hleg p.side
          have hj' : walk (dest d p.side) (tail q.side)=some j := by rwa [hside]
          exact discharge_by_edge hword he' hj' hw
      · have hnext : q∈next := by
          have H : qs.filter (fun q => !(q.word.head?.any (fun a => (edge (dest d p.side) a).isNone))) = next :=
            by simpa [advanceSafeOne,he] using hc
          rw [← H]
          exact List.mem_filter.mpr ⟨hq,by simp [hblocked]⟩
        exact ht q hnext hw
    exact advanceOne_sound he tail hq

theorem advanceSafe_sound {d : TraceDonor} {k : Int} {ps next : List Duty}
    (hc : advanceSafe d k ps=some next) (tail : Bool → List Nat)
    (hleg : ∀ side, ∃ j, walk (dest d side) (tail (newSide side (movePair d k).swap))=some j)
    (ht : Avoids tail next) : Avoids (beforeTail (movePair d k) tail) ps := by
  induction ps generalizing next with
  | nil => simp [Avoids]
  | cons p ps ih =>
    cases ha : advanceSafeOne d k p with
    | none => simp [advanceSafe,ha] at hc
    | some a =>
      cases hb : advanceSafe d k ps with
      | none => simp [advanceSafe,ha,hb] at hc
      | some b =>
        have H : a++b=next := by simpa [advanceSafe,ha,hb] using hc
        subst next
        intro q hq
        rcases List.mem_cons.mp hq with rfl|hq
        · exact advanceSafeOne_sound ha tail hleg (fun x hx => ht x (List.mem_append_left _ hx))
        · exact ih hb (fun x hx => ht x (List.mem_append_right _ hx)) q hq

def landingRank (rank : Nat) (row : RowData) (d : TraceDonor) :=
  if cost row d=0 then 19 else rank-cost row d

def checkChild (grid : RankGrid) (accepted : JobKey → Bool)
    (flags : Flags) (row : RowData) (rank : Nat) (ps : List Duty)
    (d : TraceDonor) (k : Int) : Bool :=
  match advanceSafe d k ps with
  | none => false
  | some next =>
    rowNoFlags flags row d k &&
    (List.range' (bandLo row d k) (bandHi row d k-bandLo row d k)).all fun z =>
      let id := childId row d k
      let r := grid id z
      decide (0<r ∧ r≤landingRank rank row d) &&
      (next.isEmpty || (decide (r<rank) && accepted (jobKey id z r next)))

def checkRecursive (limit : Nat) (grid : RankGrid) (accepted : JobKey → Bool)
    (flags : Flags) (row : RowData) (rank : Nat) (ps : List Duty)
    (box : Box) (don : Donated TraceDonor) : Bool :=
  let d := don.certificate
  checkDonorLong limit row box don &&
  decide (follow row d<rank) &&
  (List.range (d.last-d.first+1).toNat).all fun j =>
    checkChild grid accepted flags row rank ps d (d.first+j)

theorem checkChild_sound {grid : RankGrid} {accepted : JobKey → Bool} {flags : Flags}
    {row : RowData} {rank : Nat} {ps : List Duty} {d : TraceDonor} {k : Int} {z : Nat}
    (h : checkChild grid accepted flags row rank ps d k=true)
    (hz : z ∈ List.range' (bandLo row d k) (bandHi row d k-bandLo row d k)) :
    ∃ next, advanceSafe d k ps=some next ∧ rowNoFlags flags row d k=true ∧
      0<grid (childId row d k) z ∧ grid (childId row d k) z≤landingRank rank row d ∧
      (next=[] ∨ (grid (childId row d k) z<rank ∧
        accepted (jobKey (childId row d k) z (grid (childId row d k) z) next)=true)) := by
  unfold checkChild at h
  cases he : advanceSafe d k ps with
  | none => simp [he] at h
  | some next =>
    simp only [he,Bool.and_eq_true] at h
    have H := List.all_eq_true.mp h.2 z hz
    simp only [Bool.and_eq_true,decide_eq_true_eq,Bool.or_eq_true,List.isEmpty_iff] at H
    exact ⟨next,rfl,h.1,H.1.1,H.1.2,H.2⟩

def RecursiveGood (grid : RankGrid) (accepted : JobKey → Bool) (flags : Flags)
    (row : RowData) (rank : Nat) (ps : List Duty) (a b r x : ℝ) : Prop :=
  ∃ d q k, GoodAt row d q k a b r x ∧ d.first≤k ∧ k≤d.last ∧
    follow row d<rank ∧ checkChild grid accepted flags row rank ps d k=true

theorem checkRecursive_sound {limit : Nat} {grid : RankGrid} {accepted : JobKey → Bool}
    {flags : Flags} {row : RowData} {rank : Nat} {ps : List Duty} {box : Box}
    {don : Donated TraceDonor} {a b r x : ℝ}
    (hc : checkRecursive limit grid accepted flags row rank ps box don=true)
    (hbox : InBox box a b r) (hx : Contains don.band x)
    (hS1 : Encl sides[row.i]!.shape a) (hS2 : Encl sides[row.j]!.shape b) :
    RecursiveGood grid accepted flags row rank ps a b r x := by
  obtain ⟨⟨ho,hf⟩,hchild⟩ := (Bool.and_eq_true_iff.mp hc).imp_left Bool.and_eq_true_iff.mp
  obtain ⟨q,k,hgood,hl,hh⟩ := checkDonorLong_sound_witness ho hbox hx hS1 hS2
  let j := (k-don.certificate.first).toNat
  have hj : j<(don.certificate.last-don.certificate.first+1).toNat := by dsimp [j]; omega
  have he : don.certificate.first+(j:Int)=k := by dsimp [j]; omega
  refine ⟨don.certificate,q,k,hgood,hl,hh,of_decide_eq_true hf,?_⟩
  rw [← he]
  exact List.all_eq_true.mp hchild j (List.mem_range.mpr hj)

theorem treeRecursive_sound {limit : Nat} {grid : RankGrid} {accepted : JobKey → Bool}
    {flags : Flags} {row : RowData} {rank : Nat} {ps : List Duty}
    {box : Box} {need : List Band} {tree : CoverTree TraceDonor} {a b r x : ℝ}
    (hc : check (checkRecursive limit grid accepted flags row rank ps) box need tree=true)
    (hbox : InBox box a b r) (hx : Covers need x)
    (hS1 : Encl sides[row.i]!.shape a) (hS2 : Encl sides[row.j]!.shape b) :
    RecursiveGood grid accepted flags row rank ps a b r x := by
  let G := fun a b r x =>
    Encl sides[row.i]!.shape a → Encl sides[row.j]!.shape b →
      RecursiveGood grid accepted flags row rank ps a b r x
  have H := Berstein.AdaptiveBudCoverTree.check_sound (Good:=G)
    (fun _ _ _ _ _ _ h hb hx h1 h2 => checkRecursive_sound h hb hx h1 h2)
    hbox hx hc
  exact H hS1 hS2

#print axioms prune_sound
#print axioms advanceSafe_sound
#print axioms checkChild_sound
#print axioms treeRecursive_sound
end Berstein.HazelProtectRecursive19
