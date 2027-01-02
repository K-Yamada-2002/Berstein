import AdaptiveWidthGeometry

/-! Exact decoding of the two entrance seeds under finite continued-fraction
prefixes. The seeds are not interchangeable, and the prefix is unique.
This is independent of the row table, chart state and finite mesh. -/
namespace Berstein.HazelSeedDecode19
open Berstein.AdaptiveWidthGeometry
def Digits (w : List Nat) : Prop := ∀ d∈w, 1≤d ∧ d≤3
noncomputable def seed (b : Bool) : ℝ := if b then 8/13 else 10/13
def UnitBand (x : ℝ) : Prop := (5/19:ℝ)≤x ∧ x≤(4/5:ℝ)

theorem seed_band (b : Bool) : UnitBand (seed b) := by cases b <;> norm_num [seed,UnitBand]

theorem image_band {w : List Nat} (hw : Digits w) (b : Bool) : UnitBand (wordImage w (seed b)) := by
  induction w with
  | nil => exact seed_band b
  | cons d ds ih =>
    obtain ⟨hlo,hhi⟩ := ih (fun k hk => hw k (by simp [hk]))
    obtain ⟨hd,hd'⟩ := hw d (by simp)
    have hd0 : (1:ℝ)≤d := by exact_mod_cast hd
    have hd1 : (d:ℝ)≤3 := by exact_mod_cast hd'
    have hp : 0<(d:ℝ)+wordImage ds (seed b) := by linarith
    constructor
    · simp only [wordImage]; apply (le_div_iff₀ hp).mpr; linarith
    · simp only [wordImage]; apply (div_le_iff₀ hp).mpr; linarith

/-- These six rational values are the intermediate inverse images of the
two seeds. They cannot be attained by prepending any finite legal word
to either seed. The proof is induction on the word, not a bounded search. -/
def Intermediate (x : ℝ) : Prop :=
  x=5/8 ∨ x=3/5 ∨ x=2/3 ∨ x=1/2 ∨ x=3/10 ∨ x=1/3

theorem intermediate_step {x : ℝ} {d : Nat} (hx : UnitBand x)
    (hd : 1≤d ∧ d≤3) (h : Intermediate (1/((d:ℝ)+x))) :
    Intermediate x := by
  obtain ⟨hlo,hhi⟩ := hx
  have hD : (1:ℝ)≤d := by exact_mod_cast hd.1
  have hp : 0<(d:ℝ)+x := by linarith
  have hdCases : d=1∨d=2∨d=3 := by omega
  unfold Intermediate at h ⊢
  rcases h with h|h|h|h|h|h <;>
    have H := (div_eq_iff (ne_of_gt hp)).mp h <;>
    rcases hdCases with rfl|rfl|rfl <;> norm_num at H
  all_goals
    first
    | linarith
    | apply Or.inl; linarith
    | apply Or.inr; apply Or.inl; linarith
    | apply Or.inr; apply Or.inr; apply Or.inl; linarith
    | apply Or.inr; apply Or.inr; apply Or.inr; apply Or.inl; linarith
    | apply Or.inr; apply Or.inr; apply Or.inr; apply Or.inr; apply Or.inl; linarith
    | apply Or.inr; apply Or.inr; apply Or.inr; apply Or.inr; apply Or.inr; linarith

theorem no_intermediate {w : List Nat} (hw : Digits w) (b : Bool) :
    ¬ Intermediate (wordImage w (seed b)) := by
  induction w with
  | nil => cases b <;> norm_num [Intermediate,wordImage,seed]
  | cons d ds ih =>
    intro h
    have hs : Digits ds := fun k hk => hw k (by simp [hk])
    apply ih hs
    exact intermediate_step (image_band hs b) (hw d (by simp)) h

theorem seed_inverse {x : ℝ} {d : Nat} {b : Bool}
    (hx : UnitBand x) (hd : 1≤d ∧ d≤3)
    (h : 1/((d:ℝ)+x)=seed b) : Intermediate x := by
  obtain ⟨hlo,hhi⟩ := hx
  have hD : (1:ℝ)≤d := by exact_mod_cast hd.1
  have hp : 0<(d:ℝ)+x := by linarith
  have hdCases : d=1∨d=2∨d=3 := by omega
  have H := (div_eq_iff (ne_of_gt hp)).mp h
  unfold Intermediate
  cases b <;> rcases hdCases with rfl|rfl|rfl <;> norm_num [seed] at H
  all_goals
    first
    | linarith
    | apply Or.inl; linarith
    | apply Or.inr; apply Or.inr; apply Or.inr; apply Or.inr; apply Or.inl; linarith

theorem seed_not_nonempty {d : Nat} {w : List Nat} {b c : Bool}
    (hw : Digits (d::w)) : wordImage (d::w) (seed b)≠seed c := by
  intro h
  have hs : Digits w := fun k hk => hw k (by simp [hk])
  exact no_intermediate hs b (seed_inverse (image_band hs b) (hw d (by simp)) h)

theorem decode_step {d e : Nat} {x y : ℝ}
    (hd : 1≤d ∧ d≤3) (he : 1≤e ∧ e≤3)
    (hx : UnitBand x) (hy : UnitBand y)
    (h : 1/((d:ℝ)+x)=1/((e:ℝ)+y)) : d=e ∧ x=y := by
  obtain ⟨hxl,hxh⟩ := hx
  obtain ⟨hyl,hyh⟩ := hy
  have hd' : (1:ℝ)≤d := by exact_mod_cast hd.1
  have he' : (1:ℝ)≤e := by exact_mod_cast he.1
  have hp : 0<(d:ℝ)+x := by linarith
  have hq : 0<(e:ℝ)+y := by linarith
  have H := (div_eq_div_iff (ne_of_gt hp) (ne_of_gt hq)).mp h
  have hdCases : d=1∨d=2∨d=3 := by omega
  have heCases : e=1∨e=2∨e=3 := by omega
  rcases hdCases with rfl|rfl|rfl <;> rcases heCases with rfl|rfl|rfl <;> norm_num at H ⊢ <;> linarith

theorem decode {u v : List Nat} {b c : Bool}
    (hu : Digits u) (hv : Digits v)
    (h : wordImage u (seed b)=wordImage v (seed c)) : u=v ∧ b=c := by
  induction u generalizing v with
  | nil =>
    cases v with
    | nil =>
      constructor
      · rfl
      · cases b <;> cases c
        all_goals first | rfl | exfalso; norm_num [wordImage,seed] at h
    | cons e es =>
      exact (seed_not_nonempty hv h.symm).elim
  | cons d ds ih =>
    cases v with
    | nil => exact (seed_not_nonempty hu h).elim
    | cons e es =>
      have hd : Digits ds := fun k hk => hu k (by simp [hk])
      have he : Digits es := fun k hk => hv k (by simp [hk])
      obtain ⟨hde,hx⟩ := decode_step (hu d (by simp)) (hv e (by simp))
        (image_band hd b) (image_band he c) h
      obtain ⟨ht,hs⟩ := ih hd he hx
      exact ⟨by simp [hde,ht],hs⟩

#print axioms no_intermediate
#print axioms seed_not_nonempty
#print axioms decode
end Berstein.HazelSeedDecode19
