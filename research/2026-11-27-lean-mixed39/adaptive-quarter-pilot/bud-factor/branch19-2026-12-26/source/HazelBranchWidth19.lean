import HazelBranchProgress19
import HazelRankStartPhysical

/-! Necessary width-ratio condition for an active word whose start
falls strictly inside a move. The old per-axis geometry is reused,
but the suffix monitor is the new branch graph, not the old period. -/
namespace Berstein.HazelBranch19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveWidthGeometry
open Berstein.HazelRankPilot (Move ReachMove reachMoves reachData moveBounds geometryCheck
  move_geometry_sound lowerLanding lower_landing_le lower_landing_pos ratioFloor
  ratio_floor_pos geometry_shape_nonneg actual_width_le_one)
set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

abbrev WidthBounds := Nat → Nat → Nat → List Nat → Rat

def internalActive (m : Move) (k : Nat) : Option (Nat × List Nat) :=
  if 0<k && k<m.word.length && monitored m.dst then
    let suf := m.word.drop k
    (walk m.src (m.word.take k)).bind fun i =>
      if (scan i suf).2.isSome then some (i,suf) else none
  else none

def widthCheck (bounds : WidthBounds) : Bool :=
  reachData.all fun m =>
    (List.range m.move.word.length).all fun k =>
      match internalActive m.move k with
      | none => true
      | some (i,suf) =>
        (List.range 42).all fun b =>
          let low := lowerLanding b (8-m.move.word.length)
          if low≤1 then
            let upper := m.bounds.2/(ratioFloor*low)
            if ratioFloor≤upper then
              decide (upper ≤ bounds m.move.dst b i suf)
            else true
          else true

theorem internalActive_length {m : Move} {k i : Nat} {suf : List Nat}
    (h : internalActive m k = some (i,suf)) : k<m.word.length := by
  unfold internalActive at h
  split at h <;> rename_i H
  · simp only [Bool.and_eq_true,decide_eq_true_eq] at H
    exact H.1.2
  · contradiction

theorem width_check_sound {bounds : WidthBounds} (hc : widthCheck bounds = true)
    {m : Move} (hm : m∈reachMoves) {k i b : Nat} {suf : List Nat}
    (hmatch : internalActive m k=some (i,suf)) (hb : b<42)
    (hlo : lowerLanding b (8-m.word.length)≤1)
    (hfloor : ratioFloor≤(moveBounds m).2/(ratioFloor*lowerLanding b (8-m.word.length))) :
    (moveBounds m).2/(ratioFloor*lowerLanding b (8-m.word.length)) ≤
      bounds m.dst b i suf := by
  have hM : (⟨m,moveBounds m⟩ : ReachMove) ∈ reachData := List.mem_map.mpr ⟨m,hm,rfl⟩
  have H := List.all_eq_true.mp hc ⟨m,moveBounds m⟩ hM
  have H' := List.all_eq_true.mp H k (List.mem_range.mpr (internalActive_length hmatch))
  simp only [hmatch] at H'
  have H'' := List.all_eq_true.mp H' b (List.mem_range.mpr hb)
  simpa [hlo,hfloor] using H''

theorem focused_ratio_bound (hg : geometryCheck = true) {bounds : WidthBounds}
    (hc : widthCheck bounds = true)
    {m other : Move} (hm : m∈reachMoves) (ho : other∈reachMoves)
    (hsrc : other.src<42) (hdst : other.dst<42)
    (hleg : legal other.src other.word other.dst = true)
    (hlen : m.word.length+other.word.length≤8)
    {k i : Nat} {suf : List Nat} (hmatch : internalActive m k=some (i,suf))
    {a b r : ℝ} (ha : Encl sides[m.src]!.shape a) (hb : Encl sides[other.src]!.shape b)
    (hr : (ratioFloor:ℝ)≤r)
    (hactual : (ratioFloor:ℝ) ≤
      ((actualAxis m.src m.word m.dst a).2-(actualAxis m.src m.word m.dst a).1)/
      (r*((actualAxis other.src other.word other.dst b).2-(actualAxis other.src other.word other.dst b).1))) :
    let L := actualAxis m.src m.word m.dst a
    let R := actualAxis other.src other.word other.dst b
    (L.2-L.1)/(r*(R.2-R.1)) ≤ (bounds m.dst other.dst i suf:ℝ) := by
  let L := actualAxis m.src m.word m.dst a
  let R := actualAxis other.src other.word other.dst b
  have hfloor : (0:ℝ)<ratioFloor := by exact_mod_cast ratio_floor_pos
  have hd : 8-m.word.length≤8 := by omega
  obtain ⟨hLw,hLp⟩ := move_geometry_sound hg hm ha
  obtain ⟨hRw,hRp⟩ := move_geometry_sound hg ho hb
  have hmin := lower_landing_le ho hdst hd (by omega : other.word.length≤8-m.word.length)
  have hminpos := lower_landing_pos hg hdst hd
  have hmin' : (lowerLanding other.dst (8-m.word.length):ℝ) ≤ (moveBounds other).1 := by
    exact_mod_cast hmin
  have hminp : (0:ℝ)<lowerLanding other.dst (8-m.word.length) := by exact_mod_cast hminpos
  have hlowR := hmin'.trans hRw.1
  have hRpos := hminp.trans_le hlowR
  have hLpos : 0 < L.2-L.1 :=
    (show (0:ℝ)<(moveBounds m).1 by exact_mod_cast hLp).trans_le hLw.1
  have hR1 := actual_width_le_one hsrc hdst hleg (geometry_shape_nonneg hg ho hb)
  have hlo : lowerLanding other.dst (8-m.word.length) ≤ 1 := by exact_mod_cast hlowR.trans hR1
  have hden : 0<r*(R.2-R.1) := mul_pos (hfloor.trans_le hr) hRpos
  have hden0 : 0<(ratioFloor:ℝ)*lowerLanding other.dst (8-m.word.length) := mul_pos hfloor hminp
  have hdenle : (ratioFloor:ℝ)*lowerLanding other.dst (8-m.word.length) ≤ r*(R.2-R.1) :=
    mul_le_mul hr hlowR hminp.le (hfloor.trans_le hr).le
  have hUpos : 0 ≤ ((moveBounds m).2:ℝ) := hLpos.le.trans hLw.2
  have HU := (div_le_div_of_nonneg_right hLw.2 hden.le).trans
    (div_le_div_of_nonneg_left hUpos hden0 hdenle)
  have HUR : (L.2-L.1)/(r*(R.2-R.1)) ≤
      ((moveBounds m).2/(ratioFloor*lowerLanding other.dst (8-m.word.length)):Rat) := by
    push_cast
    exact HU
  have HF : ratioFloor ≤ (moveBounds m).2/(ratioFloor*lowerLanding other.dst (8-m.word.length)) := by
    exact_mod_cast hactual.trans HUR
  exact HUR.trans (by exact_mod_cast width_check_sound hc hm hmatch hdst hlo HF)

def longWidthCheck (bounds : WidthBounds) : Bool :=
  (List.range 34).all fun i =>
    (Berstein.HazelRankPilot.wordsExact 1 ++ Berstein.HazelRankPilot.wordsExact 2).all fun w =>
      match scan i w with
      | (_,none) => true
      | (_,some j) =>
        (j :: (sides[j]!.restrictTo.toList)).all fun t =>
          if monitored t then
            (List.range 42).all fun b => decide (1/ratioFloor ≤ bounds t b i w)
          else true

theorem long_ratio_bound {bounds : WidthBounds} (hc : longWidthCheck bounds=true)
    {i j t b : Nat} {w : List Nat} (hi : i<34)
    (hw : w ∈ Berstein.HazelRankPilot.wordsExact 1 ++ Berstein.HazelRankPilot.wordsExact 2)
    (hs : (scan i w).2=some j) (ht : t ∈ j :: sides[j]!.restrictTo.toList)
    (hmon : monitored t=true) (hb : b<42) {r : ℝ}
    (hr : r ≤ 1/(ratioFloor:ℝ)) : r ≤ (bounds t b i w:ℝ) := by
  have H := List.all_eq_true.mp (List.all_eq_true.mp hc i (List.mem_range.mpr hi)) w hw
  cases hsc : scan i w with
  | mk n x =>
    simp [hsc] at hs
    subst x
    simp only [hsc] at H
    have H' := List.all_eq_true.mp H t ht
    simp only [hmon,if_true] at H'
    have h := of_decide_eq_true (List.all_eq_true.mp H' b (List.mem_range.mpr hb))
    exact hr.trans (by exact_mod_cast h)

#print axioms width_check_sound
#print axioms focused_ratio_bound
#print axioms long_ratio_bound
end Berstein.HazelBranch19
