import AdaptiveState0

namespace Berstein.AdaptiveQuarter

open Berstein QBounds
set_option maxRecDepth 40000
set_option maxHeartbeats 8000000

/-- Arithmetic certificate for a labelled transition. An edge says to append
    digit d to the forward continued-fraction prefix. -/
structure ShapeEdge where
  src : Nat
  digit : Nat
  dst : Nat
  deriving DecidableEq, Repr

def shapeImage (d : Nat) (b : QBounds) : QBounds :=
  (b.add (point d)).invPos

def subBox (b c : QBounds) : Prop := c.lo ≤ b.lo ∧ b.hi ≤ c.hi

instance (b c : QBounds) : Decidable (subBox b c) := by
  unfold subBox
  infer_instance

theorem subBox_sound {b c : QBounds} {x : ℝ} (h : subBox b c)
    (hx : b.mem x) : c.mem x := by
  exact ⟨(by exact_mod_cast h.1 : (c.lo : ℝ) ≤ b.lo).trans hx.1,
    hx.2.trans (by exact_mod_cast h.2 : (b.hi : ℝ) ≤ c.hi)⟩

theorem shapeImage_sound {d : Nat} {b : QBounds} {x : ℝ}
    (hx : b.mem x) (hp : 0 < b.lo + (d : ℚ)) :
    (shapeImage d b).mem (1 / (x + d)) := by
  apply invPos_sound
  · exact add_sound _ _ _ _ hx (by simpa using point_sound (d : ℚ))
  · simpa [QBounds.add, QBounds.point] using hp

def checkShapeEdge (box : Nat → QBounds) (n : Nat) (e : ShapeEdge) : Bool :=
  decide (e.src < n ∧ e.dst < n ∧ 1 ≤ e.digit ∧ e.digit ≤ 3 ∧
    0 < (box e.src).lo + (e.digit : ℚ) ∧
    subBox (shapeImage e.digit (box e.src)) (box e.dst))

theorem checkShapeEdge_sound {box : Nat → QBounds} {n : Nat} {e : ShapeEdge}
    (ok : checkShapeEdge box n e = true) {x : ℝ} (hx : (box e.src).mem x) :
    (box e.dst).mem (1 / (x + e.digit)) := by
  obtain ⟨_, _, _, _, hp, hsub⟩ := of_decide_eq_true ok
  exact subBox_sound hsub (shapeImage_sound hx hp)

/-- The ratio of denominators after appending one digit. -/
theorem ratio_append {c d : ℝ} (hd : 0 < d) {k : Nat}
    (hp : 0 < c + k*d) : d / (c + k*d) = 1 / (c/d + k) := by
  have h : c / d + (k : ℝ) ≠ 0 := by
    rw [div_add' c (k : ℝ) d (ne_of_gt hd)]
    exact div_ne_zero (ne_of_gt hp) (ne_of_gt hd)
  field_simp

/-- Paths use the checked graph. The semantic link to the full program's
    chosen transition indices is not an assumption of this arithmetic lemma. -/
inductive ChartPath (edges : List ShapeEdge) : Nat → ℝ → Nat → ℝ → Prop
  | refl (s x) : ChartPath edges s x s x
  | step {s t : Nat} {x y : ℝ} (e : ShapeEdge) (he : e ∈ edges)
      (ht : e.src = t) (h : ChartPath edges s x t y) :
      ChartPath edges s x e.dst (1 / (y + e.digit))

theorem chartPath_sound {edges : List ShapeEdge} {box : Nat → QBounds} {n s t : Nat}
    {x y : ℝ} (ok : edges.all (checkShapeEdge box n) = true)
    (hx : (box s).mem x) (h : ChartPath edges s x t y) : (box t).mem y := by
  induction h with
  | refl => exact hx
  | step e he ht _ ih =>
    exact checkShapeEdge_sound ((List.all_eq_true.mp ok) e he) (by simpa only [ht] using ih hx)

def exactShapes : Nat → QBounds
  | 0 => ⟨(1849 / 3035), (13976593 / 22491493)⟩
  | 1 => ⟨(21519913 / 35323382), (5 / 8)⟩
  | 2 => ⟨(37 / 103), (26168002 / 66964495)⟩
  | 3 => ⟨(37013629 / 103031736), (1186 / 3035)⟩
  | 4 => ⟨(3035 / 4221), (40766557 / 55411736)⟩
  | 5 => ⟨(35323382 / 49126851), (103 / 140)⟩
  | 6 => ⟨(140 / 523), (19438286 / 72291451)⟩
  | 7 => ⟨(29229237 / 109191736), (4221 / 15698)⟩
  | 8 => ⟨(69482244 / 88165169), (43204069 / 54769248)⟩
  | 9 => ⟨(69482244 / 88165169), (523 / 663)⟩
  | 10 => ⟨(663 / 1186), (34884728 / 62377095)⟩
  | 11 => ⟨(36971437 / 66135915), (34884728 / 62377095)⟩
  | 12 => ⟨(58407518 / 91072239), (26168002 / 40796493)⟩
  | 13 => ⟨(58407518 / 91072239), (1186 / 1849)⟩
  | 14 => ⟨(8 / 29), (26168002 / 93132497)⟩
  | 15 => ⟨(21617482 / 78285915), (1186 / 4221)⟩
  | 16 => ⟨(4221 / 5407), (30975757 / 39529248)⟩
  | 17 => ⟨(49126851 / 62930320), (29 / 37)⟩
  | 18 => ⟨(1239626288 / 3026570441), (120068820 / 283257413)⟩
  | 19 => ⟨(1786944153 / 4121206171), (1037572968 / 2350010495)⟩
  | 20 => ⟨(1239626288 / 3026570441), (120068820 / 283257413)⟩
  | 21 => ⟨(1786944153 / 4121206171), (1037572968 / 2350010495)⟩
  | 22 => ⟨(1239626288 / 1786944153), (723933556 / 1020443115)⟩
  | 23 => ⟨(1239626288 / 1786944153), (723933556 / 1020443115)⟩
  | 24 => ⟨(140 / 243), (427423997 / 723933556)⟩
  | 25 => ⟨(29229237 / 50733262), (427423997 / 723933556)⟩
  | 26 => ⟨(381868453 / 607330775), (20073711 / 31638890)⟩
  | 27 => ⟨(381868453 / 607330775), (243 / 383)⟩
  | 28 => ⟨(383 / 1392), (240302778 / 872002357)⟩
  | 29 => ⟨(21357519 / 77623117), (240302778 / 872002357)⟩
  | 30 => ⟨(459979667 / 586738948), (30713144 / 39163675)⟩
  | 31 => ⟨(459979667 / 586738948), (1392 / 1775)⟩
  | 32 => ⟨(1775 / 4942), (140343679 / 390711141)⟩
  | 33 => ⟨(20658611 / 57518227), (140343679 / 390711141)⟩
  | 34 => ⟨(538274584 / 1996692205), (427423997 / 1578781550)⟩
  | 35 => ⟨(538274584 / 1996692205), (427423997 / 1578781550)⟩
  | 36 => ⟨(832793097 / 1058255419), (790031896 / 1003011187)⟩
  | 37 => ⟨(832793097 / 1058255419), (790031896 / 1003011187)⟩
  | 38 => ⟨(1239626288 / 4266196729), (120068820 / 403326233)⟩
  | 39 => ⟨(1786944153 / 5908150324), (1037572968 / 3387583463)⟩
  | 40 => ⟨(1239626288 / 4266196729), (120068820 / 403326233)⟩
  | 41 => ⟨(1786944153 / 5908150324), (1037572968 / 3387583463)⟩
  | 42 => ⟨(1786944153 / 2334262018), (1020443115 / 1316952674)⟩
  | 43 => ⟨(1786944153 / 2334262018), (1020443115 / 1316952674)⟩
  | 44 => ⟨(529086588 / 945826985), (558338435 / 985762432)⟩
  | 45 => ⟨(529086588 / 945826985), (558338435 / 985762432)⟩
  | 46 => ⟨(519980835 / 814499348), (226234913 / 352788564)⟩
  | 47 => ⟨(519980835 / 814499348), (226234913 / 352788564)⟩
  | 48 => ⟨(186092801 / 677615289), (322273239 / 1172560714)⟩
  | 49 => ⟨(186092801 / 677615289), (322273239 / 1172560714)⟩
  | 50 => ⟨(618523657 / 788522208), (268112276 / 341743679)⟩
  | 51 => ⟨(618523657 / 788522208), (268112276 / 341743679)⟩
  | 52 => ⟨(180269173 / 501967087), (188608777 / 525163914)⟩
  | 53 => ⟨(180269173 / 501967087), (188608777 / 525163914)⟩
  | 54 => ⟨(694680715 / 2622316729), (558338435 / 2102439302)⟩
  | 55 => ⟨(694680715 / 2622316729), (558338435 / 2102439302)⟩
  | _ => ⟨0, 0⟩

def shapeEdges : List ShapeEdge := [
  ⟨1, 1, 0⟩,
  ⟨13, 1, 0⟩,
  ⟨27, 1, 0⟩,
  ⟨47, 1, 0⟩,
  ⟨0, 1, 1⟩,
  ⟨12, 1, 1⟩,
  ⟨26, 1, 1⟩,
  ⟨46, 1, 1⟩,
  ⟨1, 2, 2⟩,
  ⟨5, 2, 2⟩,
  ⟨11, 2, 2⟩,
  ⟨17, 2, 2⟩,
  ⟨23, 2, 2⟩,
  ⟨25, 2, 2⟩,
  ⟨27, 2, 2⟩,
  ⟨43, 2, 2⟩,
  ⟨45, 2, 2⟩,
  ⟨47, 2, 2⟩,
  ⟨0, 2, 3⟩,
  ⟨4, 2, 3⟩,
  ⟨10, 2, 3⟩,
  ⟨16, 2, 3⟩,
  ⟨22, 2, 3⟩,
  ⟨24, 2, 3⟩,
  ⟨26, 2, 3⟩,
  ⟨42, 2, 3⟩,
  ⟨44, 2, 3⟩,
  ⟨46, 2, 3⟩,
  ⟨3, 1, 4⟩,
  ⟨2, 1, 5⟩,
  ⟨5, 3, 6⟩,
  ⟨4, 3, 7⟩,
  ⟨7, 1, 8⟩,
  ⟨6, 1, 9⟩,
  ⟨9, 1, 10⟩,
  ⟨8, 1, 11⟩,
  ⟨11, 1, 12⟩,
  ⟨10, 1, 13⟩,
  ⟨1, 3, 14⟩,
  ⟨11, 3, 14⟩,
  ⟨25, 3, 14⟩,
  ⟨45, 3, 14⟩,
  ⟨0, 3, 15⟩,
  ⟨10, 3, 15⟩,
  ⟨24, 3, 15⟩,
  ⟨44, 3, 15⟩,
  ⟨15, 1, 16⟩,
  ⟨14, 1, 17⟩,
  ⟨3, 2, 18⟩,
  ⟨20, 2, 18⟩,
  ⟨21, 2, 18⟩,
  ⟨33, 2, 18⟩,
  ⟨53, 2, 18⟩,
  ⟨7, 2, 19⟩,
  ⟨15, 2, 19⟩,
  ⟨29, 2, 19⟩,
  ⟨35, 2, 19⟩,
  ⟨40, 2, 19⟩,
  ⟨41, 2, 19⟩,
  ⟨49, 2, 19⟩,
  ⟨55, 2, 19⟩,
  ⟨2, 2, 20⟩,
  ⟨18, 2, 20⟩,
  ⟨19, 2, 20⟩,
  ⟨32, 2, 20⟩,
  ⟨52, 2, 20⟩,
  ⟨6, 2, 21⟩,
  ⟨14, 2, 21⟩,
  ⟨28, 2, 21⟩,
  ⟨34, 2, 21⟩,
  ⟨38, 2, 21⟩,
  ⟨39, 2, 21⟩,
  ⟨48, 2, 21⟩,
  ⟨54, 2, 21⟩,
  ⟨20, 1, 22⟩,
  ⟨21, 1, 22⟩,
  ⟨18, 1, 23⟩,
  ⟨19, 1, 23⟩,
  ⟨5, 1, 24⟩,
  ⟨23, 1, 24⟩,
  ⟨4, 1, 25⟩,
  ⟨22, 1, 25⟩,
  ⟨25, 1, 26⟩,
  ⟨24, 1, 27⟩,
  ⟨27, 3, 28⟩,
  ⟨26, 3, 29⟩,
  ⟨29, 1, 30⟩,
  ⟨28, 1, 31⟩,
  ⟨31, 2, 32⟩,
  ⟨30, 2, 33⟩,
  ⟨23, 3, 34⟩,
  ⟨22, 3, 35⟩,
  ⟨35, 1, 36⟩,
  ⟨34, 1, 37⟩,
  ⟨3, 3, 38⟩,
  ⟨20, 3, 38⟩,
  ⟨21, 3, 38⟩,
  ⟨33, 3, 38⟩,
  ⟨53, 3, 38⟩,
  ⟨7, 3, 39⟩,
  ⟨15, 3, 39⟩,
  ⟨29, 3, 39⟩,
  ⟨35, 3, 39⟩,
  ⟨40, 3, 39⟩,
  ⟨41, 3, 39⟩,
  ⟨49, 3, 39⟩,
  ⟨55, 3, 39⟩,
  ⟨2, 3, 40⟩,
  ⟨18, 3, 40⟩,
  ⟨19, 3, 40⟩,
  ⟨32, 3, 40⟩,
  ⟨52, 3, 40⟩,
  ⟨6, 3, 41⟩,
  ⟨14, 3, 41⟩,
  ⟨28, 3, 41⟩,
  ⟨34, 3, 41⟩,
  ⟨38, 3, 41⟩,
  ⟨39, 3, 41⟩,
  ⟨48, 3, 41⟩,
  ⟨54, 3, 41⟩,
  ⟨40, 1, 42⟩,
  ⟨41, 1, 42⟩,
  ⟨38, 1, 43⟩,
  ⟨39, 1, 43⟩,
  ⟨17, 1, 44⟩,
  ⟨31, 1, 44⟩,
  ⟨37, 1, 44⟩,
  ⟨43, 1, 44⟩,
  ⟨51, 1, 44⟩,
  ⟨16, 1, 45⟩,
  ⟨30, 1, 45⟩,
  ⟨36, 1, 45⟩,
  ⟨42, 1, 45⟩,
  ⟨50, 1, 45⟩,
  ⟨45, 1, 46⟩,
  ⟨44, 1, 47⟩,
  ⟨47, 3, 48⟩,
  ⟨46, 3, 49⟩,
  ⟨49, 1, 50⟩,
  ⟨48, 1, 51⟩,
  ⟨51, 2, 52⟩,
  ⟨50, 2, 53⟩,
  ⟨43, 3, 54⟩,
  ⟨42, 3, 55⟩
]

theorem shapeEdges_ok : shapeEdges.all (checkShapeEdge exactShapes 56) = true := by
  decide +kernel

theorem exact_chart_invariant {s t : Nat} {x y : ℝ}
    (hx : (exactShapes s).mem x) (h : ChartPath shapeEdges s x t y) :
    (exactShapes t).mem y :=
  chartPath_sound shapeEdges_ok hx h

theorem outwardState0 : subBox (exactShapes 0) sampleShape := by decide +kernel

theorem exact_chart_state0 {s : Nat} {x y : ℝ}
    (hx : (exactShapes s).mem x) (h : ChartPath shapeEdges s x 0 y) : sampleShape.mem y :=
  subBox_sound outwardState0 (exact_chart_invariant hx h)

/-- Replacing a valid destination by a narrow unrelated enclosure is rejected. -/
def corruptShapes (s : Nat) : QBounds :=
  if s = 0 then ⟨0, 0⟩ else exactShapes s

theorem bad_shape_reject :
    checkShapeEdge corruptShapes 56 ⟨1, 1, 0⟩ = false := by decide +kernel

/-- This tempting approximation is *not* a forward invariant. The
    same outer rounding at both ends of an edge can lose the tiny slack. -/
def roundShape (b : QBounds) : QBounds :=
  ⟨dy ((b.lo * (2^48 : ℚ)).floor), dy ((b.hi * (2^48 : ℚ)).ceil)⟩

theorem rounded_edges_reject :
    checkShapeEdge (roundShape ∘ exactShapes) 56 ⟨3, 1, 4⟩ = false ∧
    checkShapeEdge (roundShape ∘ exactShapes) 56 ⟨6, 1, 9⟩ = false := by
  decide +kernel

#print axioms rounded_edges_reject
#print axioms exact_chart_invariant
#print axioms exact_chart_state0
#print axioms bad_shape_reject

end Berstein.AdaptiveQuarter
