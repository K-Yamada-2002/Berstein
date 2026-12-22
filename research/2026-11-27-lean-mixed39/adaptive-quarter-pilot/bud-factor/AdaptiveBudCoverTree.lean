import AdaptiveBudExactAnchors

namespace Berstein.AdaptiveBudCoverTree

abbrev Band := Rat × Rat
def Contains (b : Band) (x : ℝ) : Prop := (b.1 : ℝ) ≤ x ∧ x ≤ (b.2 : ℝ)
def Covers (bs : List Band) (x : ℝ) : Prop := ∃ b ∈ bs, Contains b x

/-- Closed residuals keep the boundaries of the deleted piece. -/
def eraseOne (p d : Band) : List Band :=
  if d.2 ≤ p.1 || p.2 ≤ d.1 || d.2 ≤ d.1 then [p]
  else (if p.1 < d.1 then [(p.1,d.1)] else []) ++
       (if d.2 < p.2 then [(d.2,p.2)] else [])

theorem eraseOne_sound {p d : Band} {x : ℝ} (hp : Contains p x) :
    Contains d x ∨ Covers (eraseOne p d) x := by
  by_cases hd : Contains d x
  · exact Or.inl hd
  right
  unfold eraseOne
  split
  · exact ⟨p,by simp,hp⟩
  · by_cases hleft : x < (d.1:ℝ)
    · have hl : (p.1:ℝ) < d.1 := hp.1.trans_lt hleft
      have hl' : p.1 < d.1 := by exact_mod_cast hl
      refine ⟨(p.1,d.1),?_,hp.1,hleft.le⟩
      simp [hl']
    · have hright : (d.2:ℝ) < x := by
        unfold Contains at hd
        push_neg at hd
        exact hd (le_of_not_gt hleft)
      have hr : (d.2:ℝ) < p.2 := hright.trans_le hp.2
      have hr' : d.2 < p.2 := by exact_mod_cast hr
      refine ⟨(d.2,p.2),?_,hright.le,hp.2⟩
      simp [hr']

def erase (need : List Band) (d : Band) : List Band := need.flatMap (fun p => eraseOne p d)

theorem erase_sound {need : List Band} {d : Band} {x : ℝ} (hx : Covers need x) :
    Contains d x ∨ Covers (erase need d) x := by
  obtain ⟨p,hp,hx⟩ := hx
  rcases eraseOne_sound (d := d) hx with h|⟨p',hp',hx'⟩
  · exact Or.inl h
  · exact Or.inr ⟨p',List.mem_flatMap.mpr ⟨p,hp,hp'⟩,hx'⟩

def residual (need : List Band) : List Band → List Band
  | [] => need
  | d::ds => residual (erase need d) ds

theorem residual_sound {need ds : List Band} {x : ℝ} (hx : Covers need x) :
    Covers ds x ∨ Covers (residual need ds) x := by
  induction ds generalizing need with
  | nil => exact Or.inr hx
  | cons d ds ih =>
    rcases erase_sound (d := d) hx with h|h
    · exact Or.inl ⟨d,by simp,h⟩
    · rcases ih h with ⟨p,hp,hx⟩|h'
      · exact Or.inl ⟨p,List.mem_cons_of_mem _ hp,hx⟩
      · exact Or.inr h'

structure Box where
  left : Band
  right : Band
  ratio : Band
  deriving DecidableEq

def InBox (b : Box) (a c r : ℝ) : Prop :=
  Contains b.left a ∧ Contains b.right c ∧ Contains b.ratio r

inductive Axis
  | left | right | ratio
  deriving DecidableEq

def splitBox (b : Box) (ax : Axis) (k : Rat) : Box × Box :=
  match ax with
  | .left => ({b with left := (b.left.1,k)}, {b with left := (k,b.left.2)})
  | .right => ({b with right := (b.right.1,k)}, {b with right := (k,b.right.2)})
  | .ratio => ({b with ratio := (b.ratio.1,k)}, {b with ratio := (k,b.ratio.2)})

theorem splitBox_sound {b : Box} {a c r : ℝ} (h : InBox b a c r) (ax : Axis) (k : Rat) :
    InBox (splitBox b ax k).1 a c r ∨ InBox (splitBox b ax k).2 a c r := by
  obtain ⟨hl,hr,ht⟩ := h
  cases ax
  · by_cases h : a ≤ (k:ℝ)
    · exact Or.inl ⟨⟨hl.1,h⟩,hr,ht⟩
    · exact Or.inr ⟨⟨le_of_not_ge h,hl.2⟩,hr,ht⟩
  · by_cases h : c ≤ (k:ℝ)
    · exact Or.inl ⟨hl,⟨hr.1,h⟩,ht⟩
    · exact Or.inr ⟨hl,⟨le_of_not_ge h,hr.2⟩,ht⟩
  · by_cases h : r ≤ (k:ℝ)
    · exact Or.inl ⟨hl,hr,⟨ht.1,h⟩⟩
    · exact Or.inr ⟨hl,hr,⟨le_of_not_ge h,ht.2⟩⟩

structure Donated (C : Type) where
  band : Band
  certificate : C

inductive CoverTree (C : Type)
  | leaf (ds : List (Donated C))
  | split (ds : List (Donated C)) (ax : Axis) (k : Rat) (a b : CoverTree C)

def check {C : Type} (donorCheck : Box → Donated C → Bool) (b : Box) (need : List Band) : CoverTree C → Bool
  | .leaf ds => ds.all (donorCheck b) && (residual need (ds.map Donated.band)).isEmpty
  | .split ds ax k a c =>
    let rem := residual need (ds.map Donated.band)
    let kids := splitBox b ax k
    ds.all (donorCheck b) && check donorCheck kids.1 rem a && check donorCheck kids.2 rem c

/-- A generic finite-closure proof for any sound donor checker. Good is
the downstream real successor relation, not infinite realization. -/
theorem check_sound {C : Type} {donorCheck : Box → Donated C → Bool}
    {Good : ℝ → ℝ → ℝ → ℝ → Prop}
    (donor_sound : ∀ b d a c r x, donorCheck b d = true → InBox b a c r →
      Contains d.band x → Good a c r x)
    {b : Box} {need : List Band} {a c r x : ℝ} {tree : CoverTree C}
    (hb : InBox b a c r) (hx : Covers need x) (hc : check donorCheck b need tree = true) :
    Good a c r x := by
  induction tree generalizing b need with
  | leaf ds =>
    obtain ⟨hds,hrem⟩ := Bool.and_eq_true_iff.mp hc
    rcases residual_sound (ds := ds.map Donated.band) hx with h|h
    · obtain ⟨p,hp,hx'⟩ := h
      obtain ⟨d,hd,rfl⟩ := List.mem_map.mp hp
      exact donor_sound b d a c r x (List.all_eq_true.mp hds d hd) hb hx'
    · have hnil : residual need (ds.map Donated.band) = [] := by simpa using hrem
      rw [hnil] at h
      simp [Covers] at h
  | split ds ax k l u ihl ihu =>
    obtain ⟨h0,hright⟩ := Bool.and_eq_true_iff.mp hc
    obtain ⟨hds,hleft⟩ := Bool.and_eq_true_iff.mp h0
    rcases residual_sound (ds := ds.map Donated.band) hx with h|h
    · obtain ⟨p,hp,hx'⟩ := h
      obtain ⟨d,hd,rfl⟩ := List.mem_map.mp hp
      exact donor_sound b d a c r x (List.all_eq_true.mp hds d hd) hb hx'
    · rcases splitBox_sound hb ax k with hB|hB
      · exact ihl hB h hleft
      · exact ihu hB h hright

#print axioms eraseOne_sound
#print axioms residual_sound
#print axioms splitBox_sound
#print axioms check_sound
end Berstein.AdaptiveBudCoverTree
