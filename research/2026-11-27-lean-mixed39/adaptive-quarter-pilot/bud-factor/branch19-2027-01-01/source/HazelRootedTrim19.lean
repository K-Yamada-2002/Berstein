import HazelRootedCover19

/-! A rooted cylinder envelope can tighten a parameter box as well as
discard it. Only the hull of possible physical source shapes is used;
ratio, target, rank, and all actual donor conditions remain unchanged. -/
namespace Berstein.HazelRootedTrim19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudCoverTree Berstein.AdaptiveWidthGeometry
open Berstein.HazelEntryGeometry Berstein.HazelRootedShape19
open Berstein.HazelBranch19 Berstein.HazelProtectOne19
open Berstein.HazelFullWitness19 Berstein.HazelMixedCover19 Berstein.HazelHybridSafe19
open Berstein.HazelRankPilot (RankMasks)
set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

def meet (a b : Bnd) : Option Bnd :=
  let l := max a.1 b.1
  let h := min a.2 b.2
  if l≤h then some (l,h) else none

def enclOpt (v : Option Bnd) (x : ℝ) : Prop :=
  ∃ b, v=some b ∧ Encl b x

theorem meet_encl {a b : Bnd} {x : ℝ} (ha : Encl a x) (hb : Encl b x) :
    enclOpt (meet a b) x := by
  have H : (max a.1 b.1:ℝ) ≤ min a.2 b.2 := by
    simp only [Rat.cast_max,Rat.cast_min]
    exact (max_le ha.1 hb.1).trans (le_min ha.2 hb.2)
  have h : max a.1 b.1≤min a.2 b.2 := by exact_mod_cast H
  refine ⟨(max a.1 b.1,min a.2 b.2),by simp [meet,h],?_⟩
  constructor
  · rw [Rat.cast_max]; exact max_le ha.1 hb.1
  · rw [Rat.cast_min]; exact le_min ha.2 hb.2

def joinHull (a b : Option Bnd) : Option Bnd :=
  match a,b with
  | none,b => b
  | a,none => a
  | some p,some q => some (min p.1 q.1,max p.2 q.2)

theorem join_left {a b : Option Bnd} {x : ℝ} (ha : enclOpt a x) :
    enclOpt (joinHull a b) x := by
  obtain ⟨p,rfl,hp⟩ := ha
  cases b with
  | none => exact ⟨p,rfl,hp⟩
  | some q =>
    refine ⟨(min p.1 q.1,max p.2 q.2),rfl,?_⟩
    constructor
    · rw [Rat.cast_min]; exact (min_le_left _ _).trans hp.1
    · rw [Rat.cast_max]; exact hp.2.trans (le_max_left _ _)

theorem join_right {a b : Option Bnd} {x : ℝ} (hb : enclOpt b x) :
    enclOpt (joinHull a b) x := by
  obtain ⟨q,rfl,hq⟩ := hb
  cases a with
  | none => exact ⟨q,rfl,hq⟩
  | some p =>
    refine ⟨(min p.1 q.1,max p.2 q.2),rfl,?_⟩
    constructor
    · rw [Rat.cast_min]; exact (min_le_right _ _).trans hq.1
    · rw [Rat.cast_max]; exact hq.2.trans (le_max_right _ _)

def hullList : List (Option Bnd) → Option Bnd
  | [] => none
  | a::r => joinHull a (hullList r)

theorem mem_hull {bs : List (Option Bnd)} {b : Option Bnd} {x : ℝ}
    (hb : b∈bs) (h : enclOpt b x) : enclOpt (hullList bs) x := by
  induction bs with
  | nil => simp at hb
  | cons u us ih =>
    rcases List.mem_cons.mp hb with rfl|hm
    · exact join_left h
    · exact join_right (ih hm)

def trimPrefix (box : Bnd) : Nat → List Nat → Option Bnd
  | 0,p => meet box (boxImage p (5/19,4/5))
  | n+1,p =>
    if disjoint box (boxImage p (5/19,4/5)) then none
    else hullList ([meet box (boxImage p (8/13,8/13)),
                    meet box (boxImage p (10/13,10/13))] ++
      ([1,2,3] : List Nat).map (fun d => trimPrefix box n (p++[d])))

theorem trim_prefix_sound {box : Bnd} {p w : List Nat} {x z : ℝ}
    (n : Nat) (hp : goodDigits p) (hw : goodDigits w)
    (hz : z=(8/13:ℝ) ∨ z=(10/13:ℝ))
    (hx : x=wordImage (p++w) z) (hb : Encl box x) :
    enclOpt (trimPrefix box n p) x := by
  have hzB : (5/19:ℝ)≤z ∧ z≤(4/5:ℝ) := by rcases hz with rfl|rfl <;> norm_num
  have hcover : Encl (boxImage p (5/19,4/5)) x := by
    rw [hx,wordImage_append]
    exact boxImage_sound p (by simpa [ExactTailChart.Encl] using rooted_value_bounds hw hzB)
      (by norm_num) (fun d hd => by have H := hp d hd; omega)
  induction n generalizing p w with
  | zero => exact meet_encl hb hcover
  | succ n ih =>
    have hNot : disjoint box (boxImage p (5/19,4/5)) ≠ true :=
      fun h => disjoint_sound h hb hcover
    unfold trimPrefix
    simp only [hNot,if_false]
    cases w with
    | nil =>
      rcases hz with rfl|rfl
      · have hseed : Encl (boxImage p (8/13,8/13)) x := by
          rw [hx,List.append_nil]
          apply boxImage_sound p _ (by norm_num) (fun d hd => by have H := hp d hd; omega)
          constructor <;> norm_num
        exact mem_hull (by simp) (meet_encl hb hseed)
      · have hseed : Encl (boxImage p (10/13,10/13)) x := by
          rw [hx,List.append_nil]
          apply boxImage_sound p _ (by norm_num) (fun d hd => by have H := hp d hd; omega)
          constructor <;> norm_num
        exact mem_hull (by simp) (meet_encl hb hseed)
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
      apply mem_hull (b:=trimPrefix box n (p++[d])) _ (ih hp' hs hx' hcov')
      exact List.mem_append_right _ (List.mem_map.mpr ⟨d,hm,rfl⟩)

theorem rooted_trim_sound {box : Bnd} {x : ℝ} {n : Nat}
    (hB : Encl box x) (hr : RootedShape x) :
    enclOpt (trimPrefix box n []) x := by
  obtain ⟨w,hw,he⟩ := hr
  rcases he with he|he
  · exact trim_prefix_sound n (by simp [goodDigits]) hw (Or.inl rfl) (by simpa using he) hB
  · exact trim_prefix_sound n (by simp [goodDigits]) hw (Or.inr rfl) (by simpa using he) hB

def trimBox (b : Box) (depth : Nat) : Option Box :=
  match trimPrefix b.left depth [],trimPrefix b.right depth [] with
  | some a,some c => some ⟨a,c,b.ratio⟩
  | _,_ => none

theorem trim_box_sound {b : Box} {a r c : ℝ} {depth : Nat}
    (hb : InBox b a c r) (ha : RootedShape a) (hc : RootedShape c) :
    ∃ b', trimBox b depth=some b' ∧ InBox b' a c r := by
  obtain ⟨u,hu,heu⟩ := rooted_trim_sound (n:=depth) hb.1 ha
  obtain ⟨v,hv,hev⟩ := rooted_trim_sound (n:=depth) hb.2.1 hc
  exact ⟨⟨u,v,b.ratio⟩,by simp [trimBox,hu,hv],⟨heu,hev,hb.2.2⟩⟩

def trimmedDonor (flags : Flags) (bank : Bank) (row : RowData) (masks : RankMasks)
    (level depth : Nat) (box : Box) (don : Donated MoveCert) : Bool :=
  match trimBox box depth with
  | none => true
  | some b => mixedDonor flags bank row masks level b don

theorem trimmed_donor_sound {flags : Flags} {bank : Bank} {row : RowData} {masks : RankMasks}
    {level depth : Nat} {box : Box} {don : Donated MoveCert} {a b r x : ℝ}
    (h : trimmedDonor flags bank row masks level depth box don=true)
    (hbox : InBox box a b r) (hx : Contains don.band x)
    (ha : Encl sides[row.i]!.shape a) (hb : Encl sides[row.j]!.shape b)
    (ra : RootedShape a) (rb : RootedShape b) :
    FullHybridGood flags bank row masks level a b r x := by
  obtain ⟨b',he,hb'⟩ := trim_box_sound (depth:=depth) hbox ra rb
  simp only [trimmedDonor,he] at h
  exact mixed_donor_sound h hb' hx ha hb

#print axioms rooted_trim_sound
#print axioms trimmed_donor_sound
end Berstein.HazelRootedTrim19
