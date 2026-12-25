import HazelGuardSpan
import HazelRankRunBudget

/-! Radius-34 guard replay with directional removal of the outward
2313^5 word. The old ordinary bans are symmetric; the additional
period condition is checked only in the outward arm. The certificate
tree enumerator is untrusted. -/
namespace Berstein.HazelRankGuard34
open HallRay.ContinuedFraction Berstein.GuardCases Berstein.GuardTree
open Berstein.HazelPeriodPilot Berstein.Splice20

def cap : Rat := 431189978244994313001117328 / 10^26
def lower : Rat := 43118997824499431300111733 / 10^25
def upper : Rat := 4312/1000

def rightProfile : Profile := ⟨[1,1,1,1,1,1],[1,2,3,1],Berstein.HazelPad.profile.bans,cap⟩
def leftProfile : Profile := ⟨[1,2,3,1],[1,1,1,1,1,1],Berstein.HazelPad.profile.bans,cap⟩
def periodProfile : Profile := ⟨[],[],[cycleWord 0 20],cap⟩

def outwardSlice (ctr : Option Int) (l r : Word) : List Nat :=
  let w := wordOf l r
  match ctr with
  | none => w
  | some k => if 0 < k-(l.length:Int) then w
    else w.drop ((l.length:Int)-k+1).toNat

def impossible34 (p : Profile) (ctr : Option Int) (l r : Word) : Bool :=
  impossible p ctr l r || hasBan periodProfile (outwardSlice ctr l r)

def decode34 (enc : String) : Option Tree :=
  match parse 69 enc.toList with
  | some (t,[]) => some t
  | _ => none

def replay34 (p : Profile) (ctr : Option Int) (enc : String) : Bool :=
  match decode34 enc with
  | none => false
  | some t => check 34 (impossible34 p ctr) 3 p.cap [] [] t

theorem replay34_sound (p : Profile) (ctr : Option Int) (encoded : String)
    (h : replay34 p ctr encoded = true) (u v : Nat → PartialQuotient)
    (hu : ∀ i, (u i).val ≤ 3) (hv : ∀ i, (v i).val ≤ 3)
    (legal : ∀ i ≤ 34, ∀ j ≤ 34, impossible34 p ctr (pref u i) (pref v j) = false) :
    (3 : ℝ) + value 0 u + value 0 v ≤ (p.cap : ℝ) := by
  cases ht : decode34 encoded with
  | none => simp [replay34,ht] at h
  | some t =>
    have ht' : check 34 (impossible34 p ctr) 3 p.cap [] [] t = true := by
      simpa [replay34,ht] using h
    have H := check_sound 34 (impossible34 p ctr) 3 p.cap u v hu hv legal t
      0 (by decide) 0 (by decide)
    norm_num at H
    exact H (by simpa [pref] using ht')

def NoPositivePeriod (s : Int → Nat) : Prop :=
  ∀ j : Int, 0<j → window s j 20 ≠ cycleWord 0 20

theorem no_period_window {s : Int → Nat} (h : NoPositivePeriod s) {j : Int}
    (hj : 0<j) (n : Nat) : hasBan periodProfile (window s j n) = false := by
  apply (noBan_iff _ _).2
  apply avoids_window
  intro i b hlo hhi hb
  have H : b=cycleWord 0 20 := by simpa [periodProfile] using hb
  subst b
  rw [cycleWord_length]
  exact h i (by omega)

theorem near_outward_legal (p : Profile) (s : Int → PartialQuotient) (k : Int)
    (hk : 0 < k) (i j : Nat) (hc : (s k).val=3)
    (hf : ∀ z d, rootAt p z = some d → (s z).val = d)
    (hb : ArmAvoidance p (fun z => (s z).val))
    (hn : NoPositivePeriod (fun z => (s z).val)) :
    impossible34 p (some k) (pref (outwardLeft s k) i) (pref (outwardRight s k) j) = false := by
  unfold impossible34
  rw [near_impossible_of_stream p s k i j hc hf hb,Bool.false_or]
  unfold outwardSlice
  simp only [prefix_length]
  by_cases hpos : 0 < k-(i:Int)
  · rw [if_pos hpos,wordOf_stream s k i j hc]
    exact no_period_window hn hpos _
  · rw [if_neg hpos,wordOf_stream s k i j hc,drop_window]
    have H : (((i:Int)-k+1).toNat:Int) = (i:Int)-k+1 :=
      Int.toNat_of_nonneg (by omega)
    apply no_period_window hn
    omega

theorem bulk_outward_legal (p : Profile) (s : Int → PartialQuotient) (k : Int)
    (hk : 34 < k) (i j : Nat) (hi : i≤34) (_hj : j≤34) (hc : (s k).val=3)
    (hb : ArmAvoidance p (fun z => (s z).val))
    (hn : NoPositivePeriod (fun z => (s z).val)) :
    impossible34 p none (pref (outwardLeft s k) i) (pref (outwardRight s k) j) = false := by
  unfold impossible34
  apply Bool.or_eq_false_iff.mpr
  constructor
  · apply impossible_bulk_false
    rw [wordOf_stream s k i j hc]
    apply avoids_window
    intro z b hlo hhi hmem
    exact hb z b hmem (Or.inr (by omega))
  · unfold outwardSlice
    rw [wordOf_stream s k i j hc]
    exact no_period_window hn (by omega) _

structure Manifest where
  bulk : String
  right : Array String
  left : Array String

def allGuards (m : Manifest) : Bool :=
  m.right.size = 34 && m.left.size = 34 &&
    replay34 rightProfile none m.bulk &&
    (List.range 34).all (fun k => replay34 rightProfile (some (k+1)) m.right[k]!) &&
    (List.range 34).all (fun k => replay34 leftProfile (some (k+1)) m.left[k]!)

theorem reflected_bulk (enc : String) :
    replay34 leftProfile none enc = replay34 rightProfile none enc := by rfl

theorem receipt_positive {m : Manifest} (h : allGuards m = true) (reflected : Bool)
    (k : Int) (hk : 0<k) :
    ∃ enc, replay34 (if reflected then leftProfile else rightProfile)
      (if k≤34 then some k else none) enc = true := by
  simp only [allGuards,Bool.and_eq_true] at h
  by_cases H : k≤34
  · have hkn : (k-1).toNat < 34 := by omega
    have he : (((k-1).toNat:Nat):Int)+1=k := by omega
    cases reflected
    · simp only [if_false,if_pos H]
      refine ⟨m.right[(k-1).toNat]!,?_⟩
      have E := List.all_eq_true.mp h.1.2 (k-1).toNat (List.mem_range.mpr hkn)
      change replay34 rightProfile (some (((k-1).toNat:Int)+1)) m.right[(k-1).toNat]! = true at E
      rw [he] at E
      exact E
    · simp only [if_true,if_pos H]
      refine ⟨m.left[(k-1).toNat]!,?_⟩
      have E := List.all_eq_true.mp h.2 (k-1).toNat (List.mem_range.mpr hkn)
      change replay34 leftProfile (some (((k-1).toNat:Int)+1)) m.left[(k-1).toNat]! = true at E
      rw [he] at E
      exact E
  · refine ⟨m.bulk,?_⟩
    cases reflected
    · simpa [H] using h.1.1.2
    · simpa [H,reflected_bulk] using h.1.1.2

theorem positive_guard34 {m : Manifest} (h : allGuards m = true) (reflected : Bool)
    (s : Int → PartialQuotient)
    (hs : ∀ z, (s z).val ≤ 3)
    (hf : ∀ z d, rootAt (if reflected then leftProfile else rightProfile) z = some d → (s z).val = d)
    (hb : ArmAvoidance (if reflected then leftProfile else rightProfile) (fun z => (s z).val))
    (hn : NoPositivePeriod (fun z => (s z).val)) (k : Int) (hk : 0<k) :
    (s k).val+value 0 (outwardLeft s k)+value 0 (outwardRight s k) ≤ (cap:ℝ) := by
  let p := if reflected then leftProfile else rightProfile
  have hcap : p.cap = cap := by cases reflected <;> rfl
  by_cases h3 : (s k).val=3
  · obtain ⟨enc,hrec⟩ := receipt_positive h reflected k hk
    have H : (3:ℝ)+value 0 (outwardLeft s k)+value 0 (outwardRight s k) ≤ (p.cap:ℝ) := by
      by_cases he : k≤34
      · simp only [he,if_true] at hrec
        apply replay34_sound p (some k) enc hrec _ _ (fun _ => hs _) (fun _ => hs _)
        intro i hi j hj
        exact near_outward_legal p s k hk i j h3 hf hb hn
      · simp only [he,if_false] at hrec
        apply replay34_sound p none enc hrec _ _ (fun _ => hs _) (fun _ => hs _)
        intro i hi j hj
        exact bulk_outward_legal p s k (by omega) i j hi hj h3 hb hn
    simpa [h3,hcap] using H
  · have hd : ((s k).val:ℝ) ≤ 2 := by exact_mod_cast (show (s k).val≤2 by have := hs k; omega)
    have hL := (Berstein.UnrestrictedTail.ternaryTail_mem (outwardLeft s k) (fun _ => hs _)).2
    have hR := (Berstein.UnrestrictedTail.ternaryTail_mem (outwardRight s k) (fun _ => hs _)).2
    norm_num [cap]
    linarith

#print axioms replay34_sound
#print axioms near_outward_legal
#print axioms bulk_outward_legal
#print axioms positive_guard34
end Berstein.HazelRankGuard34
