import HazelRootedTrim19
import HazelPhysicalCut19

/-! A reversed finite word preserves an additional constraint: its
reverse must walk in the original finite chart and end at a physical
state related to the actual (possibly restricted) state. -/
namespace Berstein.HazelStateShape19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudCoverTree Berstein.AdaptiveWidthGeometry
open Berstein.HazelEntryGeometry Berstein.HazelReachableShape19
open Berstein.HazelRootedShape19 Berstein.HazelPhysicalCut19
open Berstein.HazelBranch19 Berstein.HazelLocalSchedule19 Berstein.HazelChosenPath19
open Berstein.HazelLocalSelector19 Berstein.HazelLiveAtoms19
open Berstein.HazelProtectRecursive19 Berstein.HazelHybridSafe19 Berstein.HazelBankJoint19
open Berstein.HazelFullWitness19 Berstein.HazelProtectOne19
set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

def WalkWitness (actual : Nat) (w : List Nat) : Prop :=
  ∃ start last, start<42 ∧ walk start w=some last ∧ StateRel last actual

theorem extend_walk {i j : Nat} {w v : List Nat}
    (h : WalkWitness i w) (hl : legal i v j=true) : WalkWitness j (w++v) := by
  obtain ⟨a,b,ha,hw,hr⟩ := h
  have hb := walk_valid_state ha hw
  obtain ⟨c,hv,hc⟩ := physical_step hb hr hl
  exact ⟨a,c,ha,by simp [walk_append,hw,hv],hc⟩

def StateShape (i : Nat) (x : ℝ) : Prop :=
  ∃ w : List Nat, goodDigits w ∧ WalkWitness i w ∧ x=wordImage w.reverse 0

def relatedStates (i : Nat) : List Nat :=
  (List.range 42).filter fun j => decide (j=i ∨ sides[j]!.restrictTo=some i)

def prevStates (possible : List Nat) (d : Nat) : List Nat :=
  (List.range 42).filter fun j => (edge j d).any (fun k => k∈possible)

def stateNo (box : Bnd) : Nat → List Nat → List Nat → Bool
  | 0,p,possible => possible.isEmpty || disjoint box (boxImage p (0,1))
  | n+1,p,possible =>
    possible.isEmpty || disjoint box (boxImage p (0,1)) ||
      (disjoint box (boxImage p (0,0)) &&
        ([1,2,3] : List Nat).all (fun d => stateNo box n (p++[d]) (prevStates possible d)))

theorem state_no_prefix_sound {box : Bnd} {p w : List Nat} {x : ℝ}
    {start last : Nat} {possible : List Nat} (n : Nat)
    (hp : goodDigits p) (hw : goodDigits w) (hstart : start<42)
    (hwalk : walk start w.reverse=some last) (hmem : last∈possible)
    (hx : x=wordImage (p++w) 0) (hb : Encl box x) :
    stateNo box n p possible=true → False := by
  have hcover : Encl (boxImage p (0,1)) x := by
    rw [hx,wordImage_append]
    exact boxImage_sound p (by simpa [ExactTailChart.Encl] using finite_word_unit hw)
      (by norm_num) (fun d hd => by have H := hp d hd; omega)
  have hne : possible.isEmpty=false := by
    cases possible <;> simp_all
  induction n generalizing p w last possible with
  | zero =>
    intro hc
    simp only [stateNo,hne,Bool.false_or] at hc
    exact disjoint_sound hc hb hcover
  | succ n ih =>
    intro hc
    simp only [stateNo,hne,Bool.false_or,Bool.or_eq_true,Bool.and_eq_true] at hc
    rcases hc with h|⟨hzero,hall⟩
    · exact disjoint_sound h hb hcover
    · cases w with
      | nil =>
        have hh : Encl (boxImage p (0,0)) x := by
          rw [hx,List.append_nil]
          exact boxImage_sound p (by norm_num [ExactTailChart.Encl]) (by norm_num)
            (fun d hd => by have H := hp d hd; omega)
        exact disjoint_sound hzero hb hh
      | cons d ds =>
        have hd := hw d (by simp)
        have hs : goodDigits ds := fun k hk => hw k (by simp [hk])
        have hp' : goodDigits (p++[d]) := append_good hp (by intro k hk; simp at hk; subst k; exact hd)
        have hm : d∈([1,2,3] : List Nat) := by simp; omega
        have he : walk start (ds.reverse++[d])=some last := by simpa using hwalk
        rw [walk_append] at he
        cases hmid : walk start ds.reverse with
        | none => simp [hmid] at he
        | some mid =>
          have hm' : edge mid d=some last := by
            simpa [hmid,ExactTailChart.walk] using he
          have hmi : mid<42 := walk_valid_state hstart hmid
          have hprev : mid∈prevStates possible d := by simp [prevStates,hmi,hm',hmem]
          have hx' : x=wordImage ((p++[d])++ds) 0 := by simpa [List.append_assoc] using hx
          have hcov' : Encl (boxImage (p++[d]) (0,1)) x := by
            rw [hx',wordImage_append]
            exact boxImage_sound _ (by simpa [ExactTailChart.Encl] using finite_word_unit hs)
              (by norm_num) (fun k hk => by have H := hp' k hk; omega)
          have hne' : (prevStates possible d).isEmpty=false := by
            cases heq : prevStates possible d <;> simp_all
          exact ih hp' hs hmid hprev hx' hcov' hne' (List.all_eq_true.mp hall d hm)

theorem state_no_sound {i : Nat} {box : Bnd} {x : ℝ} {n : Nat}
    (h : stateNo box n [] (relatedStates i)=true) (hb : Encl box x)
    (hs : StateShape i x) : False := by
  obtain ⟨w,hw,⟨start,last,hstart,hwalk,hrel⟩,hx⟩ := hs
  have hl : last<42 := walk_valid_state hstart hwalk
  have hm : last∈relatedStates i := by
    simp [relatedStates,hl,StateRel] at *
    exact hrel
  exact state_no_prefix_sound (p:=[]) (w:=w.reverse) n (by simp [goodDigits])
    (fun d hd => hw d (by simpa using hd)) hstart (by simpa using hwalk) hm
    (by simpa using hx) hb h

def StatefulPair (rows : Rows) (s : Cell) : Prop :=
  ∃ w : PairWords, PairInv rows s.node w ∧ RootedWord w.left ∧ RootedWord w.right ∧
    WalkWitness (s.row rows).i w.left ∧ WalkWitness (s.row rows).j w.right

theorem stateful_rooted {rows : Rows} {s : Cell} (h : StatefulPair rows s) :
    RootedPair rows s := by
  obtain ⟨w,h,hl,hr,_,_⟩ := h
  exact ⟨w,h,hl,hr⟩

theorem stateful_shapes {rows : Rows} {s : Cell} (h : StatefulPair rows s) :
    StateShape (s.row rows).i s.node.a ∧ StateShape (s.row rows).j s.node.b := by
  obtain ⟨w,h,_,_,wl,wr⟩ := h
  obtain ⟨hl,hr,ha,hb,_,_⟩ := h
  exact ⟨⟨w.left,hl,wl,ha⟩,⟨w.right,hr,wr,hb⟩⟩

def StatefulReady (rows : Rows) (flags : Flags) (accepted : JobKey → Bool) (s : Cell) : Prop :=
  LiveReady flags accepted s ∧ StatefulPair rows s

noncomputable def stateful_selection {rows : Rows} {p : RankPack} {flags : Flags}
    {accepted : JobKey → Bool} {s : Cell} (hs : s.Valid rows p) (hr : StatefulPair rows s)
    (c : Selection rows p flags (Ready accepted) s) :
    Selection rows p flags (StatefulReady rows flags accepted) s := by
  have hp : StatefulPair rows c.dst := by
    obtain ⟨w,hw,hwl,hwr,hl,hr⟩ := hr
    obtain ⟨v,hv,_,he,_,_⟩ := chosen_physical_step hs.1 c.geometry hw
    obtain ⟨hlegL,hlegR⟩ := selection_legal c
    obtain ⟨hI,hJ⟩ := selection_child c
    refine ⟨v,hv,?_⟩
    rw [he,hI,hJ]
    by_cases hk : c.k<0
    · simp only [hk,if_true]
      exact ⟨rooted_append hwl,rooted_append hwr,extend_walk hl hlegL,extend_walk hr hlegR⟩
    · simp only [hk,if_false]
      exact ⟨rooted_append hwr,rooted_append hwl,extend_walk hr hlegR,extend_walk hl hlegL⟩
  let a := liveSelection c
  exact ⟨c.dst,⟨c.valid.1,⟨a.valid.2,hp⟩⟩,c.d,c.q,c.k,c.geometry,c.adopted,
    c.handBound,c.terminal,c.followBound,c.costBound,c.carries,c.landings⟩

def StatefulNormalCoverage (rows : Rows) (p : RankPack) (flags : Flags) (bank : Bank) : Prop :=
  ∀ (s : Cell), s.Valid rows p → LiveCell flags s → StatefulPair rows s →
    prune (s.row rows) s.rank s.duties=[] →
    FullHybridGood flags bank (s.row rows) (packMasks p) s.rank
      s.node.a s.node.b s.node.ratio s.node.x

theorem selector_of_stateful_coverage {rows : Rows} {p : RankPack} {flags : Flags}
    {bank : Bank} {grid : RankGrid} {accepted : JobKey → Bool}
    (hv : validRows rows=true) (hs : sizesCheck p=true) (hp : stepCheck p rows=true)
    (hg : GridSpec rows p grid) (hu : UniqueBank bank) (hb : BankReady bank grid accepted)
    (hne : JobNonempty accepted)
    (hn : StatefulNormalCoverage rows p flags bank)
    (hr : RecursiveCoverage rows p flags grid accepted) :
    Selector rows p flags (StatefulReady rows flags accepted) := by
  intro s h
  by_cases he : prune (s.row rows) s.rank s.duties=[]
  · obtain ⟨d⟩ := normal_successor hv hs hp hg hu hb h.1 he (hn s h.1 h.2.1.2 h.2.2 he)
    exact ⟨stateful_selection h.1 h.2.2 d⟩
  · obtain ⟨d⟩ := protected_successor hv hg hne (hr s h.1 h.2.1.1 he)
    exact ⟨stateful_selection h.1 h.2.2 d⟩

#print axioms state_no_sound
#print axioms selector_of_stateful_coverage
end Berstein.HazelStateShape19
