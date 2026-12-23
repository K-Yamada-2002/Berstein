import HazelPhysicalGrowth

namespace Berstein.AdaptiveHazelTraceCheck
open Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveWidthGeometry

noncomputable def orientedTotal (L R : ℝ × ℝ) (s : Bool) (x : ℝ) : ℝ :=
  let R0 := if s then R.2 else R.1
  let R1 := if s then R.1 else R.2
  L.1 + R0 + ((L.2-L.1)+(R1-R0))*x

noncomputable def subEndpoints (L : ℝ × ℝ) (u v : ℝ) (odd : Bool) : ℝ × ℝ :=
  if odd then (L.1+(L.2-L.1)*v,L.1+(L.2-L.1)*u)
  else (L.1+(L.2-L.1)*u,L.1+(L.2-L.1)*v)

def parityAfter (s a b : Bool) : Bool := xor (xor s a) b
def flipAfter (s a b swap : Bool) : Bool := xor a (parityAfter s a b && swap)

/-- Abstract orientation algebra used when a canonical table step swaps
the two arms. The old second oriented span equals r times the first
oriented span. Any closed-band coordinate q maps to exactly the same
physical sum after the parity-dependent reflection. -/
theorem orientation_preserves (s a b swap : Bool) {L R : ℝ × ℝ}
    {u v u' v' r q : ℝ} (hr : 0≤r)
    (hspan : R.2-R.1 = (if s then -r else r)*(L.2-L.1)) :
    let y := if s then (1-v',1-u') else (u',v')
    let x := affineBand u v y.1 y.2 r q
    let l := subEndpoints L u v a
    let t := subEndpoints R u' v' b
    let z := if flipAfter s a b swap then 1-q else q
    orientedTotal L R s x =
      orientedTotal (if swap then t else l) (if swap then l else t) (parityAfter s a b) z := by
  have hpos : 1+r ≠ 0 := by linarith
  rcases L with ⟨L0,L1⟩
  rcases R with ⟨R0,R1⟩
  have hR : R1 = R0+(if s then -r else r)*(L1-L0) := by linarith
  subst R1
  cases s <;> cases a <;> cases b <;> cases swap <;>
    simp [orientedTotal,subEndpoints,parityAfter,flipAfter,Bool.xor,affineBand,AdaptiveWidth.mix] <;>
    field_simp [hpos] <;> ring

#print axioms orientation_preserves
end Berstein.AdaptiveHazelTraceCheck
