import TernaryAnnulusContext
import ActualShape

namespace Berstein.TernaryAnnulus.Bands
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.CFPrefixBounds

theorem twoStep_shape (a b : PartialQuotient) (ha : a.val ≤ 3) (hb : b.val ≤ 3)
    (x : ℝ) (hx : x ∈ Set.Icc 0 1) : tailMap [a,b] x ∈ Set.Icc (1/4 : ℝ) (4/5) := by
  have a0 := one_le_partialQuotient a
  have b0 := one_le_partialQuotient b
  have a3 : ((a.val : ℕ) : ℝ) ≤ 3 := by exact_mod_cast ha
  have b3 : ((b.val : ℕ) : ℝ) ≤ 3 := by exact_mod_cast hb
  have bp : 0 < ((b.val : ℕ) : ℝ)+x := by linarith [hx.1]
  have umin : (1/4 : ℝ) ≤ 1/(b.val+x) := by
    apply (le_div_iff₀ bp).2
    linarith [hx.2]
  have umax : (1 : ℝ)/(b.val+x) ≤ 1 := by
    apply (div_le_iff₀ bp).2
    linarith [hx.1]
  have ap : 0 < ((a.val : ℕ) : ℝ)+1/(b.val+x) := by linarith
  change 1/((a.val : ℝ)+1/(b.val+x)) ∈ Set.Icc (1/4 : ℝ) (4/5)
  exact ⟨(le_div_iff₀ ap).2 (by linarith),(div_le_iff₀ ap).2 (by linarith)⟩

theorem finite_before_retained_suffix (u : Word) (a b : PartialQuotient)
    (ha : a.val ≤ 3) (hb : b.val ≤ 3) :
    denominatorRatio (u++[a,b]) ∈ Set.Icc (1/4 : ℝ) (4/5) := by
  rw [Berstein.ActualShape.denomRatio_append]
  exact twoStep_shape b a hb ha _ (denominatorRatio_mem_Icc u)

/-- The seed proof needs shape bounds unchanged by arbitrarily many
inserted 33 blocks. Once two digits precede a retained ending, the
shape enclosure depends only on that ending. -/
theorem keep_shape (u w : Word) (a b : PartialQuotient)
    (ha : a.val ≤ 3) (hb : b.val ≤ 3) :
    (enclose w.reverse ⟨1/4,4/5⟩).mem (denominatorRatio ((u++[a,b])++w)) := by
  rw [Berstein.ActualShape.denomRatio_append]
  apply enclose_sound _ _ (by decide +kernel)
  simpa [QBounds.mem,Set.mem_Icc] using finite_before_retained_suffix u a b ha hb

#print axioms keep_shape
end Berstein.TernaryAnnulus.Bands
