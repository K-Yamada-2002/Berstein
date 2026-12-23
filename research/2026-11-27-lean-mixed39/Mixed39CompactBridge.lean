import Mixed39Growth
import Mixed39Guard
import Berstein.Markov

namespace Berstein.Mixed39
open HallRay.ContinuedFraction Guard

/-- The old one-ban cylinder space contains every mixed-legal stream. -/
theorem mixed_avoids_old (u : Nat → PartialQuotient)
    (hlegal : ∀ n, hasBan (natPrefix u n) = false) :
    Avoids31313 u := by
  intro n h
  rcases h with ⟨h₀,h₁,h₂,h₃,_⟩
  have htail : natPrefix (fun k => u (n+k)) 4 = [3,1,3,1] := by
    change [(u (n+0)).val,(u (n+1)).val,(u (n+2)).val,(u (n+3)).val] = _
    simp only [Nat.add_zero,h₀,h₁,h₂,h₃]
  have hin : [3,1,3,1] <:+: natPrefix u (n+4) := by
    rw [natPrefix_split, htail]
    exact (List.suffix_append _ _).isInfix
  have htrue := hasBan_mono hin (show hasBan [3,1,3,1] = true by decide +kernel)
  rw [hlegal] at htrue
  contradiction

/-- Recover legality in the smaller language from the witness that belongs
to every cylinder of the path in the larger language. The anchors are not
assumed to be extrema of either language. -/
theorem intersection_witness_legal (u : Nat → PartialQuotient)
    (w : Nat → Word) (a : Nat → ℝ)
    (hpref : ∀ k, (List.range (w k).length).map u = w k)
    (hd : ∀ k d, d ∈ w k → d.val ≤ 3)
    (ha : ∀ k, a k ≤ 1)
    (hlegal : ∀ k, hasBan ((w k).map Subtype.val) = false)
    (hun : ∀ D : ℝ, ∃ k, D < ((mobiusCoeffs (w k)).C : ℝ) + (mobiusCoeffs (w k)).D * a k) :
    (∀ n, (u n).val ≤ 3) ∧ (∀ n, hasBan (natPrefix u n) = false) := by
  have hlen := lengths_unbounded_of_denominators w a hd ha hun
  constructor
  · intro n
    obtain ⟨k,hk⟩ := hlen n
    apply hd k (u n)
    rw [← hpref]
    exact List.mem_map.mpr ⟨n,List.mem_range.mpr hk,rfl⟩
  · intro n
    obtain ⟨k,hk⟩ := hlen n
    have hnp : natPrefix u (w k).length = (w k).map Subtype.val := by
      simpa [natPrefix, List.map_map, Function.comp_def] using congrArg (fun q : Word => q.map Subtype.val) (hpref k)
    have hin := (natPrefix_nested u n (w k).length hk.le).isInfix
    rw [hnp] at hin
    cases hb : hasBan (natPrefix u n) with
    | false => rfl
    | true =>
      have hc := hasBan_mono hin hb
      rw [hlegal] at hc
      contradiction

end Berstein.Mixed39
#print axioms Berstein.Mixed39.mixed_avoids_old
#print axioms Berstein.Mixed39.intersection_witness_legal
