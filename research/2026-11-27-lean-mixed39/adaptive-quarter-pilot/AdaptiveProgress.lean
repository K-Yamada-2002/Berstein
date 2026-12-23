import AdaptiveMoreRows

namespace Berstein.AdaptiveQuarter
open List Filter
open scoped Topology

private theorem denom_shape_bound (w : List Nat) (hw : ∀ d ∈ w, 0 < d) :
    let (_,_,c,d) := wordMatrix w
    c ≤ d ∧ w.length+1 ≤ c+d := by
  induction w using List.reverseRecOn with
  | nil => decide
  | append_singleton w j ih =>
    have hp : 0 < j := hw j (by simp)
    have hw' : ∀ d ∈ w, 0 < d := fun d hd => hw d (List.mem_append_left _ hd)
    have hi := ih hw'
    have dd := wordMatrix_den_pos w hw'
    rw [wordMatrix_snoc]
    rcases h : wordMatrix w with ⟨a,b,c,d⟩
    simp only [h] at hi dd
    dsimp
    have hmul : d ≤ j*d := by simpa using Nat.mul_le_mul_right d hp
    simp only [List.length_append,List.length_singleton]
    omega

theorem anchorDen_length (w : List Nat) (hw : ∀ d ∈ w, 0 < d) {x : ℝ} (hx : 0 ≤ x) :
    (w.length : ℝ)+1 ≤ 2*anchorDen w x := by
  have hi := denom_shape_bound w hw
  unfold anchorDen
  rcases h : wordMatrix w with ⟨a,b,c,d⟩
  simp only [h] at hi
  have h1 : (c : ℝ) ≤ d := by exact_mod_cast hi.1
  have h2 : (w.length : ℝ)+1 ≤ (c : ℝ)+d := by exact_mod_cast hi.2
  dsimp
  nlinarith [mul_nonneg (Nat.cast_nonneg c) hx]

theorem anchorDen_positive (w : List Nat) (hw : ∀ d ∈ w, 0 < d) {x : ℝ} (hx : 0 ≤ x) :
    0 < anchorDen w x := by
  have h := anchorDen_length w hw hx
  linarith [Nat.cast_nonneg (α := ℝ) w.length]

/-- Every successive checked move appends at least one digit total. With
a fixed bound on the derivative ratio, total length growth consequently
forces both actual continuant denominators to infinity, even if there
are identity moves on one side. -/
theorem growing_balanced_denominators (l r : Nat → List Nat) (x y : Nat → ℝ)
    (hl : ∀ n d, d ∈ l n → 0 < d) (hr : ∀ n d, d ∈ r n → 0 < d)
    (hx : ∀ n, 0 ≤ x n) (hy : ∀ n, 0 ≤ y n)
    (hg : ∀ n, n ≤ (l n).length+(r n).length) {K : ℝ} (hK : 1 ≤ K)
    (hlo : ∀ n, 1/K^2 ≤ (anchorDen (l n) (x n))^2/(anchorDen (r n) (y n))^2)
    (hhi : ∀ n, (anchorDen (l n) (x n))^2/(anchorDen (r n) (y n))^2 ≤ K^2) :
    Tendsto (fun n => anchorDen (l n) (x n)) atTop atTop ∧
    Tendsto (fun n => anchorDen (r n) (y n)) atTop atTop := by
  have H (n : Nat) :
      (n : ℝ) ≤ 2*(K+1)*anchorDen (l n) (x n) ∧
      (n : ℝ) ≤ 2*(K+1)*anchorDen (r n) (y n) := by
    let a := anchorDen (l n) (x n)
    let b := anchorDen (r n) (y n)
    have ha : 0 < a := anchorDen_positive _ (hl n) (hx n)
    have hb : 0 < b := anchorDen_positive _ (hr n) (hy n)
    have hk : 0 < K := by linarith
    have H1 : a ≤ K*b := by
      apply le_of_sq_le_sq _ (mul_pos hk hb).le
      have h := (div_le_iff₀ (sq_pos_of_pos hb)).mp (hhi n)
      change a^2 ≤ K^2*b^2 at h
      nlinarith
    have H2 : b ≤ K*a := by
      apply le_of_sq_le_sq _ (mul_pos hk ha).le
      have h := (div_le_div_iff₀ (sq_pos_of_pos hk) (sq_pos_of_pos hb)).mp (hlo n)
      change 1*b^2 ≤ a^2*K^2 at h
      nlinarith
    have h := anchorDen_length (l n) (hl n) (hx n)
    have h' := anchorDen_length (r n) (hr n) (hy n)
    have h0 : (n : ℝ) ≤ ((l n).length : ℝ)+((r n).length : ℝ) := by exact_mod_cast hg n
    change (n : ℝ) ≤ 2*(K+1)*a ∧ (n : ℝ) ≤ 2*(K+1)*b
    constructor <;> linarith
  have hc : 0 < 2*(K+1) := by linarith
  have lim (f : Nat → ℝ) (h : ∀ n : Nat, (n : ℝ) ≤ 2*(K+1)*f n) :
      Tendsto f atTop atTop := by
    apply tendsto_atTop.2
    intro v
    obtain ⟨N,hn⟩ := exists_nat_gt (2*(K+1)*v)
    apply eventually_atTop.2
    refine ⟨N,fun n hn' => ?_⟩
    have hnn : (N : ℝ) ≤ n := by exact_mod_cast hn'
    exact le_of_lt (lt_of_mul_lt_mul_left (hn.trans_le (hnn.trans (h n))) hc.le)
  exact ⟨lim _ (fun n => (H n).1),lim _ (fun n => (H n).2)⟩

theorem growing_balanced_scales (l r : Nat → List Nat) (x y : Nat → ℝ)
    (hl : ∀ n d, d ∈ l n → 0 < d) (hr : ∀ n d, d ∈ r n → 0 < d)
    (hx : ∀ n, 0 ≤ x n) (hy : ∀ n, 0 ≤ y n)
    (hg : ∀ n, n ≤ (l n).length+(r n).length) {K : ℝ} (hK : 1 ≤ K)
    (hlo : ∀ n, 1/K^2 ≤ (anchorDen (l n) (x n))^2/(anchorDen (r n) (y n))^2)
    (hhi : ∀ n, (anchorDen (l n) (x n))^2/(anchorDen (r n) (y n))^2 ≤ K^2) :
    Tendsto (fun n => (1/(anchorDen (l n) (x n))^2) + (1/(anchorDen (r n) (y n))^2)) atTop (𝓝 0) := by
  obtain ⟨ha,hb⟩ := growing_balanced_denominators l r x y hl hr hx hy hg hK hlo hhi
  simpa [one_div, inv_pow] using
    ((tendsto_inv_atTop_zero.comp ha).pow 2).add ((tendsto_inv_atTop_zero.comp hb).pow 2)

#print axioms anchorDen_length
#print axioms growing_balanced_scales
theorem adaptive_ratio_uniform {k : ℤ} {t : ℝ}
    (hk : -155 ≤ k ∧ k < 155)
    (ht : t ∈ Set.Icc (rho ^ (4*k)) (rho ^ (4*(k+1)))) :
    1 / (5 : ℝ)^2 ≤ t ∧ t ≤ (5 : ℝ)^2 := by
  have a := cut_lower (-620) (1/25) (by decide +kernel)
  have b := cut_upper 620 25 (by decide +kernel) (by decide +kernel)
  norm_num at a b
  have h1 : rho ^ (-620 : ℤ) ≤ rho ^ (4*k) :=
    zpow_le_zpow_right₀ rho_one (by omega)
  have h2 : rho ^ (4*(k+1)) ≤ rho ^ (620 : ℤ) :=
    zpow_le_zpow_right₀ rho_one (by omega)
  norm_num
  exact ⟨a.trans (h1.trans ht.1), ht.2.trans (h2.trans b)⟩

theorem adaptive_path_scales (l r : Nat → List Nat) (x y : Nat → ℝ) (k : Nat → ℤ)
    (hl : ∀ n d, d ∈ l n → 0 < d) (hr : ∀ n d, d ∈ r n → 0 < d)
    (hx : ∀ n, 0 ≤ x n) (hy : ∀ n, 0 ≤ y n)
    (he : ∀ n : Nat, ∃ a b : List Nat, l (n+1) = l n++a ∧ r (n+1) = r n++b ∧
      0 < a.length+b.length)
    (hk : ∀ n, -155 ≤ k n ∧ k n < 155)
    (ht : ∀ n, (anchorDen (l n) (x n))^2/(anchorDen (r n) (y n))^2
      ∈ Set.Icc (rho^(4*k n)) (rho^(4*(k n+1)))) :
    Tendsto (fun n => (1/(anchorDen (l n) (x n))^2) + (1/(anchorDen (r n) (y n))^2)) atTop (𝓝 0) := by
  have hlen (n : Nat) : n ≤ (l n).length+(r n).length := by
    induction n with
    | zero => omega
    | succ n ih =>
      obtain ⟨a,b,ha,hb,h⟩ := he n
      rw [ha,hb,List.length_append,List.length_append]
      omega
  exact growing_balanced_scales l r x y hl hr hx hy hlen (K := 5) (by norm_num)
    (fun n => (adaptive_ratio_uniform (hk n) (ht n)).1)
    (fun n => (adaptive_ratio_uniform (hk n) (ht n)).2)

#print axioms adaptive_path_scales
private theorem wordMatrix_det (w : List Nat) :
    let (a,b,c,d) := wordMatrix w
    (a : ℝ)*d-b*c = (-1 : ℝ)^w.length := by
  induction w using List.reverseRecOn with
  | nil => norm_num [wordMatrix]
  | append_singleton w j ih =>
    rw [wordMatrix_snoc,List.length_append,List.length_singleton,pow_succ]
    rcases e : wordMatrix w with ⟨a,b,c,d⟩
    simp only [e] at ih
    dsimp
    push_cast
    nlinarith [ih]

theorem prefixValue_by_matrix (w : List Nat) (hw : ∀ d ∈ w, 0 < d)
    {x : ℝ} (hx : 0 ≤ x) :
    let (a,b,c,d) := wordMatrix w
    prefixValue w x = (a*x+b)/(c*x+d) := by
  induction w using List.reverseRecOn generalizing x with
  | nil => simp [wordMatrix,prefixValue]
  | append_singleton w j ih =>
    have hw' : ∀ d ∈ w, 0 < d := fun d hd => hw d (List.mem_append_left _ hd)
    have hj : 0 < j := hw j (by simp)
    have hh : (0 : ℝ)<x+j := add_pos_of_nonneg_of_pos hx (by exact_mod_cast hj)
    have hx' : 0 ≤ (1:ℝ)/(x+j) := by positivity
    have h := ih hw' hx'
    have hd := wordMatrix_den_pos w hw'
    rw [wordMatrix_snoc,prefixValue_append]
    rcases e : wordMatrix w with ⟨a,b,c,d⟩
    simp only [e] at h hd
    dsimp
    simp only [prefixValue]
    rw [h]
    push_cast
    have hd' : (0:ℝ)<d := by exact_mod_cast hd
    have p : (0 : ℝ) < c*(1/(x+j))+d := by positivity
    have q : (0 : ℝ) < d*x+(c+j*d) := by positivity
    field_simp [hh.ne',p.ne',q.ne']; ring

theorem prefix_width_anchor (w : List Nat) (hw : ∀ d ∈ w, 0 < d)
    {x y z : ℝ} (hx : x ∈ Set.Icc (0:ℝ) 1) (hy : y ∈ Set.Icc (0:ℝ) 1)
    (hz : z ∈ Set.Icc (0:ℝ) 1) :
    |prefixValue w x-prefixValue w y| ≤ 4/(anchorDen w z)^2 := by
  have hm := denom_shape_bound w hw
  have hd := wordMatrix_den_pos w hw
  have ht := wordMatrix_det w
  have h := prefixValue_by_matrix w hw hx.1
  have h' := prefixValue_by_matrix w hw hy.1
  unfold anchorDen
  rcases e : wordMatrix w with ⟨a,b,c,d⟩
  simp only [e] at hm hd ht h h'
  dsimp
  have dpos : (0:ℝ)<d := by exact_mod_cast hd
  have c0 : (0:ℝ)≤c := Nat.cast_nonneg _
  have cd : (c:ℝ)≤d := by exact_mod_cast hm.1
  have den (u : ℝ) (hu : 0 ≤ u) : 0 < (c:ℝ)*u+d :=
    add_pos_of_nonneg_of_pos (mul_nonneg c0 hu) dpos
  rw [h,h']
  have eq : ((a:ℝ)*x+b)/((c:ℝ)*x+d)-((a:ℝ)*y+b)/((c:ℝ)*y+d) =
      (((a:ℝ)*d-b*c)*(x-y))/(((c:ℝ)*x+d)*((c:ℝ)*y+d)) := by
    rw [div_sub_div _ _ (den x hx.1).ne' (den y hy.1).ne']
    congr 1
    ring
  rw [eq,abs_div,abs_mul,ht,abs_pow,abs_neg,abs_one,one_pow,one_mul,
    abs_of_pos (mul_pos (den x hx.1) (den y hy.1))]
  have hxy : |x-y| ≤ 1 := abs_le.mpr ⟨by linarith [hx.1,hy.2],by linarith [hy.1,hx.2]⟩
  have hf : (d:ℝ)^2 ≤ ((c:ℝ)*x+d)*((c:ℝ)*y+d) := by
    nlinarith [mul_nonneg c0 hx.1,mul_nonneg c0 hy.1,
      mul_nonneg (mul_nonneg c0 hx.1) (mul_nonneg c0 hy.1)]
  have hzz : ((c:ℝ)*z+d)^2 ≤ 4*(d:ℝ)^2 := by
    have hcd : (c:ℝ)*z+d ≤ 2*d := by nlinarith [mul_le_mul_of_nonneg_left hz.2 c0]
    nlinarith [pow_le_pow_left₀ (den z hz.1).le hcd 2]
  calc
    _ ≤ 1/(d:ℝ)^2 := div_le_div₀ (by norm_num) hxy (sq_pos_of_pos dpos) hf
    _ ≤ _ := (div_le_div_iff₀ (sq_pos_of_pos dpos) (sq_pos_of_pos (den z hz.1))).mpr (by simpa using hzz)

#print axioms prefix_width_anchor
/-- Once a closed certificate produces indefinitely progressing, ratio-bounded
literal prefixes, the actual pair-cylinder widths tend to zero. -/
theorem adaptive_cylinder_shrinks (l r : Nat → List Nat) (x y : Nat → ℝ) (k : Nat → ℤ)
    (hl : ∀ n d, d ∈ l n → 0 < d) (hr : ∀ n d, d ∈ r n → 0 < d)
    (hx : ∀ n, x n ∈ Set.Icc (0:ℝ) 1) (hy : ∀ n, y n ∈ Set.Icc (0:ℝ) 1)
    (he : ∀ n : Nat, ∃ a b : List Nat, l (n+1) = l n++a ∧ r (n+1) = r n++b ∧
      0 < a.length+b.length)
    (hk : ∀ n, -155 ≤ k n ∧ k n < 155)
    (ht : ∀ n, (anchorDen (l n) (x n))^2/(anchorDen (r n) (y n))^2
      ∈ Set.Icc (rho^(4*k n)) (rho^(4*(k n+1))))
    {ε : ℝ} (hε : 0 < ε) :
    ∀ᶠ n in atTop, ∀ a b c d : ℝ, a ∈ Set.Icc (0:ℝ) 1 → b ∈ Set.Icc (0:ℝ) 1 →
      c ∈ Set.Icc (0:ℝ) 1 → d ∈ Set.Icc (0:ℝ) 1 →
      |(prefixValue (l n) a + prefixValue (r n) c) -
       (prefixValue (l n) b + prefixValue (r n) d)| < ε := by
  have ht' := adaptive_path_scales l r x y k hl hr (fun n => (hx n).1) (fun n => (hy n).1) he hk ht
  have he' := ht'.eventually (gt_mem_nhds (show 0 < ε/4 by linarith))
  filter_upwards [he'] with n hn a b c d ha hb hc hd
  have h1 := prefix_width_anchor _ (hl n) ha hb (hx n)
  have h2 := prefix_width_anchor _ (hr n) hc hd (hy n)
  have hh := abs_add_le (prefixValue (l n) a - prefixValue (l n) b)
        (prefixValue (r n) c - prefixValue (r n) d)
  rw [show prefixValue (l n) a + prefixValue (r n) c - (prefixValue (l n) b + prefixValue (r n) d) =
    (prefixValue (l n) a - prefixValue (l n) b) +
      (prefixValue (r n) c - prefixValue (r n) d) by ring]
  apply lt_of_le_of_lt hh
  change 1 / (anchorDen (l n) (x n))^2 + 1 / (anchorDen (r n) (y n))^2 < ε/4 at hn
  rw [div_eq_mul_inv] at h1 h2
  rw [one_div,one_div] at hn
  linarith

#print axioms adaptive_cylinder_shrinks
end Berstein.AdaptiveQuarter
