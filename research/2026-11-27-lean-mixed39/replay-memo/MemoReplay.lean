import SparseGrouped
import Std.Data.HashMap.Lemmas

namespace Berstein.MemoReplay
open Berstein.GraphCertificate Berstein.SparseGraph Berstein.SparseGrouped Berstein.Mixed39.Grouped
open HallRay.ContinuedFraction Berstein.GuardTree
set_option maxHeartbeats 900000

abbrev Req := Nat × ℚ × Nat × ℚ
abbrev Memo := Std.HashMap Req (Option QBounds)

def eval (s : Side) (k : Req) : Option QBounds := diffEnd s k.1 k.2.1 k.2.2.1 k.2.2.2
def Good (s : Side) (m : Memo) := ∀ k x, m[k]? = some x → x = eval s k

def fill (s : Side) (m : Memo) : List Req → Memo
  | [] => m
  | k::ks =>
    let next := if m.contains k then m else m.insert k (eval s k)
    fill s next ks

theorem fill_good (s : Side) (ks : List Req) (m : Memo) (ok : Good s m) :
    Good s (fill s m ks) := by
  induction ks generalizing m with
  | nil => exact ok
  | cons k ks ih =>
    unfold fill
    apply ih
    split
    · exact ok
    · intro q y h
      rw [Std.HashMap.getElem?_insert] at h
      by_cases he : k = q
      · subst q
        simpa using h.symm
      · simp only [beq_eq_false_iff_ne.mpr he] at h
        exact ok q y h

def init (s : Side) (ks : List Req) : Memo := fill s ∅ ks
theorem init_good (s : Side) (ks : List Req) : Good s (init s ks) := by
  apply fill_good
  intro k x h
  simp at h

def query (s : Side) (m : Memo) (k : Req) : Option QBounds :=
  match m[k]? with
  | some x => x
  | none => eval s k

theorem query_eq (s : Side) (m : Memo) (ok : Good s m) (k : Req) : query s m k = eval s k := by
  unfold query
  split
  · exact ok _ _ (by assumption)
  · rfl

def cachedCmp (l r : Side) (ml mr : Memo) (ratio : QBounds) (a b : Endpoint) : Bool :=
  match query l ml (b.left,b.proportion,a.left,a.proportion),
      query r mr (b.right,b.proportion,a.right,a.proportion) with
  | some x,some y => (QBounds.add x (QBounds.mul ratio y)).nonnegativeTest
  | _,_ => false

theorem cached_cmp_eq (l r : Side) (ml mr : Memo) (hl : Good l ml) (hr : Good r mr)
    (ratio : QBounds) : cachedCmp l r ml mr ratio = cmp l r ratio := by
  funext a b
  simp only [cachedCmp,query_eq _ _ hl,query_eq _ _ hr,eval]
  rfl

abbrev Comparison := Endpoint × Endpoint

def vertexReqs (I : Input) (v : Vertex) : List Comparison := [(vertexLower I v, vertexUpper I v)]

def edgeReqs (I : Input) (ks : Array ℚ) (v w : Vertex) (link : Nat) : List Comparison :=
  if link = 0 then [(vertexLower I v,vertexUpper I w),(vertexLower I w,vertexUpper I v)]
  else
    let p := parentEndpoint (ks[link-1]?.getD 0)
    [(vertexLower I v,p),(p,vertexUpper I v),(vertexLower I w,p),(p,vertexUpper I w)]

def tailReqs (I : Input) (ks : Array ℚ) (vs : Array Vertex) :
    List Nat → List Nat → List Comparison
  | [], _ => []
  | [i], _ => vertexReqs I (vs[i]?.getD default)
  | i::j::rest, z::zs =>
    let a := vs[i]?.getD default
    let b := vs[j]?.getD default
    vertexReqs I a ++ edgeReqs I ks a b z ++ tailReqs I ks vs (j::rest) zs
  | _, _ => []

def groupReqs (I : Input) (ks : Array ℚ) (vs : Array Vertex) (g : Group) : List Comparison :=
  match g.vertices with
  | [] => []
  | i::is =>
    let a := vs[i]?.getD default
    let b := vs[is.getLastD i]?.getD default
    let l := parentEndpoint (ks[a.leftKnot]?.getD 0)
    let r := parentEndpoint (ks[b.rightKnotEncoded-1]?.getD 0)
    [(vertexLower I a,l),(l,parentEndpoint g.hull.lo),
     (parentEndpoint g.hull.hi,r),(r,vertexUpper I b)] ++
      tailReqs I ks vs g.vertices g.links

def leftKey (p : Comparison) : Req := (p.2.left,p.2.proportion,p.1.left,p.1.proportion)
def rightKey (p : Comparison) : Req := (p.2.right,p.2.proportion,p.1.right,p.1.proportion)

def activeBins (I : Input) (alive : ByteArray) (g : Nat) : List Nat :=
  (List.range I.bins).filter (fun bin => (List.range I.types).any (adopted I alive g bin))

def checkCellWith (I : Input) (alive : ByteArray) (g : Nat) (ks : Array ℚ)
    (leq : Endpoint → Endpoint → Bool) (c : Cell) (groups : List Group) : Bool :=
  let selected := (List.range I.types).filter (adopted I alive g c.bin)
  c.vertices.toList.all (fun v => decide (v.band.lo ≤ v.band.hi)) &&
  (decide (c.bin < I.bins) && assignment selected groups &&
    c.vertices.toList.all (checkVertex I alive g c.bin) &&
    groups.all (checkGroup leq I ks c.vertices))

theorem checkCellWith_eq (I : Input) (alive : ByteArray) (g : Nat) (c : Cell) :
    checkCellWith I alive g (knots I) (cmp (L I g) (R I g) (box I c.bin)) c
      (packPaths I (knots I) c) = SparseGrouped.checkCell I alive g c := rfl

def plan (I : Input) (ks : Array ℚ) (cells : List Cell) : List (Cell × List Group) :=
  cells.map fun c => (c,packPaths I ks c)

def requests (I : Input) (ks : Array ℚ) (cells : List (Cell × List Group)) : List Comparison :=
  cells.flatMap (fun (c,gs) => gs.flatMap (groupReqs I ks c.vertices))

def checkGeometryCached (I : Input) (alive : ByteArray) (g : Nat) (cells : List Cell) : Bool :=
  let ks := knots I
  let grouped := plan I ks cells
  let reqs := requests I ks grouped
  let left := L I g
  let right := R I g
  let lm := init left (reqs.map leftKey)
  let rm := init right (reqs.map rightKey)
  decide (cells.map Cell.bin = activeBins I alive g) &&
    grouped.all (fun (c,gs) => checkCellWith I alive g ks (cachedCmp left right lm rm (box I c.bin)) c gs)

theorem checkGeometryCached_eq (I : Input) (alive : ByteArray) (g : Nat) (cells : List Cell) :
    checkGeometryCached I alive g cells = SparseGrouped.checkGeometry I alive g cells := by
  unfold checkGeometryCached SparseGrouped.checkGeometry
  dsimp only
  -- No completeness premise on the proposed cache keys: misses use
  -- the original comparison, hits were computed from the same side.
  simp only [plan,List.all_map,Function.comp_def,cached_cmp_eq _ _ _ _ (init_good _ _) (init_good _ _),
    checkCellWith_eq,activeBins]
  rfl

#print axioms checkGeometryCached_eq
end Berstein.MemoReplay
