import HazelArrivalReceipt19

namespace Berstein.HazelArrivalParts19
open Berstein.HazelArrivalReceipt19 Berstein.AdaptiveHazelTraceCheck
open Berstein.AdaptiveHazelPacket

def liftE {α} (e : Except String α) : IO α :=
  match e with | .ok a => pure a | .error e => throw (IO.userError e)

def checkReceipt (parts : Nat) (cuts : Array Rat) (line : String) : Except String Unit := do
  let t := parseTokens line
  unless t.size=40 do throw "wrong arrival record length"
  let ns ← (t.toList.take 38).mapM parseInt
  let n := ns.toArray
  let q : Rat := 1099511627776
  let dq : Rat := 208*q
  let z := n[0]!
  let l := (n[1]!:Rat)/dq
  let r := (n[2]!:Rat)/dq
  let cl := (n[3]!:Rat)/dq
  let cr := (n[4]!:Rat)/dq
  let nl := (n[5]!:Rat)/dq
  let nh := (n[6]!:Rat)/dq
  let r₀ := (n[7]!:Rat)/q
  let r₁ := (n[8]!:Rat)/q
  let a₀ := (n[9]!:Rat)/q
  let b₀ := (n[10]!:Rat)/q
  let c₀ := (n[11]!:Rat)/q
  let d₀ := (n[12]!:Rat)/q
  let a₁ := (n[13]!:Rat)/q
  let b₁ := (n[14]!:Rat)/q
  let c₁ := (n[15]!:Rat)/q
  let d₁ := (n[16]!:Rat)/q
  unless 0≤z && z<208 && heightCuts a₀ b₀ c₀ d₀ a₁ b₁ c₁ d₁ r₀ r₁
    ((z:Rat)/208) (((z+1:Int):Rat)/208) l r nl nh do throw "height exterior cut"
  let sw := n[24]! != 0
  let flip := n[25]! != 0
  unless (n[24]! >= 0 && n[24]! ≤ 1 && n[25]! >= 0 && n[25]! ≤ 1) do throw "orientation"
  unless (if flip then cl=1-r && cr=1-l else cl=l && cr=r) do throw "height orientation"
  let w₀ := (n[17]!:Rat)/q
  let w₁ := (n[18]!:Rat)/q
  let t₀ := (n[19]!:Rat)/q
  let t₁ := (n[20]!:Rat)/q
  let k := n[21]!
  let s := n[22]!
  let e := n[23]!
  unless 0<r₀ && r₀≤r₁ && 0<w₀ && w₀≤w₁ && 0<t₀ && t₀≤t₁ &&
    -419≤k && k<0 && k*64≤s && s<e && e≤(k+1)*64 do throw "ratio format"
  let low := if sw then w₀/(r₁*t₁) else r₀*t₀/w₁
  let high := if sw then w₁/(r₀*t₀) else r₁*t₁/w₀
  unless (s=k*64 || cuts[(26816+s).toNat]! < low) &&
    (e=(k+1)*64 || high<cuts[(26816+e).toNat]!) do throw "ratio exterior cut"
  let xsrc := n[26]!.toNat
  let xdst := n[27]!.toNat
  let ysrc := n[28]!.toNat
  let ydst := n[29]!.toNat
  let (xa,xb) := (n[30]!.toNat,n[31]!.toNat)
  let (ya,yb) := (n[32]!.toNat,n[33]!.toNat)
  let (pa,pb) := (n[34]!.toNat,n[35]!.toNat)
  let (qa,qb) := (n[36]!.toNat,n[37]!.toNat)
  unless (n.toList.drop 26).all (fun a => 0≤a) &&
    xsrc<42 && xdst<42 && ysrc<42 && ydst<42 &&
    xa≤xb && xb≤parts && ya≤yb && yb≤parts && pa≤pb && pb≤parts && qa≤qb && qb≤parts do
    throw "shape indices"
  let wx := if t[38]! != "-" then t[38]!.toList.map (fun c => c.toNat-'0'.toNat) else []
  let wy := if t[39]! != "-" then t[39]!.toList.map (fun c => c.toNat-'0'.toNat) else []
  unless wx.all (fun d => 1≤d && d≤3) && wy.all (fun d => 1≤d && d≤3) &&
    legal xsrc wx xdst && legal ysrc wy ydst do throw "arrival word"
  let (xl,xh,yl,yh) := if sw then (qa,qb,pa,pb) else (pa,pb,qa,qb)
  unless shapeClip wx (shapePart parts xsrc xa) (shapePart parts xsrc xb)
      (shapePart parts xdst xl) (shapePart parts xdst xh) (sides[xdst]!.shape.1) (sides[xdst]!.shape.2) &&
    shapeClip wy (shapePart parts ysrc ya) (shapePart parts ysrc yb)
      (shapePart parts ydst yl) (shapePart parts ydst yh) (sides[ydst]!.shape.1) (sides[ydst]!.shape.2) do
    throw "shape exterior cut"

/-- Verify the logged parent source, orientation, exact shape mesh and
ratio knots. A context receipt is a binding check, not the missing
inverse-parent enumeration. -/
def checkContext (parts : Nat) (cuts : Array Rat) (ord : Nat)
    (line context : String) (geometry : Bool) : Except String Unit := do
  let t := parseTokens line
  let ns ← (t.toList.take 38).mapM parseInt
  let n := ns.toArray
  let c ← (parseTokens context).toList.mapM parseInt
  let [o,i,j,sg,rank,ka,kb,p] := c | throw "context format"
  unless o=ord && p=parts && i=n[26]! && j=n[28]! &&
    0≤sg && sg≤1 && 0<rank && rank≤20 &&
    -26816≤ka && ka<kb && kb≤0 do throw "context binding"
  let q : Rat := 1099511627776
  unless cuts[(26816+ka).toNat]! = (n[7]!:Rat)/q &&
    cuts[(26816+kb).toNat]! = (n[8]!:Rat)/q do throw "parent knot binding"
  let wx := if t[38]! != "-" then t[38]!.toList.map (fun c => c.toNat-'0'.toNat) else []
  let wy := if t[39]! != "-" then t[39]!.toList.map (fun c => c.toNat-'0'.toNat) else []
  let parity := (sg+wx.length+wy.length)%2
  let flip := (wx.length%2 + if n[24]! != 0 && parity=1 then 1 else 0)%2
  unless flip=n[25]! do throw "parent parity binding"
  if geometry then
    let xi := i.toNat
    let xj := n[27]!.toNat
    let yi := j.toNat
    let yj := n[29]!.toNat
    let xs : Bnd := (shapePart parts xi n[30]!.toNat,shapePart parts xi n[31]!.toNat)
    let ys : Bnd := (shapePart parts yi n[32]!.toNat,shapePart parts yi n[33]!.toNat)
    unless axisCheck xi wx xj && axisCheck yi wy yj do throw "parent axis geometry"
    let (x0,x1,w) := axisAt xi wx xj xs
    let (y0,y1,t) := axisAt yi wy yj ys
    let z0 := if sg=1 then reflect y1 else y0
    let z1 := if sg=1 then reflect y0 else y1
    unless (n[9]!:Rat)/q≤x0.1.1 && (n[10]!:Rat)/q≤x0.2.1 &&
      (n[11]!:Rat)/q≤z0.1.1 && (n[12]!:Rat)/q≤z0.2.1 &&
      x1.1.2≤(n[13]!:Rat)/q && x1.2.2≤(n[14]!:Rat)/q &&
      z1.1.2≤(n[15]!:Rat)/q && z1.2.2≤(n[16]!:Rat)/q &&
      (n[17]!:Rat)/q≤w.1 && w.2≤(n[18]!:Rat)/q &&
      (n[19]!:Rat)/q≤t.1 && t.2≤(n[20]!:Rat)/q do throw "logged endpoints/widths not implied by independent axis enclosure"

def runContext (args : List String) : IO Unit := do
  let [chart,path,context,partsText,countText,mode] := args |
    throw (IO.userError "usage chart arrivals context parts count binding|geometry")
  let parts ← liftE (parseNat partsText)
  let count ← liftE (parseNat countText)
  unless [16,32,64].contains parts && ["binding","geometry"].contains mode do
    throw (IO.userError "unsupported parts/mode")
  let cuts ← liftE (readCutData (← IO.FS.readFile chart))
  let lines := (((← IO.FS.readFile path).splitOn "\n").filter (· != "")).toArray
  let cs := (((← IO.FS.readFile context).splitOn "\n").filter (· != "")).toArray
  unless lines.size=count && cs.size=count do throw (IO.userError "context count")
  let mut passed := 0
  let mut failures := 0
  for n in [:count] do
    match checkReceipt parts cuts lines[n]! with
    | .error e => throw (IO.userError s!"arrival {n+1}: {e}")
    | .ok _ => pure ()
    match checkContext parts cuts (n+1) lines[n]! cs[n]! (mode=="geometry") with
    | .error e =>
      failures := failures+1
      if failures≤10 then IO.eprintln s!"context {n+1}: {e}"
    | .ok _ => passed := passed+1
  IO.println s!"{mode}: {passed}/{count} context checks passed; {failures} refused"
  unless failures=0 do throw (IO.userError "context checks incomplete")

def run (args : List String) : IO Unit := do
  let [chart,path,partsText,countText] := args | throw (IO.userError "usage: chart local-arrivals.tsv parts count")
  let parts ← liftE (parseNat partsText)
  let count ← liftE (parseNat countText)
  unless [16,32,64].contains parts do throw (IO.userError "unsupported shape parts")
  let cuts ← liftE (readCutData (← IO.FS.readFile chart))
  let lines := ((← IO.FS.readFile path).splitOn "\n").filter (· != "")
  let mut n := 0
  for line in lines do
    match checkReceipt parts cuts line with
    | .error e => throw (IO.userError s!"arrival {n}: {e}")
    | .ok _ => n := n+1
  unless n=count do throw (IO.userError s!"expected {count} arrivals, got {n}")
  IO.println s!"all {n} exact local-arrival height, orientation, ratio and shape exterior-cut receipts accepted at shape parts {parts}; no inverse-cover or child-protection assertion"

end Berstein.HazelArrivalParts19
def main (args : List String) : IO Unit :=
  if args.length=6 then Berstein.HazelArrivalParts19.runContext args
  else Berstein.HazelArrivalParts19.run args
