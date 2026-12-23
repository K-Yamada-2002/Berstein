import RealRowFromNormalizedDen
import SparseReplayInput

namespace Berstein.AnnulusAddresses
open Berstein.GraphCertificate Berstein.TernaryGraphLift
open Berstein.SparseReplayInput

structure Address where
  left : Nat
  right : Nat
  k : Nat
  j : Nat
  exp : Int
  flat : Nat
  deriving Inhabited

-- Generated data are inserted here.
-- ADDRESSES

/-- The positions used in the normalized height comparisons must be the
actual band knots, not an inference from the numeric type identifier alone. -/
def addrCheck (I : Input) (A : ByteArray) (z : Address) : Bool :=
  decide (z.left < I.states ∧ z.right < I.states ∧ z.k < I.bins ∧ z.j < I.types ∧
    I.firstExponent + (z.k : Int) = z.exp ∧
    z.flat = ((z.left*I.states+z.right)*I.bins+z.k)*I.types+z.j ∧
    (band I z.j).lo = ((z.j-1 : Nat) : ℚ)/32 ∧
    (band I z.j).hi = ((z.j+1 : Nat) : ℚ)/32) &&
  adopted I A (z.left*I.states+z.right) z.k z.j

def allAddresses (I : Input) (A : ByteArray) : Bool :=
  addresses.all (addrCheck I A)

theorem addressCheck_sound {I : Input} {A : ByteArray} {z : Address}
    (h : addrCheck I A z = true) :
    z.left < I.states ∧ z.right < I.states ∧ z.k < I.bins ∧ z.j < I.types ∧
    I.firstExponent + (z.k : Int) = z.exp ∧
    z.flat = ((z.left*I.states+z.right)*I.bins+z.k)*I.types+z.j ∧
    (band I z.j).lo = ((z.j-1 : Nat) : ℚ)/32 ∧
    (band I z.j).hi = ((z.j+1 : Nat) : ℚ)/32 ∧
    adopted I A (z.left*I.states+z.right) z.k z.j = true := by
  simp only [addrCheck, Bool.and_eq_true, decide_eq_true_eq] at h
  rcases h with ⟨⟨a,b,c,d,e,f,g,h⟩,i⟩
  exact ⟨a,b,c,d,e,f,g,h,i⟩

/-- Once the normalized denominator identity and bin for a scale are known,
an actual marked row exists and its physical endpoints use the exact atlas
fractions. The finite address/knots are certified against the supplied Input. -/
theorem address_constructs_row {I : Input} {A : ByteArray} {z : Address}
    {p : Berstein.GuardCases.Profile} (M : Model I p)
    (h : addrCheck I A z = true)
    (u v : HallRay.ContinuedFraction.Word) (hu : M.ok z.left u) (hv : M.ok z.right v)
    (q DL DR : ℝ) (hq : 0 < q)
    (hDL : anchorDen M z.left u / q = DL) (hDR : anchorDen M z.right v / q = DR)
    (hbin : (DL/DR)^2 ∈ Set.Icc (M.cuts z.k) (M.cuts (z.k+1))) :
    ∃ s : RealRow I M A,
      s.left = u ∧ s.right = v ∧
      s.target = Set.Icc (joinAt M z.left z.right u v (((z.j-1 : Nat) : ℚ)/32 : ℚ))
                          (joinAt M z.left z.right u v (((z.j+1 : Nat) : ℚ)/32 : ℚ)) := by
  rcases addressCheck_sound h with ⟨a,b,c,d,_,_,e,f,hA⟩
  let s := rowFromNormalized z.left z.right u v z.k z.j a b hu hv c d hA q DL DR hq hDL hDR hbin
  refine ⟨s, rfl, rfl, ?_⟩
  change Set.Icc (joinAt M z.left z.right u v (band I z.j).lo)
    (joinAt M z.left z.right u v (band I z.j).hi) = _
  rw [e,f]

def run (args : List String) : IO UInt32 := do
  if args.length != 2 then throw (IO.userError "usage: AnnulusAddresses graph.dat adopted.bin")
  let raw ← IO.FS.readFile args[0]!
  let ws := (raw.splitToList Char.isWhitespace).filter (· != "")
  let I ← match parseInput.run ⟨ws.toArray,0⟩ with
    | .error e => throw (IO.userError e)
    | .ok (i,_) => pure i
  let A ← IO.FS.readBinFile args[1]!
  unless allAddresses I A do throw (IO.userError "address, exponent, actual knots, or adoption rejected")
  for z in addresses do
    if addrCheck I (A.set! z.flat 0) z then
      throw (IO.userError s!"required seed bit {z.flat} was not necessary")
  IO.println s!"accepted {addresses.length} actual seed addresses and band knots; rejected all single-bit erasures"
  return 0

#print axioms address_constructs_row
end Berstein.AnnulusAddresses

def main := Berstein.AnnulusAddresses.run
