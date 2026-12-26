import HazelFlagHeight19

/-! Exact local-arrival endpoint receipts. Integer binary-search
choices are untrusted; acceptance checks the strict exterior tests
and the child shape/ratio clipping against rational envelopes. -/
namespace Berstein.HazelArrivalReceipt19
open Berstein.HazelLocalArrival35 Berstein.AdaptiveHazelTraceCheck
open Berstein.AdaptiveHazelPacket Berstein.AdaptiveWidthGeometry
set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

def affineR (a b h : Rat) : Rat := (1-h)*a+h*b
def projR (a b c d r h : Rat) : Rat :=
  Berstein.AdaptiveBudPacket.mix (affineR a b h) (affineR c d h) r
def upperR (a b c d r₀ r₁ h : Rat) : Rat :=
  max (projR a b c d r₀ h) (projR a b c d r₁ h)
def lowerR (a b c d r₀ r₁ h : Rat) : Rat :=
  min (projR a b c d r₀ h) (projR a b c d r₁ h)

theorem upper_cast (a b c d r₀ r₁ h : Rat) :
    (upperR a b c d r₀ r₁ h:ℝ)=highEnvelope a b c d r₀ r₁ h := by
  simp [upperR,projR,affineR,highEnvelope,projection,affine,
    Berstein.AdaptiveBudPacket.mix,Berstein.AdaptiveWidth.mix,Rat.cast_max]
theorem lower_cast (a b c d r₀ r₁ h : Rat) :
    (lowerR a b c d r₀ r₁ h:ℝ)=lowEnvelope a b c d r₀ r₁ h := by
  simp [lowerR,projR,affineR,lowEnvelope,projection,affine,
    Berstein.AdaptiveBudPacket.mix,Berstein.AdaptiveWidth.mix,Rat.cast_min]

def heightCuts (a₀ b₀ c₀ d₀ a₁ b₁ c₁ d₁ r₀ r₁ lo hi l r needLo needHi : Rat) : Bool :=
  decide (a₀≤b₀ ∧ c₀≤d₀ ∧ a₁≤b₁ ∧ c₁≤d₁ ∧ 0≤r₀ ∧ r₀≤r₁ ∧
    lo≤l ∧ l<r ∧ r≤hi ∧ needLo≤needHi ∧
    (l≤lo ∨ upperR a₁ b₁ c₁ d₁ r₀ r₁ l<needLo) ∧
    (hi≤r ∨ needHi<lowerR a₀ b₀ c₀ d₀ r₀ r₁ r))

theorem heightCuts_sound {a₀ b₀ c₀ d₀ a₁ b₁ c₁ d₁ r₀ r₁ lo hi l r needLo needHi : Rat}
    (hc : heightCuts a₀ b₀ c₀ d₀ a₁ b₁ c₁ d₁ r₀ r₁ lo hi l r needLo needHi=true)
    {q z : ℝ} (hq : (lo:ℝ)≤q ∧ q≤(hi:ℝ))
    (hz : lowEnvelope a₀ b₀ c₀ d₀ r₀ r₁ q≤z ∧ z≤highEnvelope a₁ b₁ c₁ d₁ r₀ r₁ q)
    (hn : (needLo:ℝ)≤z ∧ z≤(needHi:ℝ)) :
    (l:ℝ)≤q ∧ q≤(r:ℝ) := by
  unfold heightCuts at hc
  obtain ⟨ha,hb,hd,he,hr₀,hr₁,_,_,_,_,hl,hh⟩ := of_decide_eq_true hc
  have hr₀' : (0:ℝ)≤r₀ := by exact_mod_cast hr₀
  have hr₁' : (0:ℝ)≤r₁ := by exact_mod_cast hr₀.trans hr₁
  apply preimage_box_of_edges
    (low_mono (by exact_mod_cast ha) (by exact_mod_cast hb) hr₀' hr₁')
    (high_mono (by exact_mod_cast hd) (by exact_mod_cast he) hr₀' hr₁')
    hq.1 hq.2 hz hn
  · rcases hl with h|h
    · exact Or.inl (by exact_mod_cast h)
    · right
      rw [←upper_cast]
      exact_mod_cast h
  · rcases hh with h|h
    · exact Or.inl (by exact_mod_cast h)
    · right
      rw [←lower_cast]
      exact_mod_cast h

def imageBoxR : List Nat → Rat → Rat → Bnd
  | [],a,b => (a,b)
  | d::ds,a,b =>
    let z := imageBoxR ds a b
    (1/((d:Rat)+z.2),1/((d:Rat)+z.1))

theorem imageBoxR_cast (w : List Nat) (a b : Rat) :
    ((imageBoxR w a b).1:ℝ)=(imageBox w a b).1 ∧
    ((imageBoxR w a b).2:ℝ)=(imageBox w a b).2 := by
  induction w with
  | nil => exact ⟨rfl,rfl⟩
  | cons d w ih =>
    simp only [imageBoxR,imageBox,Rat.cast_div,Rat.cast_one,Rat.cast_add,Rat.cast_natCast]
    rw [ih.1,ih.2]
    exact ⟨rfl,rfl⟩

def shapeClip (w : List Nat) (a b lo hi fullLo fullHi : Rat) : Bool :=
  let im := imageBoxR w.reverse a b
  decide (0≤a ∧ a≤b ∧ fullLo≤lo ∧ lo≤hi ∧ hi≤fullHi ∧
    (lo=fullLo ∨ lo ≤ im.1) ∧ (hi=fullHi ∨ im.2 ≤ hi))

theorem shapeClip_sound {w : List Nat} {a b lo hi fullLo fullHi : Rat}
    (hc : shapeClip w a b lo hi fullLo fullHi=true)
    {x : ℝ} (ha : (a:ℝ)≤x) (hb : x≤(b:ℝ))
    (hd : ∀ d∈w, 0<d)
    (hfull : (fullLo:ℝ)≤wordImage w.reverse x ∧ wordImage w.reverse x≤(fullHi:ℝ)) :
    (lo:ℝ)≤wordImage w.reverse x ∧ wordImage w.reverse x≤(hi:ℝ) := by
  unfold shapeClip at hc
  obtain ⟨h0,_,_,_,_,hl,hhi⟩ := of_decide_eq_true hc
  have H := imageBox_sound w.reverse (by exact_mod_cast h0) ha hb (fun d h => hd d (by simpa using h))
  have hc := imageBoxR_cast w.reverse a b
  constructor
  · rcases hl with hl|hl
    · simpa [hl] using hfull.1
    · have hh : (lo:ℝ)≤(imageBoxR w.reverse a b).1 := by exact_mod_cast hl
      rw [hc.1] at hh
      exact hh.trans H.2.1
  · rcases hhi with hh|hh
    · simpa [hh] using hfull.2
    · have hh' : ((imageBoxR w.reverse a b).2:ℝ)≤hi := by exact_mod_cast hh
      rw [hc.2] at hh'
      exact H.2.2.trans hh'

/-- Closed ratio-bin clipping: an endpoint is removed only strictly
outside the outer feasible ratio range. -/
theorem ratio_clip_sound {lo hi a b L U x : ℝ}
    (hx : lo≤x ∧ x≤hi) (houter : L≤x ∧ x≤U)
    (hl : a≤lo ∨ a<L) (hh : hi≤b ∨ U<b) : a≤x ∧ x≤b := by
  constructor
  · rcases hl with h|h
    · exact h.trans hx.1
    · exact h.le.trans houter.1
  · rcases hh with h|h
    · exact hx.2.trans h
    · exact houter.2.trans h.le

#print axioms heightCuts_sound
#print axioms shapeClip_sound
#print axioms ratio_clip_sound
end Berstein.HazelArrivalReceipt19
