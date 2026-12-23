import AdaptiveAnchors

namespace Berstein.AdaptiveQuarter
open Berstein QBounds
set_option maxRecDepth 50000
set_option maxHeartbeats 12000000

def matrixMul (u v : ℕ × ℕ × ℕ × ℕ) : ℕ × ℕ × ℕ × ℕ :=
  let (a,b,c,d) := u
  let (e,f,g,h) := v
  (a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)

theorem wordMatrix_append (u v : List ℕ) :
    wordMatrix (u ++ v) = matrixMul (wordMatrix u) (wordMatrix v) := by
  induction v using List.reverseRecOn with
  | nil =>
    rw [List.append_nil]
    rcases wordMatrix u with ⟨a,b,c,d⟩
    simp [wordMatrix, matrixMul]
  | append_singleton v j ih =>
    rw [← List.append_assoc, wordMatrix_snoc (u ++ v) j, wordMatrix_snoc v j, ih]
    rcases wordMatrix u with ⟨a,b,c,d⟩
    rcases wordMatrix v with ⟨e,f,g,h⟩
    simp [matrixMul] <;> constructor <;> ring

noncomputable def anchorDen (w : List ℕ) (x : ℝ) : ℝ :=
  let (_,_,c,d) := wordMatrix w
  c*x+d

/-- The row's multiplier is the squared quotient of actual continuant
    denominators (the absolute derivative ratio). This connects the
    abstract shape variable with a literal prefix without any certified
    derivative values as inputs. -/
theorem derivative_is_continuant {w v : List ℕ} {m : DerivMove} {x y : ℝ}
    (hw : ∀ d ∈ w, 0 < d)
    (hv : wordMatrix v = (m.a,m.b,m.c,m.d)) :
    normalizedDerivative m (matrixShapeQ w : ℝ) x y =
      (anchorDen w x / anchorDen (w ++ v) y)^2 := by
  have hden := wordMatrix_den_pos w hw
  unfold normalizedDerivative matrixShapeQ anchorDen
  rw [wordMatrix_append, hv]
  rcases hh : wordMatrix w with ⟨a,b,c,d⟩
  simp only [hh] at hden
  dsimp [matrixMul]
  push_cast
  have hd : (d : ℝ) ≠ 0 := by exact_mod_cast ne_of_gt hden
  congr 1
  have key :
      ((d : ℝ) * (m.c*y+m.d+(m.a*y+m.b)*((c:ℝ)/d))) =
      ((c:ℝ)*m.a+d*m.c)*y+((c:ℝ)*m.b+d*m.d) := by field_simp; ring
  have num : (d : ℝ) * (1+x*((c:ℝ)/d)) = (c:ℝ)*x+d := by field_simp; ring
  rw [← key, ← num, mul_div_mul_left _ _ hd]

structure RealizedMove (w : List ℕ) (i t : ℕ) where
  extension : List ℕ
  follow : chartFollow 0 extension = some t
  actual : physicalTail (sampleMoves i).1 = prefixValue extension (physicalChild i)
  derivative : movedDerivative i (matrixShapeQ w : ℝ) (physicalTail 0) physicalChild =
    (anchorDen w (physicalTail 0) / anchorDen (w ++ extension) (physicalChild i))^2

theorem move_realized {i t : ℕ} {w : List ℕ} (hw : ∀ d ∈ w, 0 < d)
    (hM : moveBinding i t = true)
    (hF : ∃ v, moveDigits i = some v ∧ chartFollow 0 v = some t)
    (hA : anchorCheck i = true) :
    Nonempty (RealizedMove w i t) := by
  obtain ⟨v, m, hd, hm, ha⟩ := anchorCheck_sound hA
  obtain ⟨v', hd', hf⟩ := hF
  have hv : v = v' := Option.some.inj (hd.symm.trans hd')
  subst v'
  cases hT : chartLabels[t]? with
  | none => simp [moveBinding, hd, hm, hT, genuine_root] at hM
  | some g =>
    simp only [moveBinding, hd, hm, hT, genuine_root] at hM
    have hmat := (of_decide_eq_true hM).1
    refine ⟨⟨v, hf, ha, ?_⟩⟩
    by_cases hi : i = 0
    · subst i
      have hv : v = [] := (Option.some.inj hd).symm
      subst v
      have hx := sample_tail_of_prefix (physicalTail_conforms 0)
      have hx0 : 0 ≤ physicalTail 0 := (by norm_num [sampleTails,dy,unit] :
        (0 : ℝ) ≤ ↑(sampleTails 0).lo).trans hx.1
      have hchild : physicalChild 0 = physicalTail 0 := rfl
      have hpos : 0 < anchorDen w (physicalTail 0) := by
        have hd0 := wordMatrix_den_pos w hw
        unfold anchorDen
        rcases h : wordMatrix w with ⟨a,b,c,d⟩
        simp only [h] at hd0
        have hd1 : (0 : ℝ) < d := by exact_mod_cast hd0
        exact add_pos_of_nonneg_of_pos (mul_nonneg (Nat.cast_nonneg _) hx0) hd1
      simp [movedDerivative, hchild, hpos.ne']
    · simpa only [movedDerivative, hi, if_false, hm] using
        derivative_is_continuant hw hmat (x := physicalTail 0) (y := physicalChild i)

theorem actual_hop_realized {p : Piece} (hp : p ∈ samples) {h : Hop} (hh : h ∈ p.hops)
    {l r : List ℕ} (hl : ∀ d ∈ l, 0 < d) (hr : ∀ d ∈ r, 0 < d) :
    Nonempty (RealizedMove l h.lm h.lg × RealizedMove r h.rm h.rg) := by
  have get (f : Hop → Bool) (a : samples.all (fun p => p.hops.all f) = true) : f h = true :=
    (List.all_eq_true.mp ((List.all_eq_true.mp a) p hp)) h hh
  obtain ⟨lm, rm⟩ := Bool.and_eq_true_iff.mp (get _ witness_edges_match_chart)
  obtain ⟨la, ra⟩ := Bool.and_eq_true_iff.mp (get _ usedAnchors_checked)
  have ht := get _ actual_moves_follow
  cases hL : moveDigits h.lm with
  | none => simp [moveFollows, hL] at ht
  | some lv =>
    cases hR : moveDigits h.rm with
    | none => simp [moveFollows, hL, hR] at ht
    | some rv =>
      simp only [moveFollows, hL, hR] at ht
      obtain ⟨lf,rf⟩ := of_decide_eq_true ht
      obtain ⟨l⟩ := move_realized hl lm ⟨lv,hL,lf⟩ la
      obtain ⟨r⟩ := move_realized hr rm ⟨rv,hR,rf⟩ ra
      exact ⟨l,r⟩

#print axioms derivative_is_continuant
#print axioms actual_hop_realized
end Berstein.AdaptiveQuarter
