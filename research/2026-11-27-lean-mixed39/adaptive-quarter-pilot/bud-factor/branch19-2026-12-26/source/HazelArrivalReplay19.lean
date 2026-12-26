import HazelArrivalReceipt19

namespace Berstein.HazelArrivalReplay19
open Berstein.HazelArrivalReceipt19 Berstein.AdaptiveHazelTraceCheck
open Berstein.AdaptiveHazelPacket

def liftE {α} (e : Except String α) : IO α :=
  match e with | .ok a => pure a | .error e => throw (IO.userError e)

def checkReceipt (cuts : Array Rat) (line : String) : Except String Unit := do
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
    xa≤xb && xb≤64 && ya≤yb && yb≤64 && pa≤pb && pb≤64 && qa≤qb && qb≤64 do
    throw "shape indices"
  let wx := if t[38]! != "-" then t[38]!.toList.map (fun c => c.toNat-'0'.toNat) else []
  let wy := if t[39]! != "-" then t[39]!.toList.map (fun c => c.toNat-'0'.toNat) else []
  unless wx.all (fun d => 1≤d && d≤3) && wy.all (fun d => 1≤d && d≤3) &&
    legal xsrc wx xdst && legal ysrc wy ydst do throw "arrival word"
  let (xl,xh,yl,yh) := if sw then (qa,qb,pa,pb) else (pa,pb,qa,qb)
  unless shapeClip wx (shapePart 64 xsrc xa) (shapePart 64 xsrc xb)
      (shapePart 64 xdst xl) (shapePart 64 xdst xh) (sides[xdst]!.shape.1) (sides[xdst]!.shape.2) &&
    shapeClip wy (shapePart 64 ysrc ya) (shapePart 64 ysrc yb)
      (shapePart 64 ydst yl) (shapePart 64 ydst yh) (sides[ydst]!.shape.1) (sides[ydst]!.shape.2) do
    throw "shape exterior cut"

def run (args : List String) : IO Unit := do
  let [chart,path] := args | throw (IO.userError "usage: chart local-arrivals.tsv")
  let cuts ← liftE (readCutData (← IO.FS.readFile chart))
  let lines := ((← IO.FS.readFile path).splitOn "\n").filter (· != "")
  let mut n := 0
  for line in lines do
    match checkReceipt cuts line with
    | .error e => throw (IO.userError s!"arrival {n}: {e}")
    | .ok _ => n := n+1
  unless n=692 do throw (IO.userError s!"expected 692 arrivals, got {n}")
  IO.println "all 692 exact local-arrival height, orientation, ratio and shape exterior-cut receipts accepted; no inverse-cover or child-protection assertion"

end Berstein.HazelArrivalReplay19
def main := Berstein.HazelArrivalReplay19.run
