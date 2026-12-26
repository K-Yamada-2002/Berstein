import HazelBranchWidth19
import HazelLocalArrival35
import HazelBranchMarks

/-! Necessary height tests at the first landing after a marked-word
start. Both coordinates are enclosed by the old exact chart geometry;
the full remainder of the marked word is used on the indicated arm
and each admissible four-digit continuation on the other. -/
namespace Berstein.HazelFlagHeight19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveWidthGeometry Berstein.HazelLocalArrival35
open Berstein.AdaptiveBudPacket (EndBounds)
open Berstein.HazelMarkedWords35 (marks)
set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

def coordinateBox (i : Nat) (w : List Nat) (j : Nat) : Bnd :=
  let a := axisAt i w j sides[i]!.shape
  (a.1.1.1,a.2.1.2.2)

theorem coordinateBox_sound {i j : Nat} {w : List Nat} {a x : ℝ}
    (hi : i<42) (hj : j<42) (hl : legal i w j=true) (hc : axisCheck i w j=true)
    (h0 : 0≤sides[i]!.shape.1) (hs : Encl sides[i]!.shape a)
    (hx : (actualAxis i w j a).1≤x ∧ x≤(actualAxis i w j a).2) :
    Encl (coordinateBox i w j) x := by
  obtain ⟨h,_⟩ := axisAt_sound hi hj hl hc h0 hs (legal_digits hl)
  exact ⟨h.1.trans hx.1,hx.2.trans h.2.2.2⟩

def reflectBox (x : Bnd) : Bnd := (1-x.2,1-x.1)
theorem reflectBox_sound {x : Bnd} {a : ℝ} (h : Encl x a) : Encl (reflectBox x) (1-a) := by
  change (x.1:ℝ) ≤ a ∧ a ≤ (x.2:ℝ) at h
  change (((1-x.2:Rat):ℝ)≤1-a) ∧ (1-a≤((1-x.1:Rat):ℝ))
  push_cast
  constructor <;> linarith [h.1,h.2]

def mixBox (x y : Bnd) (r₀ r₁ : Rat) : Bnd :=
  (min (Berstein.AdaptiveBudPacket.mix x.1 y.1 r₀) (Berstein.AdaptiveBudPacket.mix x.1 y.1 r₁),
   max (Berstein.AdaptiveBudPacket.mix x.2 y.2 r₀) (Berstein.AdaptiveBudPacket.mix x.2 y.2 r₁))

theorem mixBox_sound {x y : Bnd} {a b r : ℝ} {r₀ r₁ : Rat}
    (ha : Encl x a) (hb : Encl y b)
    (hr₀ : 0≤r₀) (hr : (r₀:ℝ)≤r ∧ r≤(r₁:ℝ)) :
    Encl (mixBox x y r₀ r₁) (Berstein.AdaptiveWidth.mix a b r) := by
  have h0 : (0:ℝ)≤r₀ := by exact_mod_cast hr₀
  have hpos : 0≤r := h0.trans hr.1
  have L := (ratio_edges (x:=(x.1:ℝ)) (y:=(y.1:ℝ)) h0 hr.1 hr.2).1
  have U := (ratio_edges (x:=(x.2:ℝ)) (y:=(y.2:ℝ)) h0 hr.1 hr.2).2
  have L' := L.trans (Berstein.AdaptiveWidth.mix_le_mix ha.1 hb.1 hpos)
  have U' := (Berstein.AdaptiveWidth.mix_le_mix ha.2 hb.2 hpos).trans U
  unfold Encl mixBox
  constructor
  · simpa [Berstein.AdaptiveWidth.mix,Berstein.AdaptiveBudPacket.mix,Rat.cast_min] using L'
  · simpa [Berstein.AdaptiveWidth.mix,Berstein.AdaptiveBudPacket.mix,Rat.cast_max] using U'

def atomIntersects (q : Bnd) (z : Nat) : Bool :=
  decide (q.1 ≤ ((z+1:Nat):Rat)/208 ∧ (z:Rat)/208 ≤ q.2)

theorem atom_intersects_sound {q : Bnd} {z : Nat} {v : ℝ}
    (hq : Encl q v) (hz : (z/208:ℝ)≤v ∧ v≤((z+1:Nat):ℝ)/208) :
    atomIntersects q z = true := by
  apply decide_eq_true
  constructor
  · apply (Rat.cast_le (K:=ℝ)).mp
    push_cast
    simpa [Nat.cast_add,Nat.cast_one] using hq.1.trans hz.2
  · apply (Rat.cast_le (K:=ℝ)).mp
    push_cast
    exact hz.1.trans hq.2

/-- This is the finite language of all ordinary four-digit continuations.
It is a necessary condition on the other arm, not an assumption of a
single chosen continuation. -/
def otherBounds (i : Nat) : List Bnd :=
  (Berstein.HazelRankPilot.wordsExact 4).filterMap
    (fun w => (walk i w).map fun j => coordinateBox i w j)

theorem other_member {i j : Nat} {w : List Nat} (hl : walk i w=some j)
    (hlen : w.length=4) (hd : goodDigits w) :
    coordinateBox i w j ∈ otherBounds i := by
  apply List.mem_filterMap.mpr
  have hw := Berstein.HazelRankPilot.wordsExact_complete hd
  rw [hlen] at hw
  exact ⟨w,hw,by simp [hl]⟩

def orientedProjection (side flip : Bool) (known other : Bnd) (r₀ r₁ : Rat) : Bnd :=
  if side then mixBox other (if flip then reflectBox known else known) r₀ r₁
  else mixBox known (if flip then reflectBox other else other) r₀ r₁

theorem oriented_sound {side flip : Bool} {known other : Bnd} {r₀ r₁ : Rat}
    {a b r : ℝ} (ha : Encl known a) (hb : Encl other b)
    (hr₀ : 0≤r₀) (hr : (r₀:ℝ)≤r ∧ r≤(r₁:ℝ)) :
    Encl (orientedProjection side flip known other r₀ r₁)
       (if side then Berstein.AdaptiveWidth.mix b (if flip then 1-a else a) r
        else Berstein.AdaptiveWidth.mix a (if flip then 1-b else b) r) := by
  cases side <;> cases flip <;> simp only [orientedProjection,if_true,if_false]
  · exact mixBox_sound ha hb hr₀ hr
  · exact mixBox_sound ha (reflectBox_sound hb) hr₀ hr
  · exact mixBox_sound hb ha hr₀ hr
  · exact mixBox_sound hb (reflectBox_sound ha) hr₀ hr

def heightPossible (side flip : Bool) (known : Bnd) (other : Nat)
    (r₀ r₁ : Rat) (z : Nat) : Bool :=
  (otherBounds other).any fun v => atomIntersects (orientedProjection side flip known v r₀ r₁) z

theorem height_possible_sound {side flip : Bool} {known : Bnd} {other : Nat}
    {o : Bnd} {r₀ r₁ : Rat} {z : Nat}
    {a b r v : ℝ} (ho : o ∈ otherBounds other)
    (ha : Encl known a) (hb : Encl o b) (hr₀ : 0≤r₀)
    (hr : (r₀:ℝ)≤r ∧ r≤(r₁:ℝ))
    (hv : v = if side then Berstein.AdaptiveWidth.mix b (if flip then 1-a else a) r
        else Berstein.AdaptiveWidth.mix a (if flip then 1-b else b) r)
    (hz : (z/208:ℝ)≤v ∧ v≤((z+1:Nat):ℝ)/208) :
    heightPossible side flip known other r₀ r₁ z=true := by
  have H := oriented_sound ha hb hr₀ hr (side:=side) (flip:=flip)
  rw [← hv] at H
  exact List.any_eq_true.mpr ⟨o,ho,atom_intersects_sound H hz⟩

#print axioms coordinateBox_sound
#print axioms mixBox_sound
#print axioms height_possible_sound
end Berstein.HazelFlagHeight19
