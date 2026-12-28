import HazelActualHeightTest19

/-! The height half of the first-cut census necessity is now attached
to the actual local-selector orbit. Its target atom, ratio, shapes,
parity, and both CF suffixes are the same as those of the chosen
physical path. The incoming-width test is separate. -/
namespace Berstein.HazelChosenHeight19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveWidthGeometry Berstein.AdaptiveBudCoverTree
open Berstein.HazelBranch19 Berstein.HazelDuties35 Berstein.HazelProtectOne19
open Berstein.HazelPairChunkChain19 Berstein.HazelScheduledDuties19
open Berstein.HazelScheduledPhysical19 Berstein.HazelScheduledStream19
open Berstein.HazelScheduledGeometry19 Berstein.HazelRealizedCoordinate19
open Berstein.HazelFlagCensus19 Berstein.HazelActualHeightTest19
open HallRay.ContinuedFraction
set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

theorem chosen_height_test {rows : Rows} {flags : Flags}
    {P : ScheduledPath flags} {seq : Nat → Node} {w : Nat → PairWords}
    {certs : Array (CoverTree TraceDonor)}
    (hc : checkAll rows certs=true) (hs : ∀ n, Admissible rows (seq n))
    (hw : ∀ n, PairInv rows (seq n) (w n))
    (hp : ∀ n, PairRel rows (seq n) (seq (n+1)) (w n) (w (n+1)))
    (ha : SameAppend P w) (hrow : ∀ n, P.row n=canonicalRow rows (seq n).id)
    (hgeom : flagGeometryCheck=true) (n m : Nat) (side : Bool)
    {c : CutCandidate} (hm : c∈cutCandidates)
    (hsource : c.landing=source (P.row n) side)
    (hpre : c.remain <+: HazelScheduledDuties19.finiteTail P n m side)
    (hwalk : walk c.landing c.remain=some c.last)
    (hz : (P.atom n:ℝ)/208≤(seq n).x ∧ (seq n).x≤((P.atom n+1:Nat):ℝ)/208) :
    candidateHeight c (source (P.row n) (!side)) side (P.row n).sign
      ((seq n).id%419-419 : Int) (P.atom n)=true := by
  let hg (k : Nat) : goodDigits (w k).left ∧ goodDigits (w k).right := ⟨(hw k).1,(hw k).2.1⟩
  let hl := (Berstein.HazelPath35.path_growth hs hp hw).1
  let hr := (Berstein.HazelPath35.path_growth hs hp hw).2
  let gl := growingAt ha hg hl hr n false
  let gr := growingAt ha hg hl hr n true
  let row := canonicalRow rows (seq n).id
  let k : Int := ((seq n).id%419:Int)-419
  have hI := (canonical_states (rows:=rows) (hs n).1).1
  have hJ := (canonical_states (rows:=rows) (hs n).1).2
  have hL := tail_exact_hull ha hg hl hr n false
  have hR := tail_exact_hull ha hg hl hr n true
  rw [hrow n] at hL hR
  change exactLo row.i≤value 0 gl.stream ∧ value 0 gl.stream≤exactHi row.i at hL
  change exactLo row.j≤value 0 gr.stream ∧ value 0 gr.stream≤exactHi row.j at hR
  have hsum := actual_cut_sum hc hs hw hp ha n
  have hsum' : 3+wordImage (w n).left (value 0 gl.stream)+wordImage (w n).right (value 0 gr.stream)
      = physicalHeight rows (seq n) (w n) := hsum
  have hcoord := coordinate_from_sum (hs n) (hw n) hL hR hsum'
  have hshape := (hs n).2.1
  have hratio : (cut k:ℝ)≤(seq n).ratio ∧ (seq n).ratio≤(cut (k+1):ℝ) := hshape.2.2
  have hkp : -419≤k ∧ k≤419 := by dsimp [k]; omega
  have hcut := (cut_positive hkp).le
  have hlegal (side : Bool) (m : Nat) :
      ∃ j, walk (source row side) (HazelScheduledDuties19.finiteTail P n m side)=some j := by
    change ∃ j, walk (source (canonicalRow rows (seq n).id) side) (HazelScheduledDuties19.finiteTail P n m side)=some j
    rw [← hrow n]
    exact (pair_chain_arm (finite_chain P n m) side).hasWalk
  have hZ : (P.atom n:ℝ)/208≤(seq n).x ∧ (seq n).x≤((P.atom n+1:Nat):ℝ)/208 := hz
  rw [hrow n] at hsource ⊢
  cases side
  · have E : c.landing=row.i := hsource
    change candidateHeight c row.j false row.sign k (P.atom n)=true
    have hpre' : c.remain <+: gl.words m := hpre
    have hleg : ∀ m, ∃ j, walk c.landing (gl.words m)=some j := by
      intro m; rw [E]; exact hlegal false m
    have hoth : ∀ m, ∃ j, walk row.j (gr.words m)=some j := hlegal true
    have hA : Encl sides[c.landing]!.shape (seq n).a := by rw [E]; exact hshape.1
    have hB : Encl sides[row.j]!.shape (seq n).b := hshape.2.1
    have hV : (seq n).x = Berstein.AdaptiveWidth.mix
      (coord (exactLo c.landing) (exactHi c.landing) (seq n).a (value 0 gl.stream))
      (if row.sign then 1-coord (exactLo row.j) (exactHi row.j) (seq n).b (value 0 gr.stream)
        else coord (exactLo row.j) (exactHi row.j) (seq n).b (value 0 gr.stream))
      (seq n).ratio := by rw [E]; exact hcoord
    exact height_from_actual_tails hgeom hm hJ hpre' hwalk hleg hoth hA hB hcut hratio
      (by simpa using hV) hZ
  · have E : c.landing=row.j := hsource
    change candidateHeight c row.i true row.sign k (P.atom n)=true
    have hpre' : c.remain <+: gr.words m := hpre
    have hleg : ∀ m, ∃ j, walk c.landing (gr.words m)=some j := by
      intro m; rw [E]; exact hlegal true m
    have hoth : ∀ m, ∃ j, walk row.i (gl.words m)=some j := hlegal false
    have hA : Encl sides[c.landing]!.shape (seq n).b := by rw [E]; exact hshape.2.1
    have hB : Encl sides[row.i]!.shape (seq n).a := hshape.1
    have hV : (seq n).x = Berstein.AdaptiveWidth.mix
      (coord (exactLo row.i) (exactHi row.i) (seq n).a (value 0 gl.stream))
      (if row.sign then 1-coord (exactLo c.landing) (exactHi c.landing) (seq n).b (value 0 gr.stream)
        else coord (exactLo c.landing) (exactHi c.landing) (seq n).b (value 0 gr.stream))
      (seq n).ratio := by rw [E]; exact hcoord
    exact height_from_actual_tails hgeom hm hI hpre' hwalk hleg hoth hA hB hcut hratio
      (by simpa using hV) hZ

#print axioms chosen_height_test
end Berstein.HazelChosenHeight19
