import HazelStateCover19

namespace Berstein.HazelStateTrim19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudCoverTree Berstein.AdaptiveWidthGeometry
open Berstein.HazelEntryGeometry Berstein.HazelReachableShape19
open Berstein.HazelRootedShape19 Berstein.HazelRootedTrim19
open Berstein.HazelStateShape19 Berstein.HazelPhysicalCut19
open Berstein.HazelBranch19 Berstein.HazelProtectOne19
open Berstein.HazelHybridSafe19 Berstein.HazelFullWitness19 Berstein.HazelMixedCover19
open Berstein.HazelRankPilot (RankMasks)
set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

def stateTrim (box : Bnd) : Nat → List Nat → List Nat → Option Bnd
  | 0,p,possible => if possible.isEmpty then none else meet box (boxImage p (0,1))
  | n+1,p,possible =>
    if possible.isEmpty || disjoint box (boxImage p (0,1)) then none
    else hullList (meet box (boxImage p (0,0)) ::
      ([1,2,3] : List Nat).map (fun d => stateTrim box n (p++[d]) (prevStates possible d)))

theorem state_trim_prefix_sound {box : Bnd} {p w : List Nat} {x : ℝ}
    {start last : Nat} {possible : List Nat} (n : Nat)
    (hp : goodDigits p) (hw : goodDigits w) (hstart : start<42)
    (hwalk : walk start w.reverse=some last) (hmem : last∈possible)
    (hx : x=wordImage (p++w) 0) (hb : Encl box x) :
    enclOpt (stateTrim box n p possible) x := by
  have hcover : Encl (boxImage p (0,1)) x := by
    rw [hx,wordImage_append]
    exact boxImage_sound p (by simpa [ExactTailChart.Encl] using finite_word_unit hw)
      (by norm_num) (fun d hd => by have H := hp d hd; omega)
  have hne : possible.isEmpty=false := by
    cases possible <;> simp_all
  induction n generalizing p w last possible with
  | zero => simpa only [stateTrim,hne,Bool.false_eq_true,if_false] using meet_encl hb hcover
  | succ n ih =>
    have hNot : disjoint box (boxImage p (0,1))≠true :=
      fun h => disjoint_sound h hb hcover
    simp only [stateTrim,hne,Bool.false_or,hNot,if_false]
    cases w with
    | nil =>
      have hh : Encl (boxImage p (0,0)) x := by
        rw [hx,List.append_nil]
        exact boxImage_sound p (by norm_num [ExactTailChart.Encl]) (by norm_num)
          (fun d hd => by have H := hp d hd; omega)
      exact mem_hull (by simp) (meet_encl hb hh)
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
        apply mem_hull (b:=stateTrim box n (p++[d]) (prevStates possible d))
        · apply List.mem_cons.mpr; exact Or.inr (List.mem_map.mpr ⟨d,hm,rfl⟩)
        · exact ih hp' hs hmid hprev hx' hcov' hne'

theorem state_trim_sound {i : Nat} {box : Bnd} {x : ℝ} {n : Nat}
    (hb : Encl box x) (hs : StateShape i x) :
    enclOpt (stateTrim box n [] (relatedStates i)) x := by
  obtain ⟨w,hw,⟨start,last,hstart,hwalk,hrel⟩,hx⟩ := hs
  have hl : last<42 := walk_valid_state hstart hwalk
  have hm : last∈relatedStates i := by
    simp [relatedStates,hl,StateRel] at *
    exact hrel
  exact state_trim_prefix_sound (p:=[]) (w:=w.reverse) n (by simp [goodDigits])
    (fun d hd => hw d (by simpa using hd)) hstart (by simpa using hwalk) hm
    (by simpa using hx) hb

def bothTrim (box : Bnd) (i depth : Nat) : Option Bnd :=
  match trimPrefix box depth [] with
  | none => none
  | some b => stateTrim b depth [] (relatedStates i)

theorem both_trim_sound {box : Bnd} {i depth : Nat} {x : ℝ}
    (h : Encl box x) (hr : RootedShape x) (hs : StateShape i x) :
    enclOpt (bothTrim box i depth) x := by
  obtain ⟨b,hb,he⟩ := rooted_trim_sound (n:=depth) h hr
  simp only [bothTrim,hb]
  exact state_trim_sound he hs

def stateTrimBox (row : RowData) (box : Box) (depth : Nat) : Option Box :=
  match bothTrim box.left row.i depth,bothTrim box.right row.j depth with
  | some a,some b => some ⟨a,b,box.ratio⟩
  | _,_ => none

theorem state_trim_box_sound {row : RowData} {box : Box} {a b r : ℝ} {depth : Nat}
    (h : InBox box a b r) (ra : RootedShape a) (rb : RootedShape b)
    (sa : StateShape row.i a) (sb : StateShape row.j b) :
    ∃ box', stateTrimBox row box depth=some box' ∧ InBox box' a b r := by
  obtain ⟨u,hu,heU⟩ := both_trim_sound (depth:=depth) h.1 ra sa
  obtain ⟨v,hv,heV⟩ := both_trim_sound (depth:=depth) h.2.1 rb sb
  exact ⟨⟨u,v,box.ratio⟩,by simp [stateTrimBox,hu,hv],⟨heU,heV,h.2.2⟩⟩

def stateTrimmedDonor (flags : Flags) (bank : Bank) (row : RowData) (masks : RankMasks)
    (level depth : Nat) (box : Box) (don : Donated MoveCert) : Bool :=
  match stateTrimBox row box depth with
  | none => true
  | some b => mixedDonor flags bank row masks level b don

theorem state_trimmed_donor_sound {flags : Flags} {bank : Bank} {row : RowData} {masks : RankMasks}
    {level depth : Nat} {box : Box} {don : Donated MoveCert} {a b r x : ℝ}
    (h : stateTrimmedDonor flags bank row masks level depth box don=true)
    (hbox : InBox box a b r) (hx : Contains don.band x)
    (ha : Encl sides[row.i]!.shape a) (hb : Encl sides[row.j]!.shape b)
    (ra : RootedShape a) (rb : RootedShape b) (sa : StateShape row.i a) (sb : StateShape row.j b) :
    FullHybridGood flags bank row masks level a b r x := by
  obtain ⟨b',he,hb'⟩ := state_trim_box_sound (depth:=depth) hbox ra rb sa sb
  simp only [stateTrimmedDonor,he] at h
  exact mixed_donor_sound h hb' hx ha hb

#print axioms state_trim_sound
#print axioms state_trimmed_donor_sound
end Berstein.HazelStateTrim19
