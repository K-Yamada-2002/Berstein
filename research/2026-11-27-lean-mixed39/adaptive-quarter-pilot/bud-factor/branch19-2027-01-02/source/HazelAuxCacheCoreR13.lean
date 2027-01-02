import HazelLongDonor
import HazelCachedCheck

namespace Berstein.HazelAuxCacheCoreR13
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudCoverTree
set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

def checkDonorWithLong (limit : Nat) (row : RowData) (box : Box) (don : Donated TraceDonor)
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
  d.left.length ≤ 8 && d.right.length ≤ 8 && d.left.length+d.right.length ≤ limit &&
  0 ≤ d.band.1 && d.band.1 < d.band.2 && d.band.2 ≤ 208 &&
  0 < w.1 && w.1 ≤ w.2 && 0 < t.1 && t.1 ≤ t.2 &&
  -419 ≤ d.first && d.first ≤ d.last && d.last < 419 &&
  cut d.first ≤ lo && hi ≤ cut (d.last+1) &&
  (List.range (d.last-d.first+1).toNat).all (fun k => tableCheck row d (d.first+k)) &&
  mix a b box.ratio.1 ≤ don.band.1 && mix a b box.ratio.2 ≤ don.band.1 &&
  don.band.2 ≤ mix c e box.ratio.1 && don.band.2 ≤ mix c e box.ratio.2 &&
  don.band.1 < don.band.2


theorem checkDonorWithLong_eq (limit : Nat) (row : RowData) (box : Box) (d : Donated TraceDonor) :
    checkDonorWithLong limit row box d
      (axisAt row.i d.certificate.left d.certificate.i box.left)
      (axisAt row.j d.certificate.right d.certificate.j box.right) = checkDonorLong limit row box d := rfl

def checkCachedDonorLong (limit : Nat) (row : RowData) (box : Box) (d : Donated TraceDonor) (c : AxisCache) :
    Bool × AxisCache :=
  let cache := if c.size ≥ 500000 then ({} : AxisCache) else c
  let (p,c1) := cacheGet cache ⟨row.i,d.certificate.left,d.certificate.i,box.left⟩
  let (q,c2) := cacheGet c1 ⟨row.j,d.certificate.right,d.certificate.j,box.right⟩
  (checkDonorWithLong limit row box d p.val q.val,c2)

theorem checkCachedDonorLong_eq (limit : Nat) (row : RowData) (box : Box) (d : Donated TraceDonor) (c : AxisCache) :
    (checkCachedDonorLong limit row box d c).1 = checkDonorLong limit row box d := by
  unfold checkCachedDonorLong
  dsimp only
  split
  all_goals
    rw [(cacheGet _ _).1.property,(cacheGet _ _).1.property]
    rfl


#print axioms checkCachedDonorLong_eq
end Berstein.HazelAuxCacheCoreR13
