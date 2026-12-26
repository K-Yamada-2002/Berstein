import HazelFlagHeight19

namespace Berstein.HazelFlagCensus19
open Berstein.HazelFlagHeight19 Berstein.HazelMarkedWords35
open Berstein.HazelBranch19 Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

structure CutCandidate where
  origin : Nat
  word : List Nat
  s : Nat
  landing : Nat
  last : Nat
  deriving DecidableEq, Repr

def cutCandidates : List CutCandidate :=
  marks.flatMap fun (i,w) =>
    (List.range 7).flatMap fun s =>
      match walk i (w.take s),walk i w,(w.drop s).head? with
      | some k,some j,some d =>
        ((k :: sides[k]!.restrictTo.toList).filter (fun t => active t d)).map
          (fun t => ⟨i,w,s,t,j⟩)
      | _,_,_ => []

theorem cut_candidate_complete {i s k j d t : Nat} {w : List Nat}
    (hm : (i,w)∈marks) (hs : s≤6)
    (hk : walk i (w.take s)=some k) (hj : walk i w=some j)
    (hd : (w.drop s).head?=some d)
    (ht : t∈k::sides[k]!.restrictTo.toList) (ha : active t d=true) :
    (⟨i,w,s,t,j⟩ : CutCandidate) ∈ cutCandidates := by
  unfold cutCandidates
  apply List.mem_flatMap.mpr
  refine ⟨(i,w),hm,?_⟩
  apply List.mem_flatMap.mpr
  refine ⟨s,List.mem_range.mpr (by omega),?_⟩
  simp only [hk,hj,hd]
  exact List.mem_map.mpr ⟨t,List.mem_filter.mpr ⟨ht,ha⟩,rfl⟩

def CutCandidate.remain (c : CutCandidate) := c.word.drop c.s
def CutCandidate.rankTest (c : CutCandidate) := c.remain.length

def ratioPossible (bounds : WidthBounds) (c : CutCandidate)
    (other : Nat) (side : Bool) (k : Int) : Bool :=
  c.s=0 ||
  decide ((if side then cut k else 1/cut (k+1)) ≤ bounds c.landing other c.origin (c.word.take c.s))

def candidateHeight (c : CutCandidate) (other : Nat) (side flip : Bool) (k : Int) (z : Nat) : Bool :=
  heightPossible side flip (coordinateBox c.landing c.remain c.last) other (cut k) (cut (k+1)) z

/-- The two necessary tests use the same canonical orientation and
rank-residual atom. A zero-prefix cut has no incoming-width restriction. -/
theorem required_tests {bounds : WidthBounds} {c : CutCandidate} {other : Nat}
    {side flip : Bool} {k : Int} {z : Nat} {a b r v : ℝ} {o : Bnd}
    (hwidth : c.s=0 ∨ (if side then cut k else 1/cut (k+1)) ≤
      bounds c.landing other c.origin (c.word.take c.s))
    (ho : o∈otherBounds other)
    (ha : Berstein.AdaptiveBudPacket.Encl (coordinateBox c.landing c.remain c.last) a)
    (hb : Berstein.AdaptiveBudPacket.Encl o b)
    (hr₀ : 0≤cut k) (hr : (cut k:ℝ)≤r ∧ r≤(cut (k+1):ℝ))
    (hv : v = if side then Berstein.AdaptiveWidth.mix b (if flip then 1-a else a) r
      else Berstein.AdaptiveWidth.mix a (if flip then 1-b else b) r)
    (hz : (z/208:ℝ)≤v ∧ v≤((z+1:Nat):ℝ)/208) :
    ratioPossible bounds c other side k=true ∧ candidateHeight c other side flip k z=true := by
  constructor
  · simpa [ratioPossible,Bool.or_eq_true] using hwidth
  · exact height_possible_sound ho ha hb hr₀ hr hv hz

#print axioms cut_candidate_complete
#print axioms required_tests
end Berstein.HazelFlagCensus19
