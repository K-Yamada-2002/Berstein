import HazelPathStream19
import HazelFlagHeight19

/-! Recover the actual row height coordinate from an infinite
realization, rather than assuming that the abstract chosen point
is the physical tail coordinate. This is the bridge needed by the
necessary flag height test. -/
namespace Berstein.HazelRealizedCoordinate19
open Berstein.AdaptiveHazelPacket Berstein.AdaptiveHazelTraceCheck
open Berstein.AdaptiveBudCoverTree Berstein.AdaptiveWidthGeometry
open Berstein.AdaptiveWidth
set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

theorem coordinate_from_sum {rows : Array (List (Nat × Nat))} {n : Node} {w : PairWords}
    (hn : Admissible rows n) (hw : PairInv rows n w)
    {u v : ℝ}
    (hu : exactLo (canonicalRow rows n.id).i≤u ∧ u≤exactHi (canonicalRow rows n.id).i)
    (hv : exactLo (canonicalRow rows n.id).j≤v ∧ v≤exactHi (canonicalRow rows n.id).j)
    (hy : 3+wordImage w.left u+wordImage w.right v=physicalHeight rows n w) :
    let row := canonicalRow rows n.id
    let a := coord (exactLo row.i) (exactHi row.i) n.a u
    let b := coord (exactLo row.j) (exactHi row.j) n.b v
    n.x = mix a (if row.sign then 1-b else b) n.ratio := by
  let row := canonicalRow rows n.id
  let L := physicalHull w.left row.i
  let R := physicalHull w.right row.j
  let a := coord (exactLo row.i) (exactHi row.i) n.a u
  let b := coord (exactLo row.j) (exactHi row.j) n.b v
  obtain ⟨hi,hj⟩ := canonical_states (rows:=rows) hn.1
  obtain ⟨hleft,hright,ha,hb,hRatio,hSign⟩ := hw
  have hli := endpoint_order hi
  have hrj := endpoint_order hj
  have hLgap : exactLo row.i<exactHi row.i := by linarith [uniform_state_gap row.i hi]
  have hRgap : exactLo row.j<exactHi row.j := by linarith [uniform_state_gap row.j hj]
  have hLnon : L.2-L.1≠0 := word_diff_nonzero hleft hli.1 hLgap
  have hRnon : R.2-R.1≠0 := word_diff_nonzero hright hrj.1 hRgap
  have hLa := normalized_word hleft hli.1 hu.1 hu.2 hLgap
  have hRb := normalized_word hright hrj.1 hv.1 hv.2 hRgap
  rw [← ha] at hLa
  rw [← hb] at hRb
  change (wordImage w.left u-L.1)/(L.2-L.1)=a at hLa
  change (wordImage w.right v-R.1)/(R.2-R.1)=b at hRb
  have eL := (div_eq_iff hLnon).mp hLa
  have eR := (div_eq_iff hRnon).mp hRb
  have EL : wordImage w.left u=L.1+(L.2-L.1)*a := by linarith
  have ER : wordImage w.right v=R.1+(R.2-R.1)*b := by linarith
  have Hspan := relative_span hn ⟨hleft,hright,ha,hb,hRatio,hSign⟩
  change R.2-R.1=(if row.sign then -n.ratio else n.ratio)*(L.2-L.1) at Hspan
  have hratio : 0<n.ratio := by
    rw [hRatio]
    exact div_pos (widthOf_pos hright hj) (widthOf_pos hleft hi)
  have hden : 1+n.ratio≠0 := by linarith
  have H : L.1+(L.2-L.1)*a + (R.1+(R.2-R.1)*b) = orientedTotal L R row.sign n.x := by
    have E := hy
    rw [EL,ER] at E
    change _ = 3+orientedTotal L R row.sign n.x at E
    linarith
  change n.x=mix a (if row.sign then 1-b else b) n.ratio
  cases hsign : row.sign
  · simp only [hsign,Bool.false_eq_true,if_false] at Hspan H ⊢
    unfold orientedTotal at H
    simp only [hsign,Bool.false_eq_true,if_false] at H
    rw [Hspan] at H
    have H' : (L.2-L.1)*(a+n.ratio*b-(1+n.ratio)*n.x)=0 := by nlinarith [H]
    have H0 := (mul_eq_zero.mp H').resolve_left hLnon
    unfold Berstein.AdaptiveWidth.mix
    apply (eq_div_iff hden).2
    nlinarith [H0]
  · simp only [hsign,if_true] at Hspan H ⊢
    unfold orientedTotal at H
    simp only [hsign,if_true] at H
    have HR : R.2=R.1-n.ratio*(L.2-L.1) := by linarith [Hspan]
    rw [HR] at H
    have H' : (L.2-L.1)*(a+n.ratio*(1-b)-(1+n.ratio)*n.x)=0 := by nlinarith [H]
    have H0 := (mul_eq_zero.mp H').resolve_left hLnon
    unfold Berstein.AdaptiveWidth.mix
    apply (eq_div_iff hden).2
    nlinarith [H0]

#print axioms coordinate_from_sum
end Berstein.HazelRealizedCoordinate19
