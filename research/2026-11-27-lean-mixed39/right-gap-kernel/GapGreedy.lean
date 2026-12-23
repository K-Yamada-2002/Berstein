import GapFinite
import GapOrder

namespace Berstein.GapGreedy
open HallRay.ContinuedFraction GapWindows GapOrder GapFinite

def get (w : Word) (i : ℕ) : PartialQuotient := w[i]?.getD ⟨1, by decide⟩

structure Path where
  stem : Word
  cycle : Word

def stream (p : Path) (i : ℕ) : PartialQuotient :=
  if i < p.stem.length then get p.stem i
  else get p.cycle ((i - p.stem.length) % p.cycle.length)

theorem stream_period (p : Path) (i : ℕ) (hi : p.stem.length ≤ i) :
    stream p (i + p.cycle.length) = stream p i := by
  unfold stream
  rw [if_neg (by omega), if_neg (by omega)]
  rw [show i + p.cycle.length - p.stem.length =
    (i-p.stem.length)+p.cycle.length by omega, Nat.add_mod_right]

def ending (u : ℕ → PartialQuotient) (i : ℕ) (d : PartialQuotient) (w : Word) : Bool :=
  decide (w.length ≤ i+1) && (List.range w.length).all fun j =>
    decide ((if j=0 then d else u (i-j)) = get w.reverse j)

def badStep (p : Path) (maximize : Bool) (i : ℕ) : Bool :=
  alphabet.all fun d => !better maximize i d (stream p i) ||
    bans.any (ending (stream p) i d)

def validates (p : Path) (maximize : Bool) : Bool :=
  (List.range (p.stem.length + 14 + p.cycle.length)).all fun i =>
    if i < 19 then true else badStep p maximize i

theorem bans_length (w : Word) (hw : w ∈ bans) : w.length ≤ 14 := by
  have hh : bans.all (fun w => decide (w.length ≤ 14)) = true := by decide +kernel
  exact of_decide_eq_true (List.all_eq_true.mp hh w hw)

private theorem all_congr_mem {α : Type} {p q : α → Bool} (xs : List α)
    (h : ∀ a ∈ xs, p a = q a) : xs.all p = xs.all q := by
  induction xs with
  | nil => rfl
  | cons a xs ih =>
    simp only [List.all_cons]
    rw [h a (by simp), ih (fun b hb => h b (by simp [hb]))]

private theorem any_congr_mem {α : Type} {p q : α → Bool} (xs : List α)
    (h : ∀ a ∈ xs, p a = q a) : xs.any p = xs.any q := by
  induction xs with
  | nil => rfl
  | cons a xs ih =>
    simp only [List.any_cons]
    rw [h a (by simp), ih (fun b hb => h b (by simp [hb]))]

theorem ending_period (p : Path) (i : ℕ) (d : PartialQuotient) (w : Word)
    (hw : w.length ≤ 14) (hi : p.stem.length+14 ≤ i) :
    ending (stream p) (i+p.cycle.length) d w = ending (stream p) i d w := by
  unfold ending
  rw [show decide (w.length ≤ i+p.cycle.length+1) = true by apply decide_eq_true; omega,
    show decide (w.length ≤ i+1) = true by apply decide_eq_true; omega]
  congr 1
  apply all_congr_mem _
  intro j hj
  have hj' := List.mem_range.mp hj
  split <;> rename_i hz
  · simp [hz]
  · rw [show i+p.cycle.length-j = (i-j)+p.cycle.length by omega,
      stream_period p (i-j) (by omega)]

theorem bad_period (p : Path) (maximize : Bool) (i : ℕ) (hi : p.stem.length+14 ≤ i)
    (he : p.cycle.length % 2 = 0) :
    badStep p maximize (i+p.cycle.length) = badStep p maximize i := by
  unfold badStep
  apply all_congr_mem _
  intro d hd
  rw [stream_period p i (by omega)]
  have hpar : (i+p.cycle.length)%2 = i%2 := by omega
  unfold better
  rw [hpar]
  congr 1
  apply any_congr_mem _
  intro w hw
  exact ending_period p i d w (bans_length w hw) hi

theorem all_steps (p : Path) (maximize : Bool) (hpos : 0 < p.cycle.length)
    (hper : p.cycle.length % 2 = 0) (hstem : 19 ≤ p.stem.length)
    (hv : validates p maximize = true) (i : ℕ) (hi : 19 ≤ i) :
    badStep p maximize i = true := by
  induction i using Nat.strong_induction_on with
  | h i ih =>
    by_cases hh : i < p.stem.length+14+p.cycle.length
    · have he := List.all_eq_true.mp hv i (List.mem_range.mpr hh)
      simpa only [if_neg (Nat.not_lt_of_ge hi)] using he
    · let j := i-p.cycle.length
      have hj : j+p.cycle.length = i := by dsimp [j]; omega
      rw [← hj, bad_period p maximize j (by dsimp [j]; omega) hper]
      exact ih j (by dsimp [j]; omega) (by dsimp [j]; omega)

def Avoids (u : ℕ → PartialQuotient) : Prop :=
  ∀ w ∈ bans, ∀ s : ℕ, ¬ ∀ (j : ℕ) (hj : j < w.length), u (s+j) = w[j]

theorem forbids_improvement {u : ℕ → PartialQuotient} {p : Path} {i : ℕ}
    (hu : Avoids u) (hprev : ∀ j < i, u j = stream p j)
    {w : Word} (hw : w ∈ bans) (he : ending (stream p) i (u i) w = true) : False := by
  simp only [ending, Bool.and_eq_true] at he
  have hp := he
  have hlen : w.length ≤ i+1 := of_decide_eq_true hp.1
  apply hu w hw (i+1-w.length)
  intro j hj
  let k := w.length-1-j
  have hk : k < w.length := by dsimp [k]; omega
  have heq := of_decide_eq_true (List.all_eq_true.mp hp.2 k (List.mem_range.mpr hk))
  have hg : get w.reverse k = w[j] := by
    unfold get
    rw [List.getElem?_eq_getElem (by simpa using hk)]
    simp only [List.getElem_reverse]
    have hjk : w.length - 1 - k = j := by dsimp [k]; omega
    simp only [hjk, Option.getD_some]
  rw [hg] at heq
  have ha : i+1-w.length+j = i-k := by dsimp [k]; omega
  rw [ha]
  by_cases hz : k = 0
  · simpa only [hz, if_pos, Nat.sub_zero] using heq
  · rw [if_neg hz] at heq
    rw [hprev _ (by omega)]
    exact heq

theorem certifies {u : ℕ → PartialQuotient} (p : Path) (maximize : Bool)
    (hpos : 0 < p.cycle.length) (hper : p.cycle.length % 2 = 0)
    (hstem : 19 ≤ p.stem.length) (hv : validates p maximize = true)
    (hu : Avoids u) (hp : ∀ j < 19, u j = stream p j)
    (hd : ∀ j, (u j).val ≤ 4) (hc : ∀ j, (stream p j).val ≤ 4) :
    if maximize then cf u ≤ cf (stream p) else cf (stream p) ≤ cf u := by
  apply extremal_of_no_better maximize hd hc
  intro i hprev
  by_cases hi : i < 19
  · simp [hp i hi, better]
  · have h := List.all_eq_true.mp (all_steps p maximize hpos hper hstem hv i (by omega))
      _ (mem_alphabet (u i) (hd i))
    by_contra! hb
    have hb' : better maximize i (u i) (stream p i) = true := by simpa using hb
    rw [hb'] at h
    simp only [Bool.not_true, Bool.false_or] at h
    obtain ⟨w, hw, he⟩ := List.any_eq_true.mp h
    exact forbids_improvement hu hprev hw he

#print axioms certifies
end Berstein.GapGreedy
