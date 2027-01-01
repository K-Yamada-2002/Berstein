import HazelReachableShape19

/-! Actual histories start at one of the two fixed entrance arms;
canonical swaps preserve that fact. A finite recursive outer
enclosure includes the two exact terminal seeds at EVERY depth. -/
namespace Berstein.HazelRootedShape19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudCoverTree Berstein.AdaptiveWidthGeometry
open Berstein.HazelEntryGeometry Berstein.HazelReachableShape19
open Berstein.HazelBranch19 Berstein.HazelLocalSchedule19
open Berstein.HazelChosenPath19 Berstein.HazelLocalSelector19
open Berstein.HazelLiveAtoms19 Berstein.HazelDuties35
open Berstein.HazelFullWitness19 Berstein.HazelProtectOne19
open Berstein.HazelProtectRecursive19 Berstein.HazelHybridSafe19 Berstein.HazelBankJoint19
set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

def leftSeed : List Nat := [1,1,1,1,1,1]
def rightSeed : List Nat := [1,2,3,1]
def RootedWord (w : List Nat) : Prop :=
  (∃ tail, w=leftSeed++tail) ∨ (∃ tail, w=rightSeed++tail)

def RootedShape (x : ℝ) : Prop :=
  ∃ w : List Nat, goodDigits w ∧
    (x=wordImage w (8/13) ∨ x=wordImage w (10/13))

theorem rooted_value_bounds {w : List Nat} {x : ℝ} (hw : goodDigits w)
    (hx : (5/19:ℝ)≤x ∧ x≤(4/5:ℝ)) :
    (5/19:ℝ)≤wordImage w x ∧ wordImage w x≤(4/5:ℝ) := by
  induction w with
  | nil => exact hx
  | cons d ds ih =>
    have hd := hw d (by simp)
    have hs : goodDigits ds := fun k hk => hw k (by simp [hk])
    obtain ⟨h0,h1⟩ := ih hs
    have hD1 : (1:ℝ)≤d := by exact_mod_cast hd.1
    have hD3 : (d:ℝ)≤3 := by exact_mod_cast hd.2
    simp only [wordImage]
    have hp : 0 < (d:ℝ)+wordImage ds x := by linarith
    constructor
    · apply (le_div_iff₀ hp).mpr
      linarith
    · apply (div_le_iff₀ hp).mpr
      linarith

theorem left_seed_value : wordImage leftSeed.reverse 0 = (8/13:ℝ) := by
  norm_num [leftSeed,wordImage]
theorem right_seed_value : wordImage rightSeed.reverse 0 = (10/13:ℝ) := by
  norm_num [rightSeed,wordImage]

theorem rooted_shape_of_word {w : List Nat} (hw : goodDigits w) (hr : RootedWord w) :
    RootedShape (wordImage w.reverse 0) := by
  rcases hr with ⟨t,rfl⟩|⟨t,rfl⟩
  · refine ⟨t.reverse,?_,Or.inl ?_⟩
    · intro d hd; exact hw d (List.mem_append_right _ (by simpa using hd))
    · rw [List.reverse_append,wordImage_append,left_seed_value]
  · refine ⟨t.reverse,?_,Or.inr ?_⟩
    · intro d hd; exact hw d (List.mem_append_right _ (by simpa using hd))
    · rw [List.reverse_append,wordImage_append,right_seed_value]

theorem rooted_append {w v : List Nat} (h : RootedWord w) : RootedWord (w++v) := by
  rcases h with ⟨t,rfl⟩|⟨t,rfl⟩
  · exact Or.inl ⟨t++v,by simp [List.append_assoc]⟩
  · exact Or.inr ⟨t++v,by simp [List.append_assoc]⟩

def disjoint (a b : Bnd) : Bool :=
  decide (a.2 < b.1 ∨ b.2 < a.1)

theorem disjoint_sound {a b : Bnd} {x : ℝ}
    (h : disjoint a b=true) (ha : Encl a x) (hb : Encl b x) : False := by
  rcases of_decide_eq_true h with h|h
  · have H : (a.2:ℝ)<b.1 := by exact_mod_cast h
    exact (not_lt_of_ge (hb.1.trans ha.2)) H
  · have H : (b.2:ℝ)<a.1 := by exact_mod_cast h
    exact (not_lt_of_ge (ha.1.trans hb.2)) H

def noRooted (box : Bnd) : Nat → List Nat → Bool
  | 0,p => disjoint box (boxImage p (5/19,4/5))
  | n+1,p =>
    disjoint box (boxImage p (5/19,4/5)) ||
      (disjoint box (boxImage p (8/13,8/13)) &&
       disjoint box (boxImage p (10/13,10/13)) &&
       ([1,2,3] : List Nat).all (fun d => noRooted box n (p++[d])))

theorem no_rooted_prefix_sound {box : Bnd} {p w : List Nat} {x z : ℝ}
    (n : Nat) (hp : goodDigits p) (hw : goodDigits w)
    (hz : z=(8/13:ℝ) ∨ z=(10/13:ℝ))
    (hx : x=wordImage (p++w) z) (hb : Encl box x) :
    noRooted box n p=true → False := by
  have hzB : (5/19:ℝ)≤z ∧ z≤(4/5:ℝ) := by rcases hz with rfl|rfl <;> norm_num
  have hcover : Encl (boxImage p (5/19,4/5)) x := by
    rw [hx,wordImage_append]
    exact boxImage_sound p (by simpa [ExactTailChart.Encl] using rooted_value_bounds hw hzB) (by norm_num)
      (fun d hd => by have H := hp d hd; omega)
  induction n generalizing p w with
  | zero =>
    intro hc
    exact disjoint_sound hc hb hcover
  | succ n ih =>
    intro hc
    simp only [noRooted,Bool.or_eq_true,Bool.and_eq_true] at hc
    rcases hc with h|⟨⟨h1,h2⟩,hall⟩
    · exact disjoint_sound h hb hcover
    · cases w with
      | nil =>
        rcases hz with rfl|rfl
        · have hseed : Encl (boxImage p (8/13,8/13)) x := by
            rw [hx,List.append_nil]
            apply boxImage_sound p _ (by norm_num) (fun d hd => by have H := hp d hd; omega)
            constructor <;> norm_num
          exact disjoint_sound h1 hb hseed
        · have hseed : Encl (boxImage p (10/13,10/13)) x := by
            rw [hx,List.append_nil]
            apply boxImage_sound p _ (by norm_num) (fun d hd => by have H := hp d hd; omega)
            constructor <;> norm_num
          exact disjoint_sound h2 hb hseed
      | cons d ds =>
        have hd := hw d (by simp)
        have hs : goodDigits ds := fun k hk => hw k (by simp [hk])
        have hp' : goodDigits (p++[d]) := append_good hp (by intro k hk; simp at hk; subst k; exact hd)
        have hm : d∈([1,2,3] : List Nat) := by simp; omega
        have hx' : x=wordImage ((p++[d])++ds) z := by simpa [List.append_assoc] using hx
        have hcov' : Encl (boxImage (p++[d]) (5/19,4/5)) x := by
          rw [hx',wordImage_append]
          exact boxImage_sound _ (by simpa [ExactTailChart.Encl] using rooted_value_bounds hs hzB)
            (by norm_num) (fun k hk => by have H := hp' k hk; omega)
        exact ih hp' hs hx' hcov' (List.all_eq_true.mp hall d hm)

theorem no_rooted_sound {box : Bnd} {x : ℝ} {n : Nat}
    (h : noRooted box n []=true) (hB : Encl box x) (hr : RootedShape x) : False := by
  obtain ⟨w,hw,he⟩ := hr
  rcases he with he|he
  · exact no_rooted_prefix_sound n (by simp [goodDigits]) hw (Or.inl rfl) (by simpa using he) hB h
  · exact no_rooted_prefix_sound n (by simp [goodDigits]) hw (Or.inr rfl) (by simpa using he) hB h

def RootedPair (rows : Rows) (s : Cell) : Prop :=
  ∃ w : PairWords, PairInv rows s.node w ∧ RootedWord w.left ∧ RootedWord w.right

theorem rooted_pair_shapes {rows : Rows} {s : Cell} (h : RootedPair rows s) :
    RootedShape s.node.a ∧ RootedShape s.node.b := by
  obtain ⟨w,hi,hl,hr⟩ := h
  obtain ⟨hL,hR,ha,hb,_,_⟩ := hi
  rw [ha,hb]
  exact ⟨rooted_shape_of_word hL hl,rooted_shape_of_word hR hr⟩

def RootedReady (rows : Rows) (flags : Flags) (accepted : JobKey → Bool) (s : Cell) : Prop :=
  LiveReady flags accepted s ∧ RootedPair rows s

noncomputable def rooted_selection {rows : Rows} {p : RankPack} {flags : Flags}
    {accepted : JobKey → Bool} {s : Cell} (hs : s.Valid rows p) (hr : RootedPair rows s)
    (c : Selection rows p flags (Ready accepted) s) :
    Selection rows p flags (RootedReady rows flags accepted) s := by
  have hp : RootedPair rows c.dst := by
    obtain ⟨w,hw,hwl,hwr⟩ := hr
    obtain ⟨v,hv,_,he,_,_⟩ := chosen_physical_step hs.1 c.geometry hw
    refine ⟨v,hv,?_⟩
    rw [he]
    by_cases hk : c.k<0
    · simp only [hk,if_true]
      exact ⟨rooted_append hwl,rooted_append hwr⟩
    · simp only [hk,if_false]
      exact ⟨rooted_append hwr,rooted_append hwl⟩
  let a := liveSelection c
  exact ⟨c.dst,⟨c.valid.1,⟨a.valid.2,hp⟩⟩,c.d,c.q,c.k,c.geometry,c.adopted,
    c.handBound,c.terminal,c.followBound,c.costBound,c.carries,c.landings⟩

def RootedNormalCoverage (rows : Rows) (p : RankPack) (flags : Flags) (bank : Bank) : Prop :=
  ∀ (s : Cell), s.Valid rows p → LiveCell flags s → RootedPair rows s →
    prune (s.row rows) s.rank s.duties=[] →
    FullHybridGood flags bank (s.row rows) (packMasks p) s.rank
      s.node.a s.node.b s.node.ratio s.node.x

theorem selector_of_rooted_coverage {rows : Rows} {p : RankPack} {flags : Flags}
    {bank : Bank} {grid : RankGrid} {accepted : JobKey → Bool}
    (hv : validRows rows=true) (hs : sizesCheck p=true) (hp : stepCheck p rows=true)
    (hg : GridSpec rows p grid) (hu : UniqueBank bank) (hb : BankReady bank grid accepted)
    (hne : JobNonempty accepted)
    (hn : RootedNormalCoverage rows p flags bank)
    (hr : RecursiveCoverage rows p flags grid accepted) :
    Selector rows p flags (RootedReady rows flags accepted) := by
  intro s h
  by_cases he : prune (s.row rows) s.rank s.duties=[]
  · obtain ⟨d⟩ := normal_successor hv hs hp hg hu hb h.1 he (hn s h.1 h.2.1.2 h.2.2 he)
    exact ⟨rooted_selection h.1 h.2.2 d⟩
  · obtain ⟨d⟩ := protected_successor hv hg hne (hr s h.1 h.2.1.1 he)
    exact ⟨rooted_selection h.1 h.2.2 d⟩

#print axioms no_rooted_sound
#print axioms selector_of_rooted_coverage
end Berstein.HazelRootedShape19
