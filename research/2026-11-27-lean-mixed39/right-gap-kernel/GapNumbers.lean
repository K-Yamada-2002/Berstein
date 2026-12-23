import GapAlphaIdentity

namespace Berstein.GapExclusion
open GapWindows

-- These are rational display bounds only, not the definition of either endpoint.
def alphaQ : QBounds := ⟨4520794225892001377696984750502221 / 10^33,
  4520794225892001377696984750502222 / 10^33⟩
def betaQ : QBounds := ⟨4520794225970451307456617049394250 / 10^33,
  4520794225970451307456617049394251 / 10^33⟩
def widthQ : QBounds := ⟨78449929759632298892029 / 10^33, 78449929759632298892030 / 10^33⟩

theorem decimalCheck :
    alphaQ.lo ≤ (entryBounds alphaEntry).lo ∧ (entryBounds alphaEntry).hi ≤ alphaQ.hi ∧
    betaQ.lo ≤ (entryBounds betaEntry).lo ∧ (entryBounds betaEntry).hi ≤ betaQ.hi ∧
    widthQ.lo ≤ (entryBounds betaEntry).lo - (entryBounds alphaEntry).hi ∧
    (entryBounds betaEntry).hi - (entryBounds alphaEntry).lo ≤ widthQ.hi := by
  decide +kernel

theorem decimal_enclosures : alphaQ.mem alpha ∧ betaQ.mem beta ∧ widthQ.mem (beta-alpha) := by
  have a := entryBounds_sound (checks_of_mem alpha_in_entries).1 (checks_of_mem alpha_in_entries).2
  have b := entryBounds_sound (checks_of_mem beta_in_entries).1 (checks_of_mem beta_in_entries).2
  have da : alphaQ.mem alpha := ⟨(by exact_mod_cast decimalCheck.1 :
      (alphaQ.lo : ℝ) ≤ (entryBounds alphaEntry).lo).trans a.1,
    a.2.trans (by exact_mod_cast decimalCheck.2.1)⟩
  have db : betaQ.mem beta := ⟨(by exact_mod_cast decimalCheck.2.2.1 :
      (betaQ.lo : ℝ) ≤ (entryBounds betaEntry).lo).trans b.1,
    b.2.trans (by exact_mod_cast decimalCheck.2.2.2.1)⟩
  refine ⟨da,db,?_⟩
  exact ⟨(by exact_mod_cast decimalCheck.2.2.2.2.1 :
      (widthQ.lo : ℝ) ≤ ((entryBounds betaEntry).lo : ℝ) - (entryBounds alphaEntry).hi).trans
      (sub_le_sub b.1 a.2),
    (sub_le_sub b.2 a.1).trans (by exact_mod_cast decimalCheck.2.2.2.2.2)⟩

#print axioms decimal_enclosures
end Berstein.GapExclusion
