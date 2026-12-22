import exact_packet as e,json
from pathlib import Path
def ls(v): return '['+', '.join(map(str,v))+']'
def pair(a,b): return f'({a}, {b})'
d=json.load(open('packet.json'))
print('''import AdaptiveWidthGeometry

namespace Berstein.AdaptiveBudPacket

-- Chart 4484f60cd7d2f8dc9247668c0a6ac3cf57d5eb5d10d6aec2d8170bb33d1c963b
-- Rows cfb543cb728aacae1c6bda499b8ee18ee99cd20d0711a572f31bee4376d909dc
abbrev Bnd := Rat × Rat
abbrev Seg := Bnd × Bnd
def Q : Rat := 1099511627776
def B (a b : Nat) : Bnd := (a/Q,b/Q)
structure Side where
  next : List Int
  shape : Bnd
  m : Bnd
  M : Bnd
  restrictTo : Int
  deriving Inhabited
def sides : List Side := [''')
for a,p in zip(e.axes,e.parts):
 print('  ⟨'+ls(a[:3])+', B '+str(a[3])+' '+str(a[4])+', B '+str(a[5])+' '+str(a[6])+', B '+str(a[7])+' '+str(a[8])+', '+str(p)+'⟩,')
print(']')
print('def cutData : List Rat := ['+', '.join(f'{int(e.cut(k)*e.Q)}/Q' for k in range(-16,1))+']')
print('''def cut (k : Int) : Rat := if k ≤ 0 then cutData[(16+k).toNat]! else 1/cutData[(16-k).toNat]!
def mul (x y : Bnd) : Bnd := (x.1*y.1,x.2*y.2)
def div (x y : Bnd) : Bnd := (x.1/y.2,x.2/y.1)
def sub (x y : Bnd) : Bnd := (x.1-y.2,x.2-y.1)
def factor (x y : Bnd) (r : Rat) : Bnd := ((1+r*x.1)/(1+r*y.2),(1+r*x.2)/(1+r*y.1))
def coord (m M x : Bnd) (r : Rat) : Bnd :=
  let p := mul (div (max 0 (x.1-m.2),x.2-m.1) (sub M m)) (factor M x r)
  (max 0 p.1,min 1 p.2)
def image : List Nat → Bnd → Bnd
  | [], x => x
  | d::ds, x => let z := image ds x; (1/(d+z.2),1/(d+z.1))
def reflect (z : Seg) : Seg := ((1-z.2.2,1-z.2.1),(1-z.1.2,1-z.1.1))
def axis (i : Nat) (w : List Nat) (j : Nat) : Seg × Seg × Bnd :=
  let s := sides[i]!
  let t := sides[j]!
  let (u,v) := if w.length % 2 = 0 then (image w t.m,image w t.M)
    else (image w t.M,image w t.m)
  let (a,b) := s.shape
  let k := div (sub v u) (sub s.M s.m)
  ((coord s.m s.M u a,coord s.m s.M v a),
    (coord s.m s.M u b,coord s.m s.M v b),
    ((mul (mul k (factor s.M v a)) (factor s.m u b)).1,
      (mul (mul k (factor s.M v b)) (factor s.m u a)).2))
def walk (i : Nat) : List Nat → Option Nat
  | [] => some i
  | d::ds => if 1 ≤ d && d ≤ 3 && 0 ≤ sides[i]!.next[d-1]!
      then walk sides[i]!.next[d-1]!.toNat ds else none
def legal (i : Nat) (w : List Nat) (j : Nat) : Bool :=
  match walk i w with
  | none => false
  | some k => j = k || sides[k]!.restrictTo = (j : Int)
structure Donor where
  left : List Nat
  right : List Nat
  i : Nat
  j : Nat
  first : Int
  last : Int
  band : Nat × Nat
  inner : Bnd
  deriving Inhabited
def donors : List Donor := [''')
for z in d:
 l,h=e.F(z['lo']),e.F(z['hi'])
 # inward 10^-6; same rigorous margin
 ceil=lambda x: -(-x.numerator//x.denominator)
 lo=ceil(l*10**6); hi=(h*10**6).numerator//(h*10**6).denominator
 print(f"  ⟨{ls(z['left'])}, {ls(z['right'])}, {z['leftstate']}, {z['rightstate']}, {z['bins'][0]}, {z['bins'][-1]}, {pair(*z['band'])}, ({lo}/1000000, {hi}/1000000)⟩,")
print(']')
ids=set()
for z in d:
 for k in z['bins']:
  ids.add(e.idx(k,z['leftstate'],z['rightstate'],1^((len(z['left'])+len(z['right']))%2)))
print('def fixedRow : Nat → List (Nat × Nat)')
for i in sorted(ids|{1593}):
 print(f'  | {i} => '+ls([pair(*p) for p in e.rows[i]]))
print('  | _ => []')
print('''def rowId (k : Int) (i j parity : Nat) : Nat :=
  ((2*(if k < 0 then i*15+j else j*15+i)+parity+1)*16 : Int).toNat
    - (if k < 0 then (-k).toNat else (k+1).toNat)
def rowCheck (d : Donor) (k : Int) : Bool :=
  let parity := (1 + d.left.length + d.right.length) % 2
  let flip := (d.left.length % 2 + if parity = 1 ∧ k ≥ 0 then 1 else 0) % 2 = 1
  (fixedRow (rowId k d.i d.j parity)).any fun (a,b) =>
    if flip then 36-b ≤ d.band.1 && d.band.2 ≤ 36-a
    else a ≤ d.band.1 && d.band.2 ≤ b
def knot (z : Seg) (k : Nat) (upper : Bool) : Rat :=
  let a := if upper then z.1.2 else z.1.1
  let b := if upper then z.2.2 else z.2.1
  ((36-k)*a+k*b)/36
def mix (x y t : Rat) : Rat := (x+t*y)/(1+t)
def ratioLow : Rat := cut (-7)
def ratioHigh : Rat := cut (-6)
def check (d : Donor) : Bool :=
  let (x0,x1,w) := axis 3 d.left d.i
  let (y0,y1,t) := axis 4 d.right d.j
  let z0 := reflect y1
  let z1 := reflect y0
  let lo := ratioLow*t.1/w.2
  let hi := ratioHigh*t.2/w.1
  let a := knot x1 d.band.1 true
  let b := knot z1 d.band.1 true
  let c := knot x0 d.band.2 false
  let e := knot z0 d.band.2 false
  legal 3 d.left d.i && legal 4 d.right d.j &&
  0 < d.left.length+d.right.length && d.left.length+d.right.length ≤ 5 &&
  0 < w.1 && w.1 ≤ w.2 && 0 < t.1 && t.1 ≤ t.2 &&
  -16 ≤ d.first && d.first ≤ d.last && d.last < 16 &&
  cut d.first < lo && hi < cut (d.last+1) &&
  (List.range (d.last-d.first+1).toNat).all (fun k => rowCheck d (d.first+k)) &&
  mix a b ratioLow ≤ d.inner.1 && mix a b ratioHigh ≤ d.inner.1 &&
  d.inner.2 ≤ mix c e ratioLow && d.inner.2 ≤ mix c e ratioHigh &&
  d.inner.1 < d.inner.2

def checkChain : Bool :=
  let a := donors[0]!.inner; let b := donors[1]!.inner
  let c := donors[2]!.inner; let d := donors[3]!.inner
  a.1 ≤ 2/36 && b.1 ≤ a.2 && c.1 ≤ b.2 && 33/36 ≤ c.2 &&
  d.1 ≤ 34/36 && 35/36 ≤ d.2

set_option maxRecDepth 100000 in
set_option maxHeartbeats 5000000 in
theorem fourDonorsChecked : donors.all check = true := by decide +kernel

theorem chainChecked : checkChain = true := by decide +kernel

theorem brokenDonorRejected :
    check { donors[0]! with inner := (0, (donors[0]!.inner).2) } = false := by decide +kernel

#print axioms fourDonorsChecked
#print axioms chainChecked
#print axioms brokenDonorRejected

end Berstein.AdaptiveBudPacket''')
