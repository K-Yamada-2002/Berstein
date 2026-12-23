import HazelBalancedGrowth

namespace Berstein.AdaptiveHazelTraceCheck
open Berstein.AdaptiveWidthGeometry
open Berstein.AdaptiveHazelPacket

structure Matrix where
  a : Nat
  b : Nat
  c : Nat
  d : Nat
  deriving Inhabited

def MatStep (m : Matrix) (k : Nat) : Matrix :=
  ⟨m.b,m.a+k*m.b,m.d,m.c+k*m.d⟩
def wordMat (w : List Nat) : Matrix := w.foldl MatStep ⟨1,0,0,1⟩
theorem wordMat_snoc (w : List Nat) (k : Nat) :
    wordMat (w++[k]) = MatStep (wordMat w) k := by simp [wordMat,List.foldl_append]

theorem wordImage_append (u v : List Nat) (x : ℝ) :
    wordImage (u++v) x = wordImage u (wordImage v x) := by
  induction u with
  | nil => rfl
  | cons d ds ih => simp [wordImage,ih]

theorem mat_den_pos {w : List Nat} (hw : goodDigits w) : 0 < (wordMat w).d := by
  induction w using List.reverseRecOn with
  | nil => decide
  | append_singleton w k ih =>
    have hk := (hw k (by simp)).1
    have H := ih (fun n hn => hw n (List.mem_append_left _ hn))
    rw [wordMat_snoc]
    change 0 < (wordMat w).c+k*(wordMat w).d
    exact Nat.zero_lt_of_lt (Nat.add_lt_add_left (Nat.mul_pos (by omega) H) _)

theorem mat_det (w : List Nat) :
    ((wordMat w).a : ℤ)*(wordMat w).d-(wordMat w).b*(wordMat w).c =
      (-1:ℤ)^w.length := by
  induction w using List.reverseRecOn with
  | nil => decide
  | append_singleton w k ih =>
    rw [wordMat_snoc]
    simp only [MatStep,Nat.cast_add,Nat.cast_mul,List.length_append,List.length_singleton,pow_succ]
    calc
      ((wordMat w).b : ℤ)*((wordMat w).c+k*(wordMat w).d) -
        ((wordMat w).a+k*(wordMat w).b)*(wordMat w).d =
          -(((wordMat w).a : ℤ)*(wordMat w).d-(wordMat w).b*(wordMat w).c) := by ring
      _ = _ := by rw [ih]; ring

theorem mat_shape {w : List Nat} (hw : goodDigits w) :
    ((wordMat w).c : ℝ)/(wordMat w).d = wordImage w.reverse 0 := by
  induction w using List.reverseRecOn with
  | nil => norm_num [wordMat,wordImage]
  | append_singleton w k ih =>
    have hw' : goodDigits w := fun n hn => hw n (List.mem_append_left _ hn)
    have hk : (0:ℝ) < k := by exact_mod_cast (show 0 < k by have := (hw k (by simp)).1; omega)
    have hd : (0:ℝ) < (wordMat w).d := by exact_mod_cast mat_den_pos hw'
    have hc : (0:ℝ) ≤ (wordMat w).c := by positivity
    have hp : 0 < (wordMat w).c+(k:ℝ)*(wordMat w).d := by positivity
    have hq : 0 < (k:ℝ)+(wordMat w).c/(wordMat w).d := by positivity
    rw [wordMat_snoc,List.reverse_append,List.reverse_singleton]
    simp only [List.singleton_append,wordImage,MatStep,Nat.cast_add,Nat.cast_mul,← ih hw']
    field_simp [hd.ne',hp.ne',hq.ne'] <;> ring

theorem word_mobius {w : List Nat} (hw : goodDigits w) {x : ℝ} (hx : 0 ≤ x) :
    wordImage w x = mobius (wordMat w).a (wordMat w).b (wordMat w).c (wordMat w).d x := by
  induction w using List.reverseRecOn generalizing x with
  | nil => simp [wordMat,wordImage,mobius]
  | append_singleton w k ih =>
    have hw' : goodDigits w := fun n hn => hw n (List.mem_append_left _ hn)
    have hk : (0:ℝ) < k := by exact_mod_cast (show 0 < k by have := (hw k (by simp)).1; omega)
    have hd : (0:ℝ) < (wordMat w).d := by exact_mod_cast mat_den_pos hw'
    have hc : (0:ℝ) ≤ (wordMat w).c := by positivity
    have h1 : 0 < (k:ℝ)+x := by positivity
    have h2 : 0 < (wordMat w).c*(1/((k:ℝ)+x))+(wordMat w).d := by positivity
    have h3 : 0 < (wordMat w).d*x+((wordMat w).c+(k:ℝ)*(wordMat w).d) := by positivity
    rw [wordImage_append,wordMat_snoc]
    simp only [wordImage,MatStep,Nat.cast_add,Nat.cast_mul]
    rw [ih hw' (by positivity)]
    unfold mobius
    field_simp [h1.ne',h2.ne',h3.ne'] <;> ring

theorem word_det_nonzero (w : List Nat) :
    ((wordMat w).a:ℝ)*(wordMat w).d-(wordMat w).b*(wordMat w).c ≠ 0 := by
  have h : ((wordMat w).a:ℝ)*(wordMat w).d-(wordMat w).b*(wordMat w).c =
    (-1:ℝ)^w.length := by exact_mod_cast mat_det w
  rw [h]
  exact pow_ne_zero _ (by norm_num)

theorem normalized_word {w : List Nat} (hw : goodDigits w)
    {m M x : ℝ} (hm : 0 ≤ m) (hmx : m ≤ x) (hxM : x ≤ M) (hmM : m < M) :
    (wordImage w x-wordImage w m)/(wordImage w M-wordImage w m) =
      AdaptiveWidthGeometry.coord m M (wordImage w.reverse 0) x := by
  rw [word_mobius hw (hm.trans hmx),word_mobius hw hm,word_mobius hw (hm.trans (hmx.trans hxM)),
    ← mat_shape hw]
  exact normalized_mobius (by positivity) (by exact_mod_cast mat_den_pos hw)
    hm hmx hxM hmM (word_det_nonzero w)

theorem word_difference {w : List Nat} (hw : goodDigits w)
    {u v : ℝ} (hu : 0 ≤ u) (hv : 0 ≤ v) :
    wordImage w v - wordImage w u = (-1:ℝ)^w.length*(v-u)/
      (((wordMat w).c*u+(wordMat w).d)*((wordMat w).c*v+(wordMat w).d)) := by
  have hd : (0:ℝ) < (wordMat w).d := by exact_mod_cast mat_den_pos hw
  have hc : (0:ℝ) ≤ (wordMat w).c := by positivity
  have h1 : (wordMat w).c*u+(wordMat w).d ≠ (0:ℝ) := ne_of_gt (by positivity)
  have h2 : (wordMat w).c*v+(wordMat w).d ≠ (0:ℝ) := ne_of_gt (by positivity)
  have he : ((wordMat w).a:ℝ)*(wordMat w).d-(wordMat w).b*(wordMat w).c =
      (-1:ℝ)^w.length := by exact_mod_cast mat_det w
  rw [word_mobius hw hu,word_mobius hw hv,mobius_diff h1 h2,he]

theorem word_diff_nonzero {w : List Nat} (hw : goodDigits w)
    {m M : ℝ} (hm : 0 ≤ m) (h : m < M) :
    wordImage w M-wordImage w m ≠ 0 := by
  have hd : (0:ℝ) < (wordMat w).d := by exact_mod_cast mat_den_pos hw
  have hc : (0:ℝ) ≤ (wordMat w).c := by positivity
  have hM := hm.trans h.le
  have h1 : (wordMat w).c*m+(wordMat w).d ≠ (0:ℝ) := ne_of_gt (by positivity)
  have h2 : (wordMat w).c*M+(wordMat w).d ≠ (0:ℝ) := ne_of_gt (by positivity)
  rw [word_difference hw hm hM]
  exact div_ne_zero (mul_ne_zero (pow_ne_zero _ (by norm_num)) (sub_ne_zero.mpr h.ne')) (mul_ne_zero h1 h2)

theorem normalized_width_ratio {w : List Nat} (hw : goodDigits w)
    {m M u v : ℝ} (hm : 0 ≤ m) (hmu : m ≤ u) (huv : u ≤ v) (hvM : v ≤ M) (hmM : m < M) :
    |wordImage w v-wordImage w u| / |wordImage w M-wordImage w m| =
      AdaptiveWidthGeometry.coord m M (wordImage w.reverse 0) v -
      AdaptiveWidthGeometry.coord m M (wordImage w.reverse 0) u := by
  have H1 := normalized_word hw hm hmu (huv.trans hvM) hmM
  have H2 := normalized_word hw hm (hmu.trans huv) hvM hmM
  have H : (wordImage w v-wordImage w u)/(wordImage w M-wordImage w m) =
      AdaptiveWidthGeometry.coord m M (wordImage w.reverse 0) v -
        AdaptiveWidthGeometry.coord m M (wordImage w.reverse 0) u := by
    rw [← H2,← H1,← sub_div]
    congr 1
    ring
  have hr : 0 ≤ wordImage w.reverse 0 := by
    apply (wordImage_in_unit (w := w.reverse) ?_ (by norm_num)).1
    intro d hd
    exact hw d (List.mem_reverse.mp hd)
  have hn : 0 ≤ AdaptiveWidthGeometry.coord m M (wordImage w.reverse 0) v -
      AdaptiveWidthGeometry.coord m M (wordImage w.reverse 0) u := by
    rw [coord_width hm hmu huv hmM hr]
    exact mul_nonneg (mul_nonneg (div_nonneg (sub_nonneg.mpr huv) (sub_nonneg.mpr hmM.le))
      (factor_nonneg (hm.trans (hmu.trans (huv.trans hvM))) (hm.trans (hmu.trans huv)) hr))
      (factor_nonneg hm (hm.trans hmu) hr)
  rw [← abs_div,H,abs_of_nonneg hn]

theorem walk_good_digits {i j : Nat} {v : List Nat} (h : walk i v = some j) : goodDigits v := by
  induction v generalizing i j with
  | nil => simp [goodDigits]
  | cons d ds ih =>
    change (edge i d).bind (fun k => walk k ds) = some j at h
    cases he : edge i d with
    | none => simp [he] at h
    | some k =>
      have hd : i < sides.size ∧ 1 ≤ d ∧ d ≤ 3 := by
        unfold edge ExactTailChart.edge at he
        split at he
        · assumption
        · contradiction
      intro n hn
      rcases List.mem_cons.mp hn with rfl|hn
      · exact hd.2
      · exact ih (by simpa [he] using h) n hn

theorem legal_good_digits {i j : Nat} {w : List Nat} (h : legal i w j = true) : goodDigits w := by
  unfold legal at h
  split at h
  · contradiction
  · rename_i k hk
    exact walk_good_digits hk

/-- The physical width ratio after appending the selected word is exactly
the normalized geometric width ratio certified by the finite table. -/
theorem word_width_update {w v : List Nat} {i j : Nat} (hw : goodDigits w) (hi : i < 42)
    (hj : j < 42) (hl : legal i v j = true) :
    widthOf (w++v) j / widthOf w i =
      (actualAxis i v j (wordImage w.reverse 0)).2 -
      (actualAxis i v j (wordImage w.reverse 0)).1 := by
  have h := endpoint_order hi
  have h' := endpoint_order hj
  have hmM : exactLo i < exactHi i := by linarith [uniform_state_gap i hi]
  have hMin := legal_word_hull hi hl (x := exactLo j) ⟨le_rfl,h'.2.1⟩
  have hMax := legal_word_hull hi hl (x := exactHi j) ⟨h'.2.1,le_rfl⟩
  have hm := h.1
  have hv := legal_good_digits hl
  have Hmono : (wordImage v (exactLo j) ≤ wordImage v (exactHi j) ∧ v.length%2=0) ∨
      (wordImage v (exactHi j) ≤ wordImage v (exactLo j) ∧ v.length%2≠0) := by
    have hd := word_difference hv h'.1 (h'.1.trans h'.2.1) (u := exactLo j) (v := exactHi j)
    have hp : (0:ℝ) < (wordMat v).d := by exact_mod_cast mat_den_pos hv
    have hq : (0:ℝ) ≤ (wordMat v).c := by positivity
    have hL0 : 0 ≤ exactLo j := h'.1
    have hH0 : 0 ≤ exactHi j := h'.1.trans h'.2.1
    have hGap : 0 ≤ exactHi j-exactLo j := sub_nonneg.mpr h'.2.1
    have hpos : 0 ≤ ((wordMat v).c*exactLo j+(wordMat v).d)*
        ((wordMat v).c*exactHi j+(wordMat v).d) := by positivity
    by_cases he : v.length%2=0
    · left
      refine ⟨sub_nonneg.mp ?_,he⟩
      rw [hd,show (-1:ℝ)^v.length=1 by
        obtain ⟨k,hk⟩ : ∃ k : Nat, v.length=2*k := ⟨v.length/2,by omega⟩
        rw [hk,pow_mul]; norm_num]
      exact div_nonneg (mul_nonneg (by norm_num) hGap) hpos
    · right
      refine ⟨sub_nonpos.mp ?_,he⟩
      rw [hd,show (-1:ℝ)^v.length=(-1) by
        obtain ⟨k,hk⟩ : ∃ k : Nat, v.length=2*k+1 := ⟨v.length/2,by omega⟩
        rw [hk,pow_succ,pow_mul]; norm_num]
      exact div_nonpos_of_nonpos_of_nonneg (mul_nonpos_of_nonpos_of_nonneg (by norm_num) (sub_nonneg.mpr h'.2.1)) hpos
  unfold widthOf actualAxis actualChild AdaptiveBudPacket.actualChild
  simp only [wordImage_append]
  rcases Hmono with ⟨hle,he⟩|⟨hle,he⟩
  · simp only [he,if_true]
    exact normalized_width_ratio hw hm hMin.1 hle hMax.2 hmM
  · simp only [he,if_false]
    rw [abs_sub_comm (wordImage w _) (wordImage w _)]
    exact normalized_width_ratio hw hm hMax.1 hle hMin.2 hmM

#print axioms normalized_width_ratio
#print axioms word_width_update
#print axioms mat_shape
#print axioms normalized_word
end Berstein.AdaptiveHazelTraceCheck
