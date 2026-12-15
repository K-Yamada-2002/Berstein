import AdaptiveChart

namespace Berstein.AdaptiveQuarter

set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

structure ShapeLabel where
  context : List Nat
  odd : Bool
  recent : List Nat
  deriving DecidableEq, Repr

def chartLabels : List ShapeLabel := [
  ⟨[1], false, [1,1]⟩,
  ⟨[1], true, [1,1]⟩,
  ⟨[1,2], false, [1,2]⟩,
  ⟨[1,2], true, [1,2]⟩,
  ⟨[1,2,1], false, [2,1]⟩,
  ⟨[1,2,1], true, [2,1]⟩,
  ⟨[1,2,1,3], false, [1,3]⟩,
  ⟨[1,2,1,3], true, [1,3]⟩,
  ⟨[1,2,1,3,1], false, [3,1]⟩,
  ⟨[1,2,1,3,1], true, [3,1]⟩,
  ⟨[1,2,1,3,1,1], false, [1,1]⟩,
  ⟨[1,2,1,3,1,1], true, [1,1]⟩,
  ⟨[1,2,1,3,1,1,1], false, [1,1]⟩,
  ⟨[1,2,1,3,1,1,1], true, [1,1]⟩,
  ⟨[1,3], false, [1,3]⟩,
  ⟨[1,3], true, [1,3]⟩,
  ⟨[1,3,1], false, [3,1]⟩,
  ⟨[1,3,1], true, [3,1]⟩,
  ⟨[2], false, [2,2]⟩,
  ⟨[2], false, [3,2]⟩,
  ⟨[2], true, [2,2]⟩,
  ⟨[2], true, [3,2]⟩,
  ⟨[2,1], false, [2,1]⟩,
  ⟨[2,1], true, [2,1]⟩,
  ⟨[2,1,1], false, [1,1]⟩,
  ⟨[2,1,1], true, [1,1]⟩,
  ⟨[2,1,1,1], false, [1,1]⟩,
  ⟨[2,1,1,1], true, [1,1]⟩,
  ⟨[2,1,1,1,3], false, [1,3]⟩,
  ⟨[2,1,1,1,3], true, [1,3]⟩,
  ⟨[2,1,1,1,3,1], false, [3,1]⟩,
  ⟨[2,1,1,1,3,1], true, [3,1]⟩,
  ⟨[2,1,1,1,3,1,2], false, [1,2]⟩,
  ⟨[2,1,1,1,3,1,2], true, [1,2]⟩,
  ⟨[2,1,3], false, [1,3]⟩,
  ⟨[2,1,3], true, [1,3]⟩,
  ⟨[2,1,3,1], false, [3,1]⟩,
  ⟨[2,1,3,1], true, [3,1]⟩,
  ⟨[3], false, [2,3]⟩,
  ⟨[3], false, [3,3]⟩,
  ⟨[3], true, [2,3]⟩,
  ⟨[3], true, [3,3]⟩,
  ⟨[3,1], false, [3,1]⟩,
  ⟨[3,1], true, [3,1]⟩,
  ⟨[3,1,1], false, [1,1]⟩,
  ⟨[3,1,1], true, [1,1]⟩,
  ⟨[3,1,1,1], false, [1,1]⟩,
  ⟨[3,1,1,1], true, [1,1]⟩,
  ⟨[3,1,1,1,3], false, [1,3]⟩,
  ⟨[3,1,1,1,3], true, [1,3]⟩,
  ⟨[3,1,1,1,3,1], false, [3,1]⟩,
  ⟨[3,1,1,1,3,1], true, [3,1]⟩,
  ⟨[3,1,1,1,3,1,2], false, [1,2]⟩,
  ⟨[3,1,1,1,3,1,2], true, [1,2]⟩,
  ⟨[3,1,3], false, [1,3]⟩,
  ⟨[3,1,3], true, [1,3]⟩
]

def chartBans : List (List Nat) :=
  [[1,3,1,3], [3,1,3,1], [2,1,3,1,2], [3,1,1,1,3,1,2,1], [1,2,1,3,1,1,1,3], [2,1,1,1,3,1,2,1], [1,2,1,3,1,1,1,2]]

def wordSuffix (p w : List Nat) : Bool := decide (w.drop (w.length - p.length) = p)

def nextContext (w : List Nat) : List Nat :=
  let ps := chartBans.flatMap (fun b => (List.range b.length).map (fun i => b.take i))
  (ps.filter (fun b => wordSuffix b w)).foldl
    (fun best p => if best.length < p.length then p else best) []

def symbolicStep (s : ShapeLabel) (d : Nat) : Option ShapeLabel :=
  let w := s.context ++ [d]
  let ds := s.recent ++ [d]
  if chartBans.any (fun b => wordSuffix b w) then none else
    some ⟨nextContext w, !s.odd, ds.drop 1⟩

def EdgeBinding (e : ShapeEdge) : Bool :=
  match chartLabels[e.src]?, chartLabels[e.dst]? with
  | some s, some t => decide (symbolicStep s e.digit = some t)
  | _, _ => false

theorem chart_edges_labelled : shapeEdges.all EdgeBinding = true := by
  decide +kernel

theorem chart_edge_labelled {e : ShapeEdge} (he : e ∈ shapeEdges) :
    EdgeBinding e = true := (List.all_eq_true.mp chart_edges_labelled) e he

/-- Check also the other direction, i.e. there is no omitted transition
    whose source and target labels are both in the supplied chart. -/
def chartCompleteAt (i : Nat) : Bool :=
  match chartLabels[i]? with
  | none => false
  | some s => [1, 2, 3].all fun d =>
    match symbolicStep s d with
    | none => true
    | some t => (List.range chartLabels.length).all fun j =>
      if chartLabels[j]? == some t then shapeEdges.contains ⟨i, d, j⟩ else true

theorem chart_edges_complete :
    (List.range chartLabels.length).all chartCompleteAt = true := by
  decide +kernel

theorem genuine_root : chartLabels[0]? = some ⟨[1], false, [1, 1]⟩ := by
  decide +kernel

#print axioms chart_edges_labelled
#print axioms chart_edges_complete

end Berstein.AdaptiveQuarter
