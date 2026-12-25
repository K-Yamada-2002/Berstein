import HazelRankExitReach

/-! The finite starting-run reach bounds. A supplied table of
upper bounds must cover every legal pair of moves and initial
2313 match. The table is independently recomputable; its entries
are checked against the full outer geometry and the exact
first-rank row identities. -/
namespace Berstein.HazelRankPilot
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudCoverTree Berstein.HazelPeriodPilot

def afterTwo (i : Nat) : Bool :=
  (List.range 42).any (fun k => legal k [2] i)

def startMatch (m : Move) (z : Nat) : Bool :=
  monitored m.dst && decide (phase m.dst = z%4 ∧ 2 ≤ z ∧ z ≤ m.word.length+1) &&
    ((decide (z ≤ m.word.length) && (m.word.drop (m.word.length-z) == cycleWord 0 z)) ||
      (decide (z=m.word.length+1) && afterTwo m.src && (m.word == cycleWord 1 m.word.length)))

def lowerLandingFor (ms : List ReachMove) (b d : Nat) : Rat :=
  ms.foldl (fun low m => if m.move.dst=b && m.move.word.length≤d then min low m.bounds.1 else low) 2

/-- Filter by landing state once rather than rescan every move
for each of the nine length budgets. -/
def landingMinima : Array (Array Rat) :=
  ((List.range 42).map fun b =>
    let ms := reachData.filter (fun m => m.move.dst = b)
    ((List.range 9).map (lowerLandingFor ms b)).toArray).toArray

theorem lower_landing_filter_aux (ms : List ReachMove) (b d : Nat) (lo : Rat) :
    (ms.filter (fun m => m.move.dst = b)).foldl
      (fun low m => if m.move.dst=b && m.move.word.length≤d then min low m.bounds.1 else low) lo =
    ms.foldl
      (fun low m => if m.move.dst=b && m.move.word.length≤d then min low m.bounds.1 else low) lo := by
  induction ms generalizing lo with
  | nil => rfl
  | cons m ms ih =>
    by_cases h : m.move.dst=b
    · simp only [List.filter_cons,h,decide_true,if_true,List.foldl_cons,Bool.true_and]
      exact ih _
    · simp only [List.filter_cons,h,decide_false,if_false,List.foldl_cons,Bool.false_and]
      exact ih _

theorem lower_landing_filter (ms : List ReachMove) (b d : Nat) :
    lowerLandingFor (ms.filter (fun m => m.move.dst=b)) b d = lowerLandingFor ms b d :=
  lower_landing_filter_aux ms b d 2

def lowerLanding (b d : Nat) : Rat := (landingMinima[b]!)[d]!

theorem lowerLanding_aux (ms : List ReachMove) (b d : Nat) (initial : Rat) :
    ms.foldl (fun low m => if m.move.dst=b && m.move.word.length≤d then min low m.bounds.1 else low) initial ≤ initial := by
  induction ms generalizing initial with
  | nil => simp
  | cons m ms ih =>
    simp only [List.foldl_cons]
    split
    · exact (ih _).trans (min_le_left _ _)
    · exact ih _

theorem lowerLanding_mem_aux {ms : List ReachMove} {b d : Nat} {m : ReachMove}
    (hm : m ∈ ms) (hb : m.move.dst=b) (hlen : m.move.word.length≤d) (initial : Rat) :
    ms.foldl (fun low m => if m.move.dst=b && m.move.word.length≤d then min low m.bounds.1 else low) initial ≤ m.bounds.1 := by
  induction ms generalizing initial with
  | nil => simp at hm
  | cons a ms ih =>
    simp only [List.foldl_cons]
    rcases List.mem_cons.mp hm with rfl|hm
    · have H : m.move.dst=b ∧ m.move.word.length≤d := ⟨hb,hlen⟩
      simp only [hb,hlen,decide_true,Bool.and_self,if_true]
      exact (lowerLanding_aux ms b d _).trans (min_le_right _ _)
    · exact ih hm _

theorem lower_landing_eq {b d : Nat} (hb : b<42) (hd : d≤8) :
    lowerLanding b d = lowerLandingFor reachData b d := by
  have hb' : b < landingMinima.size := by simpa [landingMinima] using hb
  unfold lowerLanding
  rw [getElem!_pos landingMinima b hb']
  have H : landingMinima[b] =
      ((List.range 9).map (lowerLandingFor (reachData.filter (fun m => m.move.dst=b)) b)).toArray := by
    simp [landingMinima]
  rw [H]
  have hd' : d < ((List.range 9).map (lowerLandingFor (reachData.filter (fun m => m.move.dst=b)) b)).toArray.size := by simp; omega
  rw [getElem!_pos ((List.range 9).map (lowerLandingFor (reachData.filter (fun m => m.move.dst=b)) b)).toArray d hd']
  simp [lower_landing_filter]

theorem lower_landing_le {m : Move} (hm : m ∈ reachMoves) (hb : m.dst<42)
    {d : Nat} (hd : d≤8) (hlen : m.word.length≤d) :
    lowerLanding m.dst d ≤ (moveBounds m).1 := by
  rw [lower_landing_eq hb hd]
  exact lowerLanding_mem_aux (m:=⟨m,moveBounds m⟩)
    (List.mem_map.mpr ⟨m,hm,rfl⟩) rfl hlen 2

theorem lower_landing_pos_aux {ms : List ReachMove}
    (h : ∀ m ∈ ms, 0 < m.bounds.1) (b d : Nat) {initial : Rat} (hi : 0 < initial) :
    0 < ms.foldl (fun low m => if m.move.dst=b && m.move.word.length≤d then min low m.bounds.1 else low) initial := by
  induction ms generalizing initial with
  | nil => exact hi
  | cons a ms ih =>
    simp only [List.foldl_cons]
    have htail : ∀ m ∈ ms, 0<m.bounds.1 := fun m hm => h m (List.mem_cons_of_mem _ hm)
    split
    · exact ih htail (lt_min hi (h a (by simp)))
    · exact ih htail hi

theorem lower_landing_pos (hg : geometryCheck = true) {b d : Nat} (hb : b<42) (hd : d≤8) :
    0<lowerLanding b d := by
  rw [lower_landing_eq hb hd]
  apply lower_landing_pos_aux (b:=b) (d:=d) (initial:=2) _ (by norm_num)
  intro m hm
  have H := List.all_eq_true.mp hg m hm
  simp only [moveGeometryCheck,Bool.and_eq_true,decide_eq_true_eq] at H
  exact H.1.1.2.2.2.1

def startIndex (t b z : Nat) : Nat := (t*42+b)*10+z

def startUpper (bounds : Array Rat) (t b z : Nat) : Rat := bounds[startIndex t b z]!

def derivedStartUpper : Array Rat := Id.run do
  let mut bounds := Array.replicate (42*42*10) (0:Rat)
  for m in reachData do
    for z in List.range 10 do
      if startMatch m.move z then
        for b in List.range 42 do
          let low := lowerLanding b (8-m.move.word.length)
          if low≤1 then
            let i := startIndex m.move.dst b z
            bounds := bounds.modify i (fun h => max h (m.bounds.2/(ratioFloor*low)))
  return bounds

def startUpperCheck (bounds : Array Rat) : Bool :=
  reachData.all fun m => (List.range 10).all fun z =>
    if startMatch m.move z then
      (List.range 42).all fun b =>
        let low := lowerLanding b (8-m.move.word.length)
        if low≤1 then
          decide (m.bounds.2/(ratioFloor*low) ≤ startUpper bounds m.move.dst b z)
        else true
    else true

def globalStartCheck (bounds : Array Rat) : Bool :=
  (List.range 42).all fun t => (List.range 42).all fun b =>
    (List.range 10).all fun z =>
      if ratioFloor ≤ startUpper bounds t b z then decide (z≤7) else true

def startLimit (level : Nat) : Nat :=
  if level=13 then 4 else if level=12 then 6 else 7

def rowStartCheck (bounds : Array Rat) (rows : Rows) (level id : Nat) : Bool :=
  let row := canonicalRow rows id
  let k : Int := (id%419:Int)-419
  (List.range 10).all fun z =>
    if 1/cut (k+1) ≤ startUpper bounds row.i row.j z ||
        cut k ≤ startUpper bounds row.j row.i z then decide (z≤startLimit level) else true

def rankStartCheck (bounds : Array Rat) (p : RankPack) (rows : Rows) : Bool :=
  (List.range 13).all fun l =>
    let level := l+1
    if 8≤level then
      (List.range rowCount).all fun id =>
        if (packFirst p level)[id]?.getD [] |>.isEmpty then true
        else rowStartCheck bounds rows level id
    else true

theorem start_upper_sound {bounds : Array Rat} (hcheck : startUpperCheck bounds = true)
    {m : Move} (hm : m ∈ reachMoves) {z b : Nat} (hz : z<10) (hb : b<42)
    (hmatch : startMatch m z = true) (hlo : lowerLanding b (8-m.word.length) ≤ 1) :
    (moveBounds m).2/(ratioFloor*lowerLanding b (8-m.word.length)) ≤
      startUpper bounds m.dst b z := by
  have H := List.all_eq_true.mp hcheck ⟨m,moveBounds m⟩ (List.mem_map.mpr ⟨m,hm,rfl⟩)
  have H' := List.all_eq_true.mp H z (List.mem_range.mpr hz)
  simp only [hmatch,if_true] at H'
  have H'' := List.all_eq_true.mp H' b (List.mem_range.mpr hb)
  simpa [hlo] using H''

theorem global_start_sound {bounds : Array Rat} (h : globalStartCheck bounds = true)
    {t b z : Nat} (ht : t<42) (hb : b<42) (hz : z<10)
    (hc : ratioFloor ≤ startUpper bounds t b z) : z ≤ 7 := by
  have H := List.all_eq_true.mp
    (List.all_eq_true.mp (List.all_eq_true.mp h t (List.mem_range.mpr ht)) b (List.mem_range.mpr hb))
    z (List.mem_range.mpr hz)
  simpa [hc] using H

theorem row_start_left_sound {bounds : Array Rat} {rows : Rows} {level id z : Nat}
    (hx : rowStartCheck bounds rows level id = true) (hz : z<10)
    (hl : 1/cut ((id%419:Int)-419+1) ≤
      startUpper bounds (canonicalRow rows id).i (canonicalRow rows id).j z) :
    z ≤ startLimit level := by
  have H := List.all_eq_true.mp hx z (List.mem_range.mpr hz)
  simp only [one_div] at hl
  simpa [one_div,hl] using H

theorem row_start_right_sound {bounds : Array Rat} {rows : Rows} {level id z : Nat}
    (hx : rowStartCheck bounds rows level id = true) (hz : z<10)
    (hr : cut ((id%419:Int)-419) ≤
      startUpper bounds (canonicalRow rows id).j (canonicalRow rows id).i z) :
    z ≤ startLimit level := by
  have H := List.all_eq_true.mp hx z (List.mem_range.mpr hz)
  simpa [hr] using H

theorem rank_start_at {bounds : Array Rat} {p : RankPack} {rows : Rows}
    (h : rankStartCheck bounds p rows = true)
    {level id : Nat} (hl : 8≤level) (hu : level≤13) (hi : id<rowCount)
    (he : ((packFirst p level)[id]?.getD []).isEmpty = false) :
    rowStartCheck bounds rows level id = true := by
  have H := List.all_eq_true.mp h (level-1) (List.mem_range.mpr (by omega))
  have h' : level-1+1=level := by omega
  simp only [h',hl,if_true] at H
  have H' := List.all_eq_true.mp H id (List.mem_range.mpr hi)
  simpa [he] using H'

#print axioms lower_landing_le
#print axioms lower_landing_pos
#print axioms start_upper_sound
#print axioms global_start_sound
#print axioms row_start_left_sound
#print axioms row_start_right_sound
#print axioms rank_start_at
end Berstein.HazelRankPilot
