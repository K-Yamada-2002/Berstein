import HazelRankArm

/-! One half of the finite reach argument of 2026-12-23: bound
the continuation length in the final departure move using the same
actual ratio and rank as the physical path. The remaining entrance
reach and all-position guard are not claimed here. -/
namespace Berstein.HazelRankPilot
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudCoverTree Berstein.HazelPeriodPilot
open Berstein.AdaptiveBudPacket (EndBounds)

structure Move where
  src : Nat
  word : List Nat
  dst : Nat
  deriving DecidableEq

def wordsExact : Nat → List (List Nat)
  | 0 => [[]]
  | n+1 => [1,2,3].flatMap (fun d => (wordsExact n).map (List.cons d))

theorem wordsExact_complete {w : List Nat} (h : goodDigits w) :
    w ∈ wordsExact w.length := by
  induction w with
  | nil => simp [wordsExact]
  | cons d w ih =>
    have hd := h d (by simp)
    have hw : goodDigits w := fun k hk => h k (by simp [hk])
    have hd' : d ∈ ([1,2,3] : List Nat) := by
      simp
      omega
    exact List.mem_flatMap.mpr ⟨d,hd',List.mem_map.mpr ⟨w,ih hw,rfl⟩⟩

def allWords : List (List Nat) :=
  (List.range 9).flatMap wordsExact

def movesFrom (i : Nat) (w : List Nat) : List Move :=
  match walk i w with
  | none => []
  | some j =>
    ⟨i,w,j⟩ :: (match sides[j]!.restrictTo with
      | none => []
      | some k => [⟨i,w,k⟩])

def reachMoves : List Move :=
  (List.range 42).flatMap (fun i => allWords.flatMap (movesFrom i))

theorem reach_moves_complete {i j : Nat} {w : List Nat}
    (hi : i < 42) (hleg : legal i w j = true) (hlen : w.length ≤ 8) :
    ⟨i,w,j⟩ ∈ reachMoves := by
  unfold reachMoves allWords
  apply List.mem_flatMap.mpr
  refine ⟨i,List.mem_range.mpr hi,?_⟩
  apply List.mem_flatMap.mpr
  refine ⟨w,List.mem_flatMap.mpr ⟨w.length,List.mem_range.mpr (by omega),
    wordsExact_complete (legal_good_digits hleg)⟩,?_⟩
  unfold legal at hleg
  cases hw : walk i w with
  | none => simp [hw] at hleg
  | some k =>
    rw [hw] at hleg
    simp only [Bool.or_eq_true,beq_iff_eq] at hleg
    unfold movesFrom
    rw [hw]
    rcases hleg with rfl|h
    · simp
    · simp [h]

def moveBounds (m : Move) : Bnd :=
  (axisAt m.src m.word m.dst sides[m.src]!.shape).2.2

structure ReachMove where
  move : Move
  bounds : Bnd

def reachData : List ReachMove :=
  reachMoves.map (fun m => ⟨m,moveBounds m⟩)

def moveGeometryCheck (m : ReachMove) : Bool :=
  decide (m.move.src < 42 ∧ m.move.dst < 42 ∧
    0 ≤ sides[m.move.src]!.shape.1 ∧ 0 < m.bounds.1 ∧ m.bounds.1 ≤ m.bounds.2) &&
    legal m.move.src m.move.word m.move.dst && axisCheck m.move.src m.move.word m.move.dst

def geometryCheck : Bool := reachData.all moveGeometryCheck

def lowerFor (ms : List ReachMove) (d : Nat) : Rat :=
  ms.foldl (fun b m => if m.move.word.length ≤ d then min b m.bounds.1 else b) 2

def minima : Array Rat := (List.range 9).map (lowerFor reachData) |>.toArray

def lowerAt (d : Nat) : Rat := minima[d]!

theorem lowerFor_le_aux (ms : List ReachMove) (d : Nat) (initial : Rat) :
    ms.foldl (fun b m => if m.move.word.length ≤ d then min b m.bounds.1 else b) initial ≤ initial := by
  induction ms generalizing initial with
  | nil => simp
  | cons m ms ih =>
    simp only [List.foldl_cons]
    split
    · exact (ih _).trans (min_le_left _ _)
    · exact ih _

theorem lowerFor_le_member_aux {ms : List ReachMove} {d : Nat} {m : ReachMove}
    (hm : m ∈ ms) (hlen : m.move.word.length ≤ d) (initial : Rat) :
    ms.foldl (fun b m => if m.move.word.length ≤ d then min b m.bounds.1 else b) initial ≤ m.bounds.1 := by
  induction ms generalizing initial with
  | nil => simp at hm
  | cons a ms ih =>
    simp only [List.foldl_cons]
    rcases List.mem_cons.mp hm with rfl|hm
    · rw [if_pos hlen]
      exact (lowerFor_le_aux ms d _).trans (min_le_right _ _)
    · exact ih hm _

theorem lowerAt_le {m : Move} (hm : m ∈ reachMoves) {d : Nat}
    (hd : d ≤ 8) (hlen : m.word.length ≤ d) : lowerAt d ≤ (moveBounds m).1 := by
  have hd' : d < minima.size := by simp [minima]; omega
  unfold lowerAt
  rw [getElem!_pos minima d hd']
  have H : minima[d] = lowerFor reachData d := by simp [minima]
  rw [H]
  exact lowerFor_le_member_aux (m:=⟨m,moveBounds m⟩)
    (List.mem_map.mpr ⟨m,hm,rfl⟩) hlen 2

theorem move_geometry_sound (hg : geometryCheck = true)
    {m : Move} (hm : m ∈ reachMoves) {a : ℝ}
    (ha : Encl sides[m.src]!.shape a) :
    Encl (moveBounds m) ((actualAxis m.src m.word m.dst a).2-
      (actualAxis m.src m.word m.dst a).1) ∧
      0 < (moveBounds m).1 := by
  have h := List.all_eq_true.mp hg ⟨m,moveBounds m⟩ (List.mem_map.mpr ⟨m,hm,rfl⟩)
  simp only [moveGeometryCheck,Bool.and_eq_true,decide_eq_true_eq] at h
  obtain ⟨⟨⟨hi,hj,hshape,hl,hu⟩,hleg⟩,hax⟩ := h
  have hdigits := legal_good_digits hleg
  have H := axisAt_sound hi hj hleg hax hshape ha (fun d hd => (hdigits d hd).1)
  exact ⟨H.2,hl⟩

/-- Number of digits shared with the periodic continuation at this
move's initial phase. An empty restriction can have match length zero. -/
def commonPrefixLen : List Nat → List Nat → Nat
  | a::as,b::bs => if a=b then 1+commonPrefixLen as bs else 0
  | _,_ => 0

def exitMatch (m : Move) : Nat :=
  commonPrefixLen m.word (cycleWord (phase m.src) m.word.length)

def ratioFloor : Rat := cut (-419)

def exitLimit (i j : Nat) : Nat :=
  if (phase i = 1 && j = 1) || (phase i = 0 && j = 2) then j+1
  else if 3 ≤ j then j+1 else j+2

def exitMoveCheck (m : ReachMove) (lowers : Array Rat) : Bool :=
  if monitored m.move.src && !extremeFlag m.move.src m.move.word m.move.dst (low m.move.src) then
    (List.range 13).all fun l =>
      let j := l+1
      let depth := rankLengthCap j
      if m.move.word.length ≤ depth &&
          ratioFloor*ratioFloor*lowers[depth-m.move.word.length]! ≤ m.bounds.2 then
        decide (exitMatch m.move ≤ exitLimit m.move.src j)
      else true
  else true

def exitReachCheck : Bool := reachData.all (fun m => exitMoveCheck m minima)

/-- If an actual move has the same rank cap and satisfies the real
width-ratio feasibility inequality, the finite exit test bounds its
matching prefix. The opposing arm is included in that inequality. -/
theorem exit_reach_sound (hg : geometryCheck = true) (he : exitReachCheck = true)
    {m other : Move} (hm : m ∈ reachMoves) (ho : other ∈ reachMoves)
    {level : Nat} (hlevel : 0 < level) (h13 : level ≤ 13)
    (hlen : m.word.length+other.word.length ≤ rankLengthCap level)
    (hmon : monitored m.src = true)
    (hbreak : extremeFlag m.src m.word m.dst (low m.src) = false)
    {a b : ℝ} (ha : Encl sides[m.src]!.shape a) (hb : Encl sides[other.src]!.shape b)
    (hfeasible : (ratioFloor:ℝ)^2 *
        ((actualAxis other.src other.word other.dst b).2-
          (actualAxis other.src other.word other.dst b).1) ≤
        (actualAxis m.src m.word m.dst a).2-(actualAxis m.src m.word m.dst a).1) :
    exitMatch m ≤ exitLimit m.src level := by
  have hcap : rankLengthCap level ≤ 8 := min_le_left _ _
  have hd : rankLengthCap level-m.word.length ≤ 8 := by omega
  have hlow := lowerAt_le ho hd (by omega : other.word.length ≤ rankLengthCap level-m.word.length)
  obtain ⟨hmw,_⟩ := move_geometry_sound hg hm ha
  obtain ⟨how,_⟩ := move_geometry_sound hg ho hb
  have hlow' : (lowerAt (rankLengthCap level-m.word.length):ℝ) ≤ (moveBounds other).1 := by
    exact_mod_cast hlow
  have hforce : (ratioFloor:ℝ)^2 * (lowerAt (rankLengthCap level-m.word.length):ℝ) ≤
      (moveBounds m).2 :=
    (mul_le_mul_of_nonneg_left (hlow'.trans how.1) (sq_nonneg _)).trans (hfeasible.trans hmw.2)
  have hlim : ratioFloor*ratioFloor*lowerAt (rankLengthCap level-m.word.length) ≤ (moveBounds m).2 := by
    exact_mod_cast (show (ratioFloor:ℝ)*(ratioFloor:ℝ)*(lowerAt (rankLengthCap level-m.word.length):ℝ) ≤
      (moveBounds m).2 by simpa [pow_two] using hforce)
  have H := List.all_eq_true.mp he ⟨m,moveBounds m⟩ (List.mem_map.mpr ⟨m,hm,rfl⟩)
  simp only [exitMoveCheck,hmon,hbreak,Bool.not_false,Bool.and_self,if_true] at H
  have h := List.all_eq_true.mp H (level-1) (List.mem_range.mpr (by omega))
  have hstep : level-1+1 = level := by omega
  simp only [hstep] at h
  have hml : m.word.length ≤ rankLengthCap level := by omega
  change ratioFloor*ratioFloor*minima[rankLengthCap level-m.word.length]! ≤ (moveBounds m).2 at hlim
  simpa [hml,hlim] using h

#print axioms reach_moves_complete
#print axioms move_geometry_sound
#print axioms lowerAt_le
#print axioms exit_reach_sound
end Berstein.HazelRankPilot
