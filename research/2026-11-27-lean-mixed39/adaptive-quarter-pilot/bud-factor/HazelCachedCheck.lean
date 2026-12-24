import HazelTraceCheck
import Std.Data.HashMap

/-! The cached checker has the same Boolean result as the original pure
checker. Cache entries carry a proof of their actual axis value, erased
at runtime; a key equality is rechecked on lookup. No assumption on the
hash map's contents, and no external arithmetic, enters soundness. -/
namespace Berstein.AdaptiveHazelTraceCheck
open Berstein.AdaptiveHazelPacket Berstein.AdaptiveBudCoverTree

abbrev AxisValue := Seg × Seg × Bnd

structure AxisKey where
  parent : Nat
  word : List Nat
  child : Nat
  shape : Bnd
  deriving DecidableEq, BEq, Hashable

def AxisKey.eval (k : AxisKey) : AxisValue :=
  axisAt k.parent k.word k.child k.shape

structure CachedAxis where
  key : AxisKey
  val : AxisValue
  correct : val = key.eval

abbrev AxisCache := Std.HashMap AxisKey CachedAxis

def cacheGet (c : AxisCache) (k : AxisKey) : {v : AxisValue // v = k.eval} × AxisCache :=
  match c[k]? with
  | some e =>
    if h : e.key = k then
      (⟨e.val, e.correct.trans (congrArg AxisKey.eval h)⟩,c)
    else
      let v := k.eval
      (⟨v,rfl⟩,c.insert k ⟨k,v,rfl⟩)
  | none =>
    let v := k.eval
    (⟨v,rfl⟩,c.insert k ⟨k,v,rfl⟩)

def checkDonorWith (row : RowData) (box : Box) (don : Donated TraceDonor)
    (p q : AxisValue) : Bool :=
  let d := don.certificate
  let (x0,x1,w) := p
  let (y0,y1,t) := q
  let z0 := if row.sign then reflect y1 else y0
  let z1 := if row.sign then reflect y0 else y1
  let lo := box.ratio.1*t.1/w.2
  let hi := box.ratio.2*t.2/w.1
  let a := knot x1 d.band.1 true
  let b := knot z1 d.band.1 true
  let c := knot x0 d.band.2 false
  let e := knot z0 d.band.2 false
  row.i < 42 && row.j < 42 && d.i < 42 && d.j < 42 &&
  legal row.i d.left d.i && legal row.j d.right d.j &&
  axisCheck row.i d.left d.i && axisCheck row.j d.right d.j &&
  0 ≤ box.left.1 && box.left.1 ≤ box.left.2 &&
  0 ≤ box.right.1 && box.right.1 ≤ box.right.2 &&
  0 ≤ box.ratio.1 && box.ratio.1 ≤ box.ratio.2 &&
  decide (0 < d.left.length+d.right.length ∨ d.i ≠ row.i ∨ d.j ≠ row.j) &&
  d.left.length+d.right.length ≤ 8 &&
  0 ≤ d.band.1 && d.band.1 < d.band.2 && d.band.2 ≤ 208 &&
  0 < w.1 && w.1 ≤ w.2 && 0 < t.1 && t.1 ≤ t.2 &&
  -419 ≤ d.first && d.first ≤ d.last && d.last < 419 &&
  cut d.first ≤ lo && hi ≤ cut (d.last+1) &&
  (List.range (d.last-d.first+1).toNat).all (fun k => tableCheck row d (d.first+k)) &&
  mix a b box.ratio.1 ≤ don.band.1 && mix a b box.ratio.2 ≤ don.band.1 &&
  don.band.2 ≤ mix c e box.ratio.1 && don.band.2 ≤ mix c e box.ratio.2 &&
  don.band.1 < don.band.2


theorem checkDonorWith_eq (row : RowData) (box : Box) (d : Donated TraceDonor) :
    checkDonorWith row box d
      (axisAt row.i d.certificate.left d.certificate.i box.left)
      (axisAt row.j d.certificate.right d.certificate.j box.right) = checkDonor row box d := rfl

def checkCachedDonor (row : RowData) (box : Box) (d : Donated TraceDonor) (c : AxisCache) :
    Bool × AxisCache :=
  let cache := if c.size ≥ 500000 then ({} : AxisCache) else c
  let (p,c1) := cacheGet cache ⟨row.i,d.certificate.left,d.certificate.i,box.left⟩
  let (q,c2) := cacheGet c1 ⟨row.j,d.certificate.right,d.certificate.j,box.right⟩
  (checkDonorWith row box d p.val q.val,c2)

theorem checkCachedDonor_eq (row : RowData) (box : Box) (d : Donated TraceDonor) (c : AxisCache) :
    (checkCachedDonor row box d c).1 = checkDonor row box d := by
  unfold checkCachedDonor
  dsimp only
  split
  all_goals
    rw [(cacheGet _ _).1.property,(cacheGet _ _).1.property]
    rfl

def checkCachedList (row : RowData) (b : Box) : List (Donated TraceDonor) → AxisCache → Bool × AxisCache
  | [], c => (true,c)
  | d::ds, c =>
    let (ok,c1) := checkCachedDonor row b d c
    if ok then checkCachedList row b ds c1 else (false,c1)

theorem checkCachedList_eq (row : RowData) (b : Box) (ds : List (Donated TraceDonor)) (c : AxisCache) :
    (checkCachedList row b ds c).1 = ds.all (checkDonor row b) := by
  induction ds generalizing c with
  | nil => rfl
  | cons d ds ih =>
    simp only [checkCachedList,List.all_cons]
    split <;> rename_i h
    · rw [ih,← checkCachedDonor_eq row b d c,h]
      simp
    · rw [← checkCachedDonor_eq row b d c]
      simp [h]

def checkCachedTree (row : RowData) (b : Box) (need : List Band) :
    CoverTree TraceDonor → AxisCache → Bool × AxisCache
  | .leaf ds,c =>
    let (ok,c1) := checkCachedList row b ds c
    (ok && (residual need (ds.map Donated.band)).isEmpty,c1)
  | .split ds ax k l r,c =>
    let rem := residual need (ds.map Donated.band)
    let kids := splitBox b ax k
    let (ok,c1) := checkCachedList row b ds c
    let (left,c2) := checkCachedTree row kids.1 rem l c1
    let (right,c3) := checkCachedTree row kids.2 rem r c2
    (ok && left && right,c3)

theorem checkCachedTree_eq (row : RowData) (b : Box) (need : List Band)
    (tree : CoverTree TraceDonor) (c : AxisCache) :
    (checkCachedTree row b need tree c).1 =
      Berstein.AdaptiveBudCoverTree.check (checkDonor row) b need tree := by
  induction tree generalizing b need c with
  | leaf ds =>
    simp only [checkCachedTree,Berstein.AdaptiveBudCoverTree.check,checkCachedList_eq]
  | split ds ax k l r ihl ihr =>
    simp only [checkCachedTree,Berstein.AdaptiveBudCoverTree.check,checkCachedList_eq,ihl,ihr]

#print axioms checkCachedDonor_eq
#print axioms checkCachedTree_eq
end Berstein.AdaptiveHazelTraceCheck
