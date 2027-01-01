import HazelMixedCover19

/-! Physical shape parameters are finite ternary continued fractions,
rather than arbitrary real values inside the coarse chart boxes.
A finite cylinder envelope includes both terminal finite words and
all longer words. No density or reachability is assumed. -/
namespace Berstein.HazelReachableShape19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudCoverTree Berstein.AdaptiveWidthGeometry
open Berstein.HazelEntryGeometry
set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

def ShapeReach (x : ℝ) : Prop :=
  ∃ w : List Nat, goodDigits w ∧ x=wordImage w 0

theorem finite_word_unit {w : List Nat} (h : goodDigits w) :
    0≤wordImage w 0 ∧ wordImage w 0≤1 := by
  induction w with
  | nil => simp [wordImage]
  | cons d w ih =>
    have hd := h d (by simp)
    have hw : goodDigits w := fun k hk => h k (by simp [hk])
    obtain ⟨h0,h1⟩ := ih hw
    have hD : (1:ℝ)≤d := by exact_mod_cast hd.1
    simp only [wordImage]
    constructor
    · positivity
    · apply (div_le_iff₀ (by linarith : 0 < (d:ℝ)+wordImage w 0)).mpr
      linarith

theorem finite_nonempty_lower {d : Nat} {w : List Nat} (h : goodDigits (d::w)) :
    (1/4:ℝ)≤wordImage (d::w) 0 := by
  have hd := h d (by simp)
  have hw : goodDigits w := fun k hk => h k (by simp [hk])
  have hW := finite_word_unit hw
  have hD1 : (1:ℝ)≤d := by exact_mod_cast hd.1
  have hD3 : (d:ℝ)≤3 := by exact_mod_cast hd.2
  simp only [wordImage]
  apply (le_div_iff₀ (by linarith : 0 < (d:ℝ)+wordImage w 0)).mpr
  linarith

def shapeCover : Nat → List Bnd
  | 0 => [(0,0),(1/4,1)]
  | n+1 => (0,0)::([1,2,3] : List Nat).flatMap fun d =>
      (shapeCover n).map (boxImage [d])

/-- Unlike a Cantor-set approximation that keeps only infinite
extensions, this finite envelope also includes all finite terminal
values, including zero. -/
theorem cover_boxes_pos (n : Nat) :
    ∀ z∈shapeCover n, 0≤z.1 ∧ z.1≤z.2 := by
  induction n with
  | zero =>
    intro z hz
    simp [shapeCover] at hz
    rcases hz with rfl|rfl <;> norm_num
  | succ n ih =>
    intro z hz
    simp only [shapeCover,List.mem_cons,List.mem_flatMap] at hz
    rcases hz with rfl|⟨d,hd,hm⟩
    · norm_num
    · obtain ⟨q,hq,rfl⟩ := List.mem_map.mp hm
      have h := ih q hq
      have hd1 : 1≤d := by simp at hd; omega
      have hd2 : (1:Rat)≤d := by exact_mod_cast hd1
      simp only [boxImage]
      constructor
      · exact div_nonneg (by norm_num) (by linarith [h.1,h.2])
      · apply div_le_div_of_nonneg_left (by norm_num)
        · linarith
        · linarith

theorem finite_word_shape_cover (n : Nat) {w : List Nat} (hw : goodDigits w) :
    ∃ z∈shapeCover n, Encl z (wordImage w 0) := by
  induction n generalizing w with
  | zero =>
    cases w with
    | nil => exact ⟨(0,0),by simp [shapeCover],by simp [Encl,AdaptiveBudPacket.Encl,wordImage]⟩
    | cons d ds =>
      refine ⟨(1/4,1),by simp [shapeCover],?_⟩
      exact ⟨by simpa using finite_nonempty_lower hw,by simpa using (finite_word_unit hw).2⟩
  | succ n ih =>
    cases w with
    | nil => exact ⟨(0,0),by simp [shapeCover],by simp [Encl,AdaptiveBudPacket.Encl,wordImage]⟩
    | cons d ds =>
      have hd := hw d (by simp)
      have hs : goodDigits ds := fun k hk => hw k (by simp [hk])
      obtain ⟨z,hz,he⟩ := ih hs
      refine ⟨boxImage [d] z,?_ ,?_⟩
      · apply List.mem_cons.mpr
        right
        apply List.mem_flatMap.mpr
        exact ⟨d,by simp; omega,List.mem_map.mpr ⟨z,hz,rfl⟩⟩
      · have hdigit : ∀ k∈[d], 0<k := by simp; omega
        have H := boxImage_sound [d] he (cover_boxes_pos n z hz).1 hdigit
        simpa [wordImage,Encl,AdaptiveBudPacket.Encl,ExactTailChart.Encl] using H

def shapeHoleCheck (n : Nat) (lo hi : Rat) : Bool :=
  (shapeCover n).all fun z => decide (z.2≤lo ∨ hi≤z.1)

theorem shape_hole_sound {x : ℝ} {n : Nat} {lo hi : Rat}
    (h : ShapeReach x) (hc : shapeHoleCheck n lo hi=true) :
    x≤lo ∨ (hi:ℝ)≤x := by
  obtain ⟨w,hw,rfl⟩ := h
  obtain ⟨z,hz,he⟩ := finite_word_shape_cover n hw
  have H := of_decide_eq_true (List.all_eq_true.mp hc z hz)
  rcases H with hh|hh
  · left; exact he.2.trans (by exact_mod_cast hh)
  · right; exact (by exact_mod_cast hh : (hi:ℝ)≤z.1).trans he.1

theorem hole_2122_checked : shapeHoleCheck 4 (7/19) (31/84)=true := by decide +kernel

theorem hole_2122_unreachable {x : ℝ} (hx : ShapeReach x) :
    x≤(7/19:ℝ) ∨ (31/84:ℝ)≤x := by
  simpa only [Rat.cast_div,Rat.cast_ofNat] using shape_hole_sound hx hole_2122_checked

theorem pair_inv_shapes {rows : Array (List (Nat×Nat))} {n : Node} {w : PairWords}
    (h : PairInv rows n w) : ShapeReach n.a ∧ ShapeReach n.b := by
  obtain ⟨hl,hr,ha,hb,_,_⟩ := h
  exact ⟨⟨w.left.reverse,fun d hd => hl d (by simpa using hd),ha⟩,
    ⟨w.right.reverse,fun d hd => hr d (by simpa using hd),hb⟩⟩

#print axioms hole_2122_unreachable
#print axioms pair_inv_shapes
end Berstein.HazelReachableShape19
