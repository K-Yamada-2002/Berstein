import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/- The ratio subdivision and finite chain layer. The inputs' continued-fraction
   endpoint and derivative enclosures are hypotheses of the soundness lemmas,
   not trusted as spectra membership by this module. -/
namespace Berstein.AdaptiveQuarter

def pitch : ℚ := 509/500
def unit : ℚ := 281474976710656

/-- Use the positive fourth root of the pitch so all partition edges are exact. -/
noncomputable def rho : ℝ := Real.sqrt (Real.sqrt (pitch : ℝ))

theorem rho_pos : 0 < rho := by
  have p : (0 : ℝ) < (pitch : ℝ) := by norm_num [pitch]
  exact Real.sqrt_pos.2 (Real.sqrt_pos.2 p)

theorem rho_four : rho ^ (4 : ℕ) = (pitch : ℝ) := by
  have p : (0 : ℝ) ≤ (pitch : ℝ) := by norm_num [pitch]
  have h : rho ^ (2 : ℕ) = Real.sqrt (pitch : ℝ) :=
    Real.sq_sqrt (Real.sqrt_nonneg _)
  rw [show (4 : ℕ) = 2 * 2 by decide, pow_mul, h, Real.sq_sqrt p]

theorem rho_one : 1 ≤ rho := by
  apply le_of_pow_le_pow_left₀ (n := 4) (by decide) rho_pos.le
  rw [one_pow, rho_four]
  norm_num [pitch]

def dy (n : ℤ) : ℚ := (n : ℚ) / unit

theorem fourth (e : ℤ) : (rho ^ e) ^ (4 : ℕ) = ((pitch ^ e : ℚ) : ℝ) := by
  calc
    _ = (rho ^ e) ^ (4 : ℤ) := (zpow_natCast _ 4).symm
    _ = rho ^ (e * 4) := (zpow_mul _ _ _).symm
    _ = rho ^ (4 * e) := by rw [mul_comm e]
    _ = (rho ^ (4 : ℤ)) ^ e := zpow_mul _ _ _
    _ = _ := by rw [show (4 : ℤ) = (↑(4 : ℕ) : ℤ) by decide, zpow_natCast,
                    rho_four, Rat.cast_zpow]

theorem cut_lower (e : ℤ) (d : ℚ) (h : d ^ (4 : ℕ) ≤ pitch ^ e) :
    (d : ℝ) ≤ rho ^ e := by
  apply le_of_pow_le_pow_left₀ (n := 4) (by decide) (zpow_pos rho_pos e).le
  rw [fourth]
  exact_mod_cast h

theorem cut_upper (e : ℤ) (d : ℚ) (hd : 0 ≤ d)
    (h : pitch ^ e ≤ d ^ (4 : ℕ)) : rho ^ e ≤ (d : ℝ) := by
  apply le_of_pow_le_pow_left₀ (n := 4) (by decide) (by exact_mod_cast hd)
  rw [fourth]
  exact_mod_cast h

theorem exact_shift (a s : ℤ) : rho ^ a = rho ^ (a - s) * rho ^ s := by
  rw [← zpow_add₀ rho_pos.ne']
  congr 1
  omega

/-- A ratio bound from the derivative multipliers and the two shift enclosures. -/
theorem ratio_sound (s t a d : ℤ) {r x y xL xU yL yU l u : ℝ}
    (hr : r ∈ Set.Icc (rho ^ s) (rho ^ t))
    (hx : x ∈ Set.Icc xL xU) (hy : y ∈ Set.Icc yL yU)
    (hxL : 0 < xL) (hlo : rho ^ (a - s) ≤ l) (hhi : u ≤ rho ^ (d - t))
    (hprodlo : l * xU ≤ yL) (hprodhi : yU ≤ u * xL) :
    r * (y / x) ∈ Set.Icc (rho ^ a) (rho ^ d) := by
  have xPos : 0 < x := hxL.trans_le hx.1
  have lower : rho ^ (a - s) * x ≤ y :=
    (mul_le_mul hlo hx.2 xPos.le ((zpow_pos rho_pos _).le.trans hlo)).trans
      (hprodlo.trans hy.1)
  have upper : y ≤ rho ^ (d - t) * x :=
    hy.2.trans (hprodhi.trans (mul_le_mul hhi hx.1 hxL.le (zpow_pos rho_pos _).le))
  constructor
  · calc
      rho ^ a = rho ^ (a - s) * rho ^ s := exact_shift a s
      _ ≤ y / x * r := mul_le_mul ((le_div_iff₀ xPos).2 lower) hr.1
        (zpow_pos rho_pos s).le ((zpow_pos rho_pos _).le.trans ((le_div_iff₀ xPos).2 lower))
      _ = _ := mul_comm _ _
  · calc
      r * (y / x) ≤ rho ^ t * rho ^ (d - t) :=
        mul_le_mul hr.2 ((div_le_iff₀ xPos).2 upper)
          ((zpow_pos rho_pos _).le.trans (((le_div_iff₀ xPos).2 lower)))
          (zpow_pos rho_pos t).le
      _ = rho ^ d := by rw [mul_comm, ← exact_shift]

theorem fourth_split {a b c d e r : ℝ} (hr : r ∈ Set.Icc a e) :
    r ∈ Set.Icc a b ∨ r ∈ Set.Icc b c ∨
      r ∈ Set.Icc c d ∨ r ∈ Set.Icc d e := by
  by_cases hb : r ≤ b
  · exact Or.inl ⟨hr.1, hb⟩
  right
  by_cases hc : r ≤ c
  · exact Or.inl ⟨le_of_not_ge hb, hc⟩
  right
  by_cases hd : r ≤ d
  · exact Or.inl ⟨le_of_not_ge hc, hd⟩
  exact Or.inr ⟨le_of_not_ge hd, hr.2⟩

structure Aff where
  p : ℚ
  q : ℚ
  deriving Repr

def Aff.ok (l u : ℚ) (A : Aff) : Bool :=
  decide (0 ≤ A.p + (if A.q < 0 then u else l) * A.q)

theorem Aff.sound {l u : ℚ} {A : Aff} {r : ℝ}
    (hr : r ∈ Set.Icc (l : ℝ) (u : ℝ)) (h : A.ok l u = true) :
      0 ≤ (A.p : ℝ) + r * (A.q : ℝ) := by
  by_cases hq : A.q < 0
  · have h0 : 0 ≤ A.p + u * A.q := by simpa [Aff.ok, hq] using h
    have h0' : (0 : ℝ) ≤ (A.p : ℝ) + (u : ℝ) * (A.q : ℝ) := by exact_mod_cast h0
    have hq' : (A.q : ℝ) ≤ 0 := by exact_mod_cast hq.le
    exact h0'.trans (add_le_add_right (mul_le_mul_of_nonpos_right hr.2 hq') _)
  · have h0 : 0 ≤ A.p + l * A.q := by simpa [Aff.ok, hq] using h
    have h0' : (0 : ℝ) ≤ (A.p : ℝ) + (l : ℝ) * (A.q : ℝ) := by exact_mod_cast h0
    have hq' : (0 : ℝ) ≤ (A.q : ℝ) := by exact_mod_cast le_of_not_gt hq
    exact h0'.trans (add_le_add_right (mul_le_mul_of_nonneg_right hr.1 hq') _)

/-- Bounds on every frontier-to-donor difference and one final right target. -/
def localBounds (a b : ℝ) : List (ℝ × ℝ) → List Aff → ℝ → Prop
  | [], [A], r => (A.p : ℝ) + r * (A.q : ℝ) ≤ a-b
  | I :: is, A :: as, r =>
      (A.p : ℝ) + r * (A.q : ℝ) ≤ a-I.1 ∧ localBounds I.2 b is as r
  | _, _, _ => False

theorem chain_sound {l u : ℚ} {r : ℝ}
    (hr : r ∈ Set.Icc (l : ℝ) (u : ℝ))
    {a b : ℝ} {bands : List (ℝ × ℝ)} {bounds : List Aff}
    (hok : bounds.all (Aff.ok l u) = true)
    (hmodel : localBounds a b bands bounds r) :
    ∀ z ∈ Set.Icc a b, a < z ∨ bands ≠ [] →
      ∃ I ∈ bands, z ∈ Set.Icc I.1 I.2 := by
  induction bands generalizing a bounds with
  | nil =>
    cases bounds with
    | nil => simp [localBounds] at hmodel
    | cons A as =>
      cases as with
      | nil =>
        have hAff := Aff.sound hr ((List.all_eq_true.mp hok) A (by simp))
        simp [localBounds] at hmodel
        intro z hz hn
        have haz : a < z := by simpa using hn
        have hza : z ≤ a := hz.2.trans (by linarith)
        exact (not_lt_of_ge hza haz).elim
      | cons _ _ => simp [localBounds] at hmodel
  | cons I rest ih =>
    cases bounds with
    | nil => simp [localBounds] at hmodel
    | cons A as =>
      intro z hz _
      have hAff := Aff.sound hr ((List.all_eq_true.mp hok) A (by simp))
      obtain ⟨hle, hnext⟩ := hmodel
      have hleft : I.1 ≤ z := (show I.1 ≤ a by linarith).trans hz.1
      by_cases hright : z ≤ I.2
      · exact ⟨I, by simp, hleft, hright⟩
      · have hzStrict : I.2 < z := lt_of_not_ge hright
        have ht : as.all (Aff.ok l u) = true := by
          simp only [List.all_cons, Bool.and_eq_true] at hok
          exact hok.2
        obtain ⟨J, hJ, hJz⟩ :=
          ih ht hnext z ⟨hzStrict.le, hz.2⟩ (Or.inl hzStrict)
        exact ⟨J, by simp [hJ], hJz⟩


structure Hop where
  id : Nat
  lm : Nat
  rm : Nat
  lg : Nat
  rg : Nat
  a : ℤ
  b : ℤ
  first : Nat
  stop : Nat
  xL : ℤ
  xU : ℤ
  yL : ℤ
  yU : ℤ
  shiftLo : ℤ
  shiftHi : ℤ
  p : ℤ
  q : ℤ
  masks : List Nat
  deriving Repr

def Hop.aff (h : Hop) : Aff := ⟨dy h.p, dy h.q⟩

def Hop.productCheck (h : Hop) (s t : ℤ) : Bool :=
  decide (0 < h.xL) &&
  decide (0 ≤ h.shiftLo) &&
  decide (pitch ^ (4*h.a-s) ≤ dy h.shiftLo ^ (4 : ℕ)) &&
  decide (dy h.shiftHi ^ (4 : ℕ) ≤ pitch ^ (4*(h.b+1)-t)) &&
  decide (dy h.shiftLo * dy h.xU ≤ dy h.yL) &&
  decide (dy h.yU ≤ dy h.shiftHi * dy h.xL)

theorem Hop.product_sound (h : Hop) {s t : ℤ} (hc : h.productCheck s t = true)
    {r x y : ℝ} (hr : r ∈ Set.Icc (rho ^ s) (rho ^ t))
    (hx : x ∈ Set.Icc (dy h.xL : ℝ) (dy h.xU : ℝ))
    (hy : y ∈ Set.Icc (dy h.yL : ℝ) (dy h.yU : ℝ)) :
    r * (y / x) ∈ Set.Icc (rho ^ (4*h.a)) (rho ^ (4*(h.b+1))) := by
  simp only [Hop.productCheck, Bool.and_eq_true, decide_eq_true_eq] at hc
  obtain ⟨⟨⟨⟨⟨hxL, hl⟩, hlo⟩, hhi⟩, hprodlo⟩, hprodhi⟩ := hc
  have hxLP : (0 : ℚ) < dy h.xL := div_pos (by exact_mod_cast hxL) (by norm_num [unit])
  have hloP : (0 : ℚ) ≤ dy h.shiftLo :=
    div_nonneg (by exact_mod_cast hl) (by norm_num [unit])
  exact ratio_sound s t (4*h.a) (4*(h.b+1)) hr hx hy
    (by exact_mod_cast hxLP) (cut_upper _ _ hloP hlo) (cut_lower _ _ hhi)
    (by exact_mod_cast hprodlo) (by exact_mod_cast hprodhi)

def Hop.maskCheck (h : Hop) : Bool :=
  decide (h.lg < 56 ∧ h.rg < 56 ∧ -155 ≤ h.a ∧ h.a ≤ h.b ∧ h.b < 155) &&
  decide (h.first < h.stop ∧ h.stop ≤ 64) &&
  decide (h.masks.length = (h.b + 1 - h.a).toNat) &&
  h.masks.all (fun m => ((List.range (h.stop-h.first)).all
    (fun i => m.testBit (h.first+i))))

structure Piece where
  s : ℤ
  t : ℤ
  l : ℤ
  u : ℤ
  hops : List Hop
  finish : Aff
  deriving Repr

def Piece.bounds (p : Piece) : List Aff := p.hops.map Hop.aff ++ [p.finish]

def Piece.cutCheck (p : Piece) : Bool :=
  decide (0 ≤ p.u) &&
  decide (dy p.l ^ (4 : ℕ) ≤ pitch ^ p.s) &&
  decide (pitch ^ p.t ≤ dy p.u ^ (4 : ℕ))

def Piece.check (p : Piece) : Bool :=
  p.cutCheck && !p.hops.isEmpty &&
    p.hops.all (fun h => h.productCheck p.s p.t && h.maskCheck) &&
    p.bounds.all (Aff.ok (dy p.l) (dy p.u))

theorem Piece.cover (p : Piece) (hc : p.check = true)
    {r a b : ℝ} (hr : r ∈ Set.Icc (rho ^ p.s) (rho ^ p.t))
    {bands : List (ℝ × ℝ)} (hsize : bands.length = p.hops.length)
    (hmodel : localBounds a b bands p.bounds r) :
    ∀ z ∈ Set.Icc a b, ∃ I ∈ bands, z ∈ Set.Icc I.1 I.2 := by
  simp only [Piece.check, Bool.and_eq_true] at hc
  obtain ⟨⟨⟨hcuts, hnonempty⟩, _⟩, hok⟩ := hc
  simp only [Piece.cutCheck, Bool.and_eq_true, decide_eq_true_eq] at hcuts
  obtain ⟨⟨hu, hl⟩, ht⟩ := hcuts
  have h0 : (0 : ℚ) ≤ dy p.u := div_nonneg (by exact_mod_cast hu) (by norm_num [unit])
  have hr' : r ∈ Set.Icc (dy p.l : ℝ) (dy p.u : ℝ) :=
    ⟨(cut_lower _ _ hl).trans hr.1, hr.2.trans (cut_upper _ _ h0 ht)⟩
  have hn : bands ≠ [] := by
    intro ie
    cases ie
    have hnil : p.hops = [] := List.length_eq_zero_iff.mp hsize.symm
    simp [hnil] at hnonempty
  intro z hz
  exact chain_sound hr' hok hmodel z hz (Or.inr hn)

theorem Piece.hop_ratio (p : Piece) (hc : p.check = true) {h : Hop} (hm : h ∈ p.hops)
    {r x y : ℝ} (hr : r ∈ Set.Icc (rho ^ p.s) (rho ^ p.t))
    (hx : x ∈ Set.Icc (dy h.xL : ℝ) (dy h.xU : ℝ))
    (hy : y ∈ Set.Icc (dy h.yL : ℝ) (dy h.yU : ℝ)) :
    r * (y / x) ∈ Set.Icc (rho ^ (4*h.a)) (rho ^ (4*(h.b+1))) := by
  simp only [Piece.check, Bool.and_eq_true] at hc
  have hh := List.all_eq_true.mp hc.1.2 h hm
  simp only [Bool.and_eq_true] at hh
  exact h.product_sound hh.1 hr hx hy


theorem some_bin (a : ℤ) (n : ℕ) {r : ℝ}
    (hr : r ∈ Set.Icc (rho ^ (4*a)) (rho ^ (4*(a+n))))
    (hn : 0 < n) :
    ∃ i : ℕ, i < n ∧ r ∈ Set.Icc (rho ^ (4*(a+i))) (rho ^ (4*(a+i+1))) := by
  induction n with
  | zero => omega
  | succ n ih =>
    by_cases hi : r ≤ rho ^ (4*(a+n))
    · cases n with
      | zero =>
        exact ⟨0, by omega, by simpa using hr⟩
      | succ n =>
        obtain ⟨i, hi, h⟩ := ih ⟨hr.1, hi⟩ (by omega)
        exact ⟨i, by omega, h⟩
    · refine ⟨n, by omega, le_of_not_ge hi, ?_⟩
      convert hr.2 using 2
      omega

/-- Matching bit at each needed atom, in one bin containing the actual child ratio.
The list must still be authenticated against the real successor graph / bitmap. -/
theorem Hop.bin_mask_sound (h : Hop) (hc : h.maskCheck = true) {r : ℝ}
    (hr : r ∈ Set.Icc (rho ^ (4*h.a)) (rho ^ (4*(h.b+1)))) :
    ∃ i : ℕ, ∃ hi : i < h.masks.length,
      r ∈ Set.Icc (rho ^ (4*(h.a+i))) (rho ^ (4*(h.a+i+1))) ∧
      ∀ j : ℕ, h.first ≤ j → j < h.stop →
        (h.masks.get ⟨i, hi⟩).testBit j = true := by
  simp only [Hop.maskCheck, Bool.and_eq_true, decide_eq_true_eq] at hc
  obtain ⟨⟨⟨hidx, _⟩, hlen⟩, hbits⟩ := hc
  have he : h.a + (h.masks.length : ℤ) = h.b+1 := by omega
  have hp : 0 < h.masks.length := by omega
  obtain ⟨i, hi, hit⟩ := some_bin h.a h.masks.length (by rw [he]; exact hr) hp
  refine ⟨i, hi, hit, ?_⟩
  intro j hj hj'
  have hor := List.all_eq_true.mp hbits _ (List.get_mem h.masks ⟨i, hi⟩)
  have hji : j-h.first ∈ List.range (h.stop-h.first) :=
    List.mem_range.mpr (by omega)
  have hout := List.all_eq_true.mp hor _ hji
  convert hout using 2
  omega


def Hop.interval (h : Hop) (eval : Nat → Nat → Nat → ℝ) : ℝ × ℝ :=
  (eval h.lm h.rm h.first, eval h.lm h.rm h.stop)

theorem Piece.selected_donor (p : Piece) (hc : p.check = true)
    {r z : ℝ} (hr : r ∈ Set.Icc (rho ^ p.s) (rho ^ p.t))
    (eval : Nat → Nat → Nat → ℝ)
    (hz : z ∈ Set.Icc (eval 0 0 28) (eval 0 0 29))
    (hm : localBounds (eval 0 0 28) (eval 0 0 29) (p.hops.map (fun h => h.interval eval)) p.bounds r) :
    ∃ h ∈ p.hops, z ∈ Set.Icc (eval h.lm h.rm h.first) (eval h.lm h.rm h.stop) := by
  obtain ⟨I, hi, hiz⟩ := p.cover hc hr (by simp) hm z hz
  obtain ⟨h, hh, rfl⟩ := List.mem_map.mp hi
  exact ⟨h, hh, hiz⟩

theorem Piece.selected_ratio_and_bits (p : Piece) (hc : p.check = true) {h : Hop}
    (hh : h ∈ p.hops) {r x y : ℝ} (hr : r ∈ Set.Icc (rho ^ p.s) (rho ^ p.t))
    (hx : x ∈ Set.Icc (dy h.xL : ℝ) (dy h.xU : ℝ))
    (hy : y ∈ Set.Icc (dy h.yL : ℝ) (dy h.yU : ℝ)) :
    ∃ i : ℕ, ∃ hi : i < h.masks.length,
      r * (y / x) ∈ Set.Icc (rho ^ (4*(h.a+i))) (rho ^ (4*(h.a+i+1))) ∧
      ∀ j : ℕ, h.first ≤ j → j < h.stop →
        (h.masks.get ⟨i, hi⟩).testBit j = true := by
  have hb := p.hop_ratio hc hh hr hx hy
  simp only [Piece.check, Bool.and_eq_true] at hc
  have hj := List.all_eq_true.mp hc.1.2 h hh
  simp only [Bool.and_eq_true] at hj
  exact h.bin_mask_sound hj.2 hb

end Berstein.AdaptiveQuarter
