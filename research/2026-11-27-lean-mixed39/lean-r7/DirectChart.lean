import PrefixPath
import Berstein.FiniteCover

namespace Berstein.DirectChart
open HallRay.ContinuedFraction Berstein.PrefixPath Berstein.GuardCases
open Berstein.CFPrefixBounds

structure Chart where
  arms : Arms
  leftData : QBounds × QBounds
  rightData : QBounds × QBounds
  leftShape : QBounds
  rightShape : QBounds
  ratioBin : QBounds
  geometry : ℕ
  bin : ℤ
  loType : ℕ
  hiType : ℕ
  bits : List Bool

def mix {K : Type*} [Field K] (p a b : K) : K := (1-p)*a+p*b

def mixQ (p : ℚ) (a b : QBounds) : QBounds :=
  ⟨mix p a.lo b.lo,mix p a.hi b.hi⟩

theorem mixQ_sound (p : ℚ) (a b : QBounds) {x y : ℝ}
    (hp : 0 ≤ p) (hp' : p ≤ 1) (hx : a.mem x) (hy : b.mem y) :
    (mixQ p a b).mem (mix (p : ℝ) x y) := by
  simp only [QBounds.mem,mixQ,mix,Rat.cast_add,Rat.cast_mul,Rat.cast_sub,Rat.cast_one]
  have h0 : (0 : ℝ) ≤ p := by exact_mod_cast hp
  have h1 : (p : ℝ) ≤ 1 := by exact_mod_cast hp'
  exact ⟨add_le_add (mul_le_mul_of_nonneg_left hx.1 (by linarith))
        (mul_le_mul_of_nonneg_left hy.1 h0),
    add_le_add (mul_le_mul_of_nonneg_left hx.2 (by linarith))
        (mul_le_mul_of_nonneg_left hy.2 h0)⟩

def boundsAt (c : Chart) (p : ℚ) : QBounds :=
  let L := mixQ p (enclose c.arms.left c.leftData.1) (enclose c.arms.left c.leftData.2)
  let R := mixQ p (enclose c.arms.right c.rightData.1) (enclose c.arms.right c.rightData.2)
  (QBounds.point 3).add (L.add R)

def fracLo (c : Chart) : ℚ := c.loType / 32
def fracHi (c : Chart) : ℚ := (c.hiType+1) / 32

def outer (c : Chart) : QBounds := ⟨(boundsAt c (fracLo c)).lo,(boundsAt c (fracHi c)).hi⟩
def inner (c : Chart) : QBounds := ⟨(boundsAt c (fracLo c)).hi,(boundsAt c (fracHi c)).lo⟩

def validTail (b : QBounds) : Bool := decide (0 ≤ b.lo ∧ b.lo ≤ b.hi ∧ b.hi ≤ 1)

def shapeQ (w : Word) : ℚ := (mobiusCoeffs w).D / (mobiusCoeffs w).C

def denQ (w : Word) (b : QBounds) : QBounds :=
  let m := mobiusCoeffs w
  ⟨m.C+m.D*b.lo,m.C+m.D*b.hi⟩

def sqQ (b : QBounds) : QBounds := ⟨b.lo^2,b.hi^2⟩

def ratioQ (c : Chart) : QBounds :=
  let L := sqQ (denQ c.arms.left c.leftData.1)
  let R := sqQ (denQ c.arms.right c.rightData.1)
  ⟨L.lo/R.hi,L.hi/R.lo⟩

def qSub (a b : QBounds) : Bool := decide (b.lo ≤ a.lo ∧ a.hi ≤ b.hi)

def ready (p : Profile) (c : Chart) : Bool :=
  validTail c.leftData.1 && validTail c.leftData.2 &&
  validTail c.rightData.1 && validTail c.rightData.2 &&
  c.arms.left.all (fun d => decide (d.val ≤ 3)) &&
  c.arms.right.all (fun d => decide (d.val ≤ 3)) &&
  !hasBan p (c.arms.left.map Subtype.val) &&
  !hasBan p (c.arms.right.map Subtype.val) &&
  decide (c.leftShape.lo ≤ shapeQ c.arms.left ∧ shapeQ c.arms.left ≤ c.leftShape.hi) &&
  decide (c.rightShape.lo ≤ shapeQ c.arms.right ∧ shapeQ c.arms.right ≤ c.rightShape.hi) &&
  qSub (ratioQ c) c.ratioBin && qSub c.ratioBin ⟨1/25,25⟩ &&
  decide (c.loType ≤ c.hiType ∧ c.hiType < 32 ∧ c.bits.length = 32) &&
  (List.range (c.hiType + 1 - c.loType)).all
    (fun i => (c.bits[c.loType+i]?).getD false)

structure Ready (p : Profile) (c : Chart) : Prop where
  lv : 0 ≤ c.leftData.1.lo ∧ c.leftData.1.lo ≤ c.leftData.1.hi ∧ c.leftData.1.hi ≤ 1
  lh : 0 ≤ c.leftData.2.lo ∧ c.leftData.2.lo ≤ c.leftData.2.hi ∧ c.leftData.2.hi ≤ 1
  rv : 0 ≤ c.rightData.1.lo ∧ c.rightData.1.lo ≤ c.rightData.1.hi ∧ c.rightData.1.hi ≤ 1
  rh : 0 ≤ c.rightData.2.lo ∧ c.rightData.2.lo ≤ c.rightData.2.hi ∧ c.rightData.2.hi ≤ 1
  lt : ∀ d ∈ c.arms.left, d.val ≤ 3
  rt : ∀ d ∈ c.arms.right, d.val ≤ 3
  ll : Avoids p (c.arms.left.map Subtype.val)
  rl : Avoids p (c.arms.right.map Subtype.val)
  ls : c.leftShape.lo ≤ shapeQ c.arms.left ∧ shapeQ c.arms.left ≤ c.leftShape.hi
  rs : c.rightShape.lo ≤ shapeQ c.arms.right ∧ shapeQ c.arms.right ≤ c.rightShape.hi
  rat : c.ratioBin.lo ≤ (ratioQ c).lo ∧ (ratioQ c).hi ≤ c.ratioBin.hi
  bin : 1/25 ≤ c.ratioBin.lo ∧ c.ratioBin.hi ≤ 25
  types : c.loType ≤ c.hiType ∧ c.hiType < 32 ∧ c.bits.length = 32
  adopted : ∀ i ∈ List.range (c.hiType + 1 - c.loType), (c.bits[c.loType+i]?).getD false = true

theorem ready_sound (p : Profile) (c : Chart) (h : ready p c = true) : Ready p c := by
  simp only [ready, validTail, qSub, Bool.and_eq_true, decide_eq_true_eq,
    List.all_eq_true] at h
  obtain ⟨⟨⟨⟨⟨⟨⟨⟨⟨⟨⟨⟨⟨a,b⟩,d⟩,e⟩,f⟩,g⟩,i⟩,j⟩,k⟩,l⟩,m⟩,n⟩,o⟩,r⟩ := h
  exact ⟨a,b,d,e,f,g,(noBan_iff _ _).mp (by simpa using i),
    (noBan_iff _ _).mp (by simpa using j),k,l,m,n,o,r⟩

structure Values (c : Chart) where
  xl : ℝ
  yl : ℝ
  xr : ℝ
  yr : ℝ
  hx : c.leftData.1.mem xl
  hy : c.leftData.2.mem yl
  hz : c.rightData.1.mem xr
  hw : c.rightData.2.mem yr

noncomputable def valuesOfReady (p : Profile) (c : Chart) (h : Ready p c) : Values c :=
  ⟨c.leftData.1.lo, c.leftData.2.lo, c.rightData.1.lo, c.rightData.2.lo,
    ⟨le_rfl, Rat.cast_le.mpr h.lv.2.1⟩, ⟨le_rfl, Rat.cast_le.mpr h.lh.2.1⟩,
    ⟨le_rfl, Rat.cast_le.mpr h.rv.2.1⟩, ⟨le_rfl, Rat.cast_le.mpr h.rh.2.1⟩⟩

noncomputable def height {c : Chart} (z : Values c) (δ : ℝ) : ℝ :=
  3 + mix δ (tailMap c.arms.left z.xl) (tailMap c.arms.left z.yl) +
      mix δ (tailMap c.arms.right z.xr) (tailMap c.arms.right z.yr)

def inBand {c : Chart} (z : Values c) (t : ℝ) : Prop :=
  t ∈ Set.Icc (height z (fracLo c)) (height z (fracHi c))

theorem bounds_sound (p : Profile) (c : Chart) (hc : Ready p c)
    (z : Values c) (δ : ℚ) (hδ : 0 ≤ δ) (hδ' : δ ≤ 1) :
    (boundsAt c δ).mem (height z (δ : ℝ)) := by
  have a := mixQ_sound δ _ _ hδ hδ'
    (enclose_sound c.arms.left c.leftData.1 hc.lv.1 z.hx)
    (enclose_sound c.arms.left c.leftData.2 hc.lh.1 z.hy)
  have b := mixQ_sound δ _ _ hδ hδ'
    (enclose_sound c.arms.right c.rightData.1 hc.rv.1 z.hz)
    (enclose_sound c.arms.right c.rightData.2 hc.rh.1 z.hw)
  have h := QBounds.add_sound (QBounds.point 3) _ _ _ (QBounds.point_sound 3)
      (QBounds.add_sound _ _ _ _ a b)
  simpa only [boundsAt,height,add_assoc,Rat.cast_ofNat] using h

theorem frac_range (p : Profile) (c : Chart) (hc : Ready p c) :
    0 ≤ fracLo c ∧ fracLo c ≤ fracHi c ∧ fracHi c ≤ 1 := by
  have h₁ : (c.loType : ℚ) ≤ c.hiType := by exact_mod_cast hc.types.1
  have h₂ : (c.hiType : ℚ) < 32 := by exact_mod_cast hc.types.2.1
  have hlt := hc.types.2.1
  have h₃ : c.hiType+1 ≤ 32 := by omega
  have h₄ : ((c.hiType+1 : ℕ) : ℚ) ≤ 32 := by exact_mod_cast h₃
  simp only [fracLo,fracHi]
  push_cast at h₄
  constructor
  · positivity
  constructor <;> linarith

theorem outer_sound (p : Profile) (c : Chart) (hc : Ready p c)
    (z : Values c) {t : ℝ} (ht : inBand z t) : (outer c).mem t := by
  obtain ⟨h₁,h₂,h₃⟩ := frac_range p c hc
  exact ⟨(bounds_sound p c hc z _ h₁ (h₂.trans h₃)).1.trans ht.1,
    ht.2.trans (bounds_sound p c hc z _ (h₁.trans h₂) h₃).2⟩

theorem inner_sound (p : Profile) (c : Chart) (hc : Ready p c)
    (z : Values c) {t : ℝ} (ht : (inner c).mem t) : inBand z t := by
  obtain ⟨h₁,h₂,h₃⟩ := frac_range p c hc
  exact ⟨(bounds_sound p c hc z _ h₁ (h₂.trans h₃)).2.trans ht.1,
    ht.2.trans (bounds_sound p c hc z _ (h₁.trans h₂) h₃).1⟩

theorem tail_of_box (b : QBounds) (h : 0 ≤ b.lo ∧ b.lo ≤ b.hi ∧ b.hi ≤ 1)
    {x : ℝ} (hx : b.mem x) : x ∈ Set.Icc (0 : ℝ) 1 :=
  ⟨(Rat.cast_nonneg.mpr h.1).trans hx.1, hx.2.trans (by exact_mod_cast h.2.2)⟩

theorem mix_in_image (w : Word) {x y k : ℝ} (hx : x ∈ Set.Icc (0 : ℝ) 1)
    (hy : y ∈ Set.Icc (0 : ℝ) 1) (hk : k ∈ Set.Icc (0 : ℝ) 1) :
    ∃ a ∈ Set.Icc (0 : ℝ) 1, tailMap w a = mix k (tailMap w x) (tailMap w y) := by
  have sub : Set.uIcc x y ⊆ Set.Icc (0 : ℝ) 1 := by
    intro t ht
    rcases Set.mem_uIcc.mp ht with h|h
    · exact ⟨hx.1.trans h.1,h.2.trans hy.2⟩
    · exact ⟨hy.1.trans h.1,h.2.trans hx.2⟩
  have hmem : mix k (tailMap w x) (tailMap w y) ∈ Set.uIcc (tailMap w x) (tailMap w y) := by
    rcases le_total (tailMap w x) (tailMap w y) with h|h
    · apply Set.mem_uIcc.mpr; left
      unfold mix
      constructor
      · have := mul_nonneg hk.1 (sub_nonneg.mpr h); linarith
      · have := mul_nonneg (sub_nonneg.mpr hk.2) (sub_nonneg.mpr h); linarith
    · apply Set.mem_uIcc.mpr; right
      unfold mix
      constructor
      · have := mul_nonneg (sub_nonneg.mpr hk.2) (sub_nonneg.mpr h); linarith
      · have := mul_nonneg hk.1 (sub_nonneg.mpr h); linarith
  obtain ⟨a,ha,he⟩ := intermediate_value_uIcc ((continuousOn_tailMap_Icc w).mono sub) hmem
  exact ⟨a,sub ha,he⟩

theorem inBand_hull (p : Profile) (c : Chart) (hc : Ready p c)
    (z : Values c) {t : ℝ} (ht : inBand z t) :
    ∃ x y : ℝ, x ∈ Set.Icc 0 1 ∧ y ∈ Set.Icc 0 1 ∧
      3 + tailMap c.arms.left x + tailMap c.arms.right y = t := by
  obtain ⟨h₁,h₂,h₃⟩ := frac_range p c hc
  have H : Continuous (height z) := by unfold height mix; fun_prop
  obtain ⟨k,hk,eq⟩ := intermediate_value_Icc (Rat.cast_le.mpr h₂) H.continuousOn ht
  have kn : k ∈ Set.Icc (0 : ℝ) 1 := by
    exact ⟨(Rat.cast_nonneg.mpr h₁).trans hk.1,hk.2.trans (by exact_mod_cast h₃)⟩
  obtain ⟨x,hx,ex⟩ := mix_in_image c.arms.left
    (tail_of_box _ hc.lv z.hx) (tail_of_box _ hc.lh z.hy) kn
  obtain ⟨y,hy,ey⟩ := mix_in_image c.arms.right
    (tail_of_box _ hc.rv z.hz) (tail_of_box _ hc.rh z.hw) kn
  exact ⟨x,y,hx,hy,by rw [ex,ey]; exact eq⟩

theorem den_bounds (w : Word) (b : QBounds) {x : ℝ} (hx : b.mem x) :
    (denQ w b).mem ((mobiusCoeffs w).C + (mobiusCoeffs w).D*x) := by
  simp only [denQ,QBounds.mem,Rat.cast_add,Rat.cast_mul,Rat.cast_natCast]
  have hD : (0 : ℝ) ≤ (mobiusCoeffs w).D := by positivity
  exact ⟨add_le_add (le_refl _) (mul_le_mul_of_nonneg_left hx.1 hD),
    add_le_add (le_refl _) (mul_le_mul_of_nonneg_left hx.2 hD)⟩

theorem den_lo_pos (w : Word) (b : QBounds) (hb : 0 ≤ b.lo) :
    0 < (denQ w b).lo := by
  have hc : (0 : ℚ) < (mobiusCoeffs w).C := by exact_mod_cast mobius_C_pos w
  have hd : (0 : ℚ) ≤ (mobiusCoeffs w).D := by positivity
  dsimp [denQ]
  exact add_pos_of_pos_of_nonneg hc (mul_nonneg hd hb)

theorem sq_bounds (b : QBounds) {x : ℝ} (hx : b.mem x) (hb : 0 ≤ b.lo) :
    (sqQ b).mem (x^2) := by
  have hp : 0 ≤ x := (Rat.cast_nonneg.mpr hb).trans hx.1
  simp only [sqQ,QBounds.mem,Rat.cast_pow]
  exact ⟨pow_le_pow_left₀ (Rat.cast_nonneg.mpr hb) hx.1 _,
    pow_le_pow_left₀ hp hx.2 _⟩

theorem ratio_sound (p : Profile) (c : Chart) (hc : Ready p c) (z : Values c) :
    (ratioQ c).mem
      (Berstein.Normalization.scale c.arms.right z.xr /
        Berstein.Normalization.scale c.arms.left z.xl) := by
  have hl := den_lo_pos c.arms.left c.leftData.1 hc.lv.1
  have hr := den_lo_pos c.arms.right c.rightData.1 hc.rv.1
  have L := sq_bounds _ (den_bounds c.arms.left c.leftData.1 z.hx) hl.le
  have R := sq_bounds _ (den_bounds c.arms.right c.rightData.1 z.hz) hr.le
  have lpos := (Rat.cast_pos.mpr hl).trans_le (den_bounds c.arms.left c.leftData.1 z.hx).1
  have rpos := (Rat.cast_pos.mpr hr).trans_le (den_bounds c.arms.right c.rightData.1 z.hz).1
  have Rlo : (0 : ℝ) < ((sqQ (denQ c.arms.right c.rightData.1)).lo : ℝ) := by
    simp only [sqQ,Rat.cast_pow]; exact sq_pos_of_pos (Rat.cast_pos.mpr hr)
  have Rhi : (0 : ℝ) < ((sqQ (denQ c.arms.right c.rightData.1)).hi : ℝ) :=
    Rlo.trans_le (R.1.trans R.2)
  have Lhi : (0 : ℝ) ≤ ((sqQ (denQ c.arms.left c.leftData.1)).hi : ℝ) := by
    simp only [sqQ,Rat.cast_pow]; positivity
  unfold Berstein.Normalization.scale
  rw [div_div_eq_mul_div]
  simp only [ratioQ, QBounds.mem,Rat.cast_div]
  rw [show 1 / ((mobiusCoeffs c.arms.right).C + (mobiusCoeffs c.arms.right).D*z.xr)^2 *
    ((mobiusCoeffs c.arms.left).C + (mobiusCoeffs c.arms.left).D*z.xl)^2 =
    (((mobiusCoeffs c.arms.left).C + (mobiusCoeffs c.arms.left).D*z.xl)^2) /
    (((mobiusCoeffs c.arms.right).C + (mobiusCoeffs c.arms.right).D*z.xr)^2) by ring]
  simp only [div_one]
  constructor
  · exact div_le_div₀ (sq_nonneg _) L.1 (sq_pos_of_pos rpos) R.2
  · exact div_le_div₀ Lhi L.2 Rlo R.1

theorem inBand_physical (p : Profile) (c : Chart) (hc : Ready p c)
    (z : Values c) {t : ℝ} (ht : inBand z t) : Physical p t c.arms := by
  have H := ratio_sound p c hc z
  have hl : (1/25 : ℝ) ≤ (ratioQ c).lo := by
    have H0 := Rat.cast_le (K := ℝ) |>.mpr (hc.bin.1.trans hc.rat.1)
    simpa using H0
  have hr : ((ratioQ c).hi : ℝ) ≤ 25 := by exact_mod_cast hc.rat.2.trans hc.bin.2
  exact ⟨hc.lt,hc.rt,hc.ll,hc.rl,⟨z.xl,z.xr,tail_of_box _ hc.lv z.hx,
    tail_of_box _ hc.rv z.hz,hl.trans H.1,H.2.trans hr⟩,inBand_hull p c hc z ht⟩

def extension (c d : Chart) : Bool :=
  c.arms.left.isPrefixOf d.arms.left && c.arms.right.isPrefixOf d.arms.right &&
  decide (totalLength c.arms < totalLength d.arms)

def cert (p : Profile) (c : Chart) (children : List Chart) : Bool :=
  ready p c &&
  FiniteCover.check (fun d : Chart => ⟨(inner d).lo,(inner d).hi⟩)
    (fun x y => decide (x ≤ y)) (fun d => ready p d && extension c d)
    (outer c).lo (outer c).hi children

theorem cert_sound (p : Profile) (c : Chart) (children : List Chart)
    (h : cert p c children = true) (z : Values c) {t : ℝ} (ht : inBand z t) :
    ∃ d ∈ children, Ready p d ∧ Extends c.arms d.arms ∧
      totalLength c.arms < totalLength d.arms ∧
      ∀ w : Values d, inBand w t ∧ Physical p t d.arms := by
  have hc := ready_sound p c (Bool.and_eq_true_iff.mp h).1
  have hr := outer_sound p c hc z ht
  obtain ⟨d,hd,ok,hm⟩ := FiniteCover.check_sound
    (fun d : Chart => ⟨(inner d).lo,(inner d).hi⟩)
    (fun x y : ℚ => decide (x ≤ y)) (fun d => ready p d && extension c d)
    (fun x => (x : ℝ)) (by intro a b hb; exact_mod_cast of_decide_eq_true hb)
    (outer c).lo (outer c).hi children (Bool.and_eq_true_iff.mp h).2 t hr
  have dr := ready_sound p d (Bool.and_eq_true_iff.mp ok).1
  have de := (Bool.and_eq_true_iff.mp ok).2
  simp only [extension,Bool.and_eq_true,List.isPrefixOf_iff_prefix,decide_eq_true_eq] at de
  refine ⟨d,hd,dr,de.1,de.2,?_⟩
  intro w
  exact ⟨inner_sound p d dr w hm,inBand_physical p d dr w (inner_sound p d dr w hm)⟩

#print axioms inBand_physical
#print axioms cert_sound
end Berstein.DirectChart
