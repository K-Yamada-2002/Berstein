import AdaptiveQuarter

namespace Berstein.AdaptiveGrid
open Berstein.AdaptiveQuarter

structure Grid where
  n : ℕ
  positive : 0 < n
  root : ℝ
  root_pos : 0 < root
  root_pow : root ^ n = (pitch : ℝ)

noncomputable def quarter : Grid := ⟨4, by decide, rho, rho_pos, rho_four⟩

noncomputable def oct : Grid := ⟨8, by decide, Real.sqrt rho, Real.sqrt_pos.2 rho_pos, by
  rw [show (8 : ℕ) = 2 * 4 by decide, pow_mul, Real.sq_sqrt rho_pos.le, rho_four]⟩

noncomputable def sixteenth : Grid := ⟨16, by decide, Real.sqrt oct.root,
  Real.sqrt_pos.2 oct.root_pos, by
  rw [show (16 : ℕ) = 2 * 8 by decide, pow_mul, Real.sq_sqrt oct.root_pos.le]
  exact oct.root_pow⟩

variable (g : Grid)
theorem grid_pow (e : ℤ) : (g.root ^ e) ^ g.n = ((pitch ^ e : ℚ) : ℝ) := by
  calc
    _ = (g.root ^ e) ^ (g.n : ℤ) := (zpow_natCast _ g.n).symm
    _ = g.root ^ (e * g.n) := (zpow_mul _ _ _).symm
    _ = g.root ^ ((g.n : ℤ) * e) := by rw [mul_comm e]
    _ = (g.root ^ (g.n : ℤ)) ^ e := zpow_mul _ _ _
    _ = _ := by rw [zpow_natCast,
                    g.root_pow, Rat.cast_zpow]

@[simp] theorem originalEndpoint (k : ℤ) :
    g.root ^ ((g.n : ℤ) * k) = ((pitch ^ k : ℚ) : ℝ) := by
  rw [zpow_mul, zpow_natCast, g.root_pow, Rat.cast_zpow]

theorem cut_lower (e : ℤ) (d : ℚ) (h : d ^ g.n ≤ pitch ^ e) :
    (d : ℝ) ≤ g.root ^ e := by
  apply le_of_pow_le_pow_left₀ (n := g.n) (Nat.ne_of_gt g.positive) (zpow_pos g.root_pos e).le
  rw [grid_pow g]
  exact_mod_cast h

theorem cut_upper (e : ℤ) (d : ℚ) (hd : 0 ≤ d)
    (h : pitch ^ e ≤ d ^ g.n) : g.root ^ e ≤ (d : ℝ) := by
  apply le_of_pow_le_pow_left₀ (n := g.n) (Nat.ne_of_gt g.positive) (by exact_mod_cast hd)
  rw [grid_pow g]
  exact_mod_cast h

theorem exact_shift (a s : ℤ) : g.root ^ a = g.root ^ (a - s) * g.root ^ s := by
  rw [← zpow_add₀ g.root_pos.ne']
  congr 1
  omega

/-- A ratio bound from the derivative multipliers and the two shift enclosures. -/
theorem ratio_sound (s t a d : ℤ) {r x y xL xU yL yU l u : ℝ}
    (hr : r ∈ Set.Icc (g.root ^ s) (g.root ^ t))
    (hx : x ∈ Set.Icc xL xU) (hy : y ∈ Set.Icc yL yU)
    (hxL : 0 < xL) (hlo : g.root ^ (a - s) ≤ l) (hhi : u ≤ g.root ^ (d - t))
    (hprodlo : l * xU ≤ yL) (hprodhi : yU ≤ u * xL) :
    r * (y / x) ∈ Set.Icc (g.root ^ a) (g.root ^ d) := by
  have xPos : 0 < x := hxL.trans_le hx.1
  have lower : g.root ^ (a - s) * x ≤ y :=
    (mul_le_mul hlo hx.2 xPos.le ((zpow_pos g.root_pos _).le.trans hlo)).trans
      (hprodlo.trans hy.1)
  have upper : y ≤ g.root ^ (d - t) * x :=
    hy.2.trans (hprodhi.trans (mul_le_mul hhi hx.1 hxL.le (zpow_pos g.root_pos _).le))
  constructor
  · calc
      g.root ^ a = g.root ^ (a - s) * g.root ^ s := exact_shift g a s
      _ ≤ y / x * r := mul_le_mul ((le_div_iff₀ xPos).2 lower) hr.1
        (zpow_pos g.root_pos s).le ((zpow_pos g.root_pos _).le.trans ((le_div_iff₀ xPos).2 lower))
      _ = _ := mul_comm _ _
  · calc
      r * (y / x) ≤ g.root ^ t * g.root ^ (d - t) :=
        mul_le_mul hr.2 ((div_le_iff₀ xPos).2 upper)
          ((zpow_pos g.root_pos _).le.trans (((le_div_iff₀ xPos).2 lower)))
          (zpow_pos g.root_pos t).le
      _ = g.root ^ d := by rw [mul_comm, ← exact_shift g]

def productCheck (h : Hop) (s t : ℤ) : Bool :=
  decide (0 < h.xL) &&
  decide (0 ≤ h.shiftLo) &&
  decide (pitch ^ ((g.n : ℤ)*h.a-s) ≤ dy h.shiftLo ^ g.n) &&
  decide (dy h.shiftHi ^ g.n ≤ pitch ^ ((g.n : ℤ)*(h.b+1)-t)) &&
  decide (dy h.shiftLo * dy h.xU ≤ dy h.yL) &&
  decide (dy h.yU ≤ dy h.shiftHi * dy h.xL)

theorem product_sound (h : Hop) {s t : ℤ} (hc : productCheck g h s t = true)
    {r x y : ℝ} (hr : r ∈ Set.Icc (g.root ^ s) (g.root ^ t))
    (hx : x ∈ Set.Icc (dy h.xL : ℝ) (dy h.xU : ℝ))
    (hy : y ∈ Set.Icc (dy h.yL : ℝ) (dy h.yU : ℝ)) :
    r * (y / x) ∈ Set.Icc (g.root ^ ((g.n : ℤ)*h.a)) (g.root ^ ((g.n : ℤ)*(h.b+1))) := by
  simp only [productCheck, Bool.and_eq_true, decide_eq_true_eq] at hc
  obtain ⟨⟨⟨⟨⟨hxL, hl⟩, hlo⟩, hhi⟩, hprodlo⟩, hprodhi⟩ := hc
  have hxLP : (0 : ℚ) < dy h.xL := div_pos (by exact_mod_cast hxL) (by norm_num [unit])
  have hloP : (0 : ℚ) ≤ dy h.shiftLo :=
    div_nonneg (by exact_mod_cast hl) (by norm_num [unit])
  exact ratio_sound g s t ((g.n : ℤ)*h.a) ((g.n : ℤ)*(h.b+1)) hr hx hy
    (by exact_mod_cast hxLP) (cut_upper g _ _ hloP hlo) (cut_lower g _ _ hhi)
    (by exact_mod_cast hprodlo) (by exact_mod_cast hprodhi)

def cutCheck (p : Piece) : Bool :=
  decide (0 ≤ p.u) &&
  decide (dy p.l ^ g.n ≤ pitch ^ p.s) &&
  decide (pitch ^ p.t ≤ dy p.u ^ g.n)

structure Shape where
  states : Nat
  width : Int
  atoms : Nat

/-- Only the finite index domain is checked here. The contents must still be
authenticated against the fixed symbolic graph and bitmap. -/
def maskCheck (c : Shape) (h : Hop) : Bool :=
  decide (h.lg < c.states ∧ h.rg < c.states ∧ -c.width ≤ h.a ∧ h.a ≤ h.b ∧ h.b < c.width) &&
  decide (h.first < h.stop ∧ h.stop ≤ c.atoms) &&
  decide (h.masks.length = (h.b + 1 - h.a).toNat) &&
  h.masks.all (fun m => ((List.range (h.stop-h.first)).all
    (fun i => m.testBit (h.first+i))))

variable (c : Shape)

def check (p : Piece) : Bool :=
  cutCheck g p && !p.hops.isEmpty &&
    p.hops.all (fun h => productCheck g h p.s p.t && maskCheck c h) &&
    p.bounds.all (Aff.ok (dy p.l) (dy p.u))

theorem cover (p : Piece) (hc : check g c p = true)
    {r a b : ℝ} (hr : r ∈ Set.Icc (g.root ^ p.s) (g.root ^ p.t))
    {bands : List (ℝ × ℝ)} (hsize : bands.length = p.hops.length)
    (hmodel : localBounds a b bands p.bounds r) :
    ∀ z ∈ Set.Icc a b, ∃ I ∈ bands, z ∈ Set.Icc I.1 I.2 := by
  simp only [check, Bool.and_eq_true] at hc
  obtain ⟨⟨⟨hcuts, hnonempty⟩, _⟩, hok⟩ := hc
  simp only [cutCheck, Bool.and_eq_true, decide_eq_true_eq] at hcuts
  obtain ⟨⟨hu, hl⟩, ht⟩ := hcuts
  have h0 : (0 : ℚ) ≤ dy p.u := div_nonneg (by exact_mod_cast hu) (by norm_num [unit])
  have hr' : r ∈ Set.Icc (dy p.l : ℝ) (dy p.u : ℝ) :=
    ⟨(cut_lower g _ _ hl).trans hr.1, hr.2.trans (cut_upper g _ _ h0 ht)⟩
  have hn : bands ≠ [] := by
    intro ie
    cases ie
    have hnil : p.hops = [] := List.length_eq_zero_iff.mp hsize.symm
    simp [hnil] at hnonempty
  intro z hz
  exact chain_sound hr' hok hmodel z hz (Or.inr hn)

theorem hop_ratio (p : Piece) (hc : check g c p = true) {h : Hop} (hm : h ∈ p.hops)
    {r x y : ℝ} (hr : r ∈ Set.Icc (g.root ^ p.s) (g.root ^ p.t))
    (hx : x ∈ Set.Icc (dy h.xL : ℝ) (dy h.xU : ℝ))
    (hy : y ∈ Set.Icc (dy h.yL : ℝ) (dy h.yU : ℝ)) :
    r * (y / x) ∈ Set.Icc (g.root ^ ((g.n : ℤ)*h.a)) (g.root ^ ((g.n : ℤ)*(h.b+1))) := by
  simp only [check, Bool.and_eq_true] at hc
  have hh := List.all_eq_true.mp hc.1.2 h hm
  simp only [Bool.and_eq_true] at hh
  exact product_sound g h hh.1 hr hx hy


theorem some_bin (a : ℤ) (n : ℕ) {r : ℝ}
    (hr : r ∈ Set.Icc (g.root ^ ((g.n : ℤ)*a)) (g.root ^ ((g.n : ℤ)*(a+n))))
    (hn : 0 < n) :
    ∃ i : ℕ, i < n ∧ r ∈ Set.Icc (g.root ^ ((g.n : ℤ)*(a+i))) (g.root ^ ((g.n : ℤ)*(a+i+1))) := by
  induction n with
  | zero => omega
  | succ n ih =>
    by_cases hi : r ≤ g.root ^ ((g.n : ℤ)*(a+n))
    · cases n with
      | zero =>
        exact ⟨0, by omega, by simpa using hr⟩
      | succ n =>
        obtain ⟨i, hi, h⟩ := ih ⟨hr.1, hi⟩ (by omega)
        exact ⟨i, by omega, h⟩
    · refine ⟨n, by omega, le_of_not_ge hi, ?_⟩
      rw [show a + (↑(n + 1) : ℤ) = a + ↑n + 1 by omega] at hr
      exact hr.2

/-- Matching bit at each needed atom, in one bin containing the actual child ratio.
The list must still be authenticated against the real successor graph / bitmap. -/
theorem bin_mask_sound (h : Hop) (hc : maskCheck c h = true) {r : ℝ}
    (hr : r ∈ Set.Icc (g.root ^ ((g.n : ℤ)*h.a)) (g.root ^ ((g.n : ℤ)*(h.b+1)))) :
    ∃ i : ℕ, ∃ hi : i < h.masks.length,
      r ∈ Set.Icc (g.root ^ ((g.n : ℤ)*(h.a+i))) (g.root ^ ((g.n : ℤ)*(h.a+i+1))) ∧
      ∀ j : ℕ, h.first ≤ j → j < h.stop →
        (h.masks.get ⟨i, hi⟩).testBit j = true := by
  simp only [maskCheck, Bool.and_eq_true, decide_eq_true_eq] at hc
  obtain ⟨⟨⟨hidx, _⟩, hlen⟩, hbits⟩ := hc
  have he : h.a + (h.masks.length : ℤ) = h.b+1 := by omega
  have hp : 0 < h.masks.length := by omega
  obtain ⟨i, hi, hit⟩ := some_bin g h.a h.masks.length (by rw [he]; exact hr) hp
  refine ⟨i, hi, hit, ?_⟩
  intro j hj hj'
  have hor := List.all_eq_true.mp hbits _ (List.get_mem h.masks ⟨i, hi⟩)
  have hji : j-h.first ∈ List.range (h.stop-h.first) :=
    List.mem_range.mpr (by omega)
  have hout := List.all_eq_true.mp hor _ hji
  convert hout using 2
  omega



/-- Require a contiguous cover with increasing exact partition exponents;
    the checker does not impose a fixed number of pieces. -/
def layout (s t : ℤ) : List Piece → Bool
  | [] => decide (s = t)
  | p :: ps => decide (p.s = s ∧ s < p.t) && layout p.t t ps

theorem layout_sound {s t : ℤ} {ps : List Piece} (hl : layout s t ps = true)
    (hn : ps ≠ []) {r : ℝ} (hr : r ∈ Set.Icc (g.root ^ s) (g.root ^ t)) :
    ∃ p ∈ ps, r ∈ Set.Icc (g.root ^ p.s) (g.root ^ p.t) := by
  induction ps generalizing s with
  | nil => contradiction
  | cons p ps ih =>
    simp only [layout, Bool.and_eq_true, decide_eq_true_eq] at hl
    by_cases h : r ≤ g.root ^ p.t
    · exact ⟨p, by simp, hl.1.1 ▸ hr.1, h⟩
    · cases ps with
      | nil =>
        have ht : p.t = t := of_decide_eq_true hl.2
        exact (h (ht ▸ hr.2)).elim
      | cons q qs =>
        obtain ⟨w, hw, hw'⟩ := ih hl.2 (by simp) ⟨(le_of_not_ge h), hr.2⟩
        exact ⟨w, List.mem_cons_of_mem p hw, hw'⟩

/-- Checks both parent-bin endpoints as well as every individual subcover. -/
def rowCheck (k : ℤ) (ps : List Piece) : Bool :=
  !ps.isEmpty && layout ((g.n : ℤ)*k) ((g.n : ℤ)*(k+1)) ps &&
    ps.all (check g c)

theorem select_piece {k : ℤ} {ps : List Piece} (hc : rowCheck g c k ps = true)
    {r : ℝ} (hr : r ∈ Set.Icc (g.root ^ ((g.n : ℤ)*k)) (g.root ^ ((g.n : ℤ)*(k+1)))) :
    ∃ p ∈ ps, check g c p = true ∧ r ∈ Set.Icc (g.root ^ p.s) (g.root ^ p.t) := by
  simp only [rowCheck, Bool.and_eq_true] at hc
  have hn : ps ≠ [] := by
    intro h
    simp [h] at hc
  obtain ⟨p, hp, h⟩ := layout_sound g hc.1.2 hn hr
  exact ⟨p, hp, List.all_eq_true.mp hc.2 p hp, h⟩


/-- Equal, positive derivative multipliers do not change the ratio.
The equality must come from the exact transition semantics, not from equal
rounded derivative enclosures or an unchecked integer tag. -/
theorem sameMultiplier_sound {s t k : ℤ} {h : Hop} {r x y : ℝ}
    (hr : r ∈ Set.Icc (g.root ^ s) (g.root ^ t))
    (hl : (g.n : ℤ)*k ≤ s) (hu : t ≤ (g.n : ℤ)*(k+1))
    (hk1 : h.a ≤ k) (hk2 : k ≤ h.b) (hx : 0 < x) (heq : x = y) :
    r * (y / x) ∈ Set.Icc (g.root ^ ((g.n : ℤ)*h.a))
      (g.root ^ ((g.n : ℤ)*(h.b+1))) := by
  have hg : 1 ≤ g.root := by
    apply (one_le_pow_iff_of_nonneg g.root_pos.le (Nat.ne_of_gt g.positive)).mp
    rw [g.root_pow]
    norm_num [pitch]
  have hn : (0 : ℤ) ≤ g.n := Int.natCast_nonneg _
  rw [← heq, div_self hx.ne', mul_one]
  exact ⟨(zpow_le_zpow_right₀ hg ((mul_le_mul_of_nonneg_left hk1 hn).trans hl)).trans hr.1,
    hr.2.trans (zpow_le_zpow_right₀ hg
      (hu.trans (mul_le_mul_of_nonneg_left (by omega) hn)))⟩

/-- A checked row selects an actual offered hop and a containing original child
    bin. As before, interpreting the supplied bit words requires authenticating
    them against the graph and checking closure for all adopted rows. -/
theorem row_sound {k : ℤ} {ps : List Piece} (hc : rowCheck g c k ps = true)
    {r z a b : ℝ} (hr : r ∈ Set.Icc (g.root ^ ((g.n : ℤ)*k))
      (g.root ^ ((g.n : ℤ)*(k+1)))) (hz : z ∈ Set.Icc a b)
    (eval : Nat → Nat → Nat → ℝ) (x y : Hop → ℝ)
    (hmodel : ∀ p ∈ ps, localBounds a b (p.hops.map (fun h => h.interval eval)) p.bounds r)
    (hx : ∀ p ∈ ps, ∀ h ∈ p.hops, x h ∈ Set.Icc (dy h.xL : ℝ) (dy h.xU : ℝ))
    (hy : ∀ p ∈ ps, ∀ h ∈ p.hops, y h ∈ Set.Icc (dy h.yL : ℝ) (dy h.yU : ℝ)) :
    ∃ p ∈ ps, ∃ h ∈ p.hops, ∃ i : ℕ, ∃ hi : i < h.masks.length,
      z ∈ Set.Icc (h.interval eval).1 (h.interval eval).2 ∧
      r * (y h / x h) ∈ Set.Icc (g.root ^ ((g.n : ℤ)*(h.a+i)))
        (g.root ^ ((g.n : ℤ)*(h.a+i+1))) ∧
      ∀ j : ℕ, h.first ≤ j → j < h.stop → (h.masks.get ⟨i, hi⟩).testBit j = true := by
  obtain ⟨p, hp, hpok, hpr⟩ := select_piece g c hc hr
  obtain ⟨I, hI, hIz⟩ := cover g c p hpok hpr (by simp) (hmodel p hp) z hz
  obtain ⟨h, hh, rfl⟩ := List.mem_map.mp hI
  have hb := hop_ratio g c p hpok hh hpr (hx p hp h hh) (hy p hp h hh)
  simp only [check, Bool.and_eq_true] at hpok
  have hm := (by simpa only [Bool.and_eq_true] using (List.all_eq_true.mp hpok.1.2 h hh) : productCheck g h p.s p.t = true ∧ maskCheck c h = true).2
  obtain ⟨i, hi, hbin, hbits⟩ := bin_mask_sound g c h hm hb
  exact ⟨p, hp, h, hh, i, hi, hIz, hbin, hbits⟩

end Berstein.AdaptiveGrid
