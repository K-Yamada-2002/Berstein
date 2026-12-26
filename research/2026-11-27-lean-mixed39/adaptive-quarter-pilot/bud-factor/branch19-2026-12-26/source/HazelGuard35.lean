import HazelRankMarkov

/-! Radius-35 guard for the seventeen literal outward bans. The marked
center is not restricted by the arm language. Left-arm windows are
read in the outward (reverse chronological) direction. -/
namespace Berstein.HazelGuard35
open HallRay.ContinuedFraction Berstein.GuardCases Berstein.GuardTree
open Berstein.Splice20 Berstein.PrefixPath Berstein.Pad20
set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

def cap : Rat := 431180159050316831821968748 / 10^26
def bans : List (List Nat) := Berstein.HazelChart.bans ++
  [[3,2,1,1,2,1,3,1,1,2,3,1,3],
   [3,2,1,1,3,1,2,1,1,2,3,1,3],
   [2,3,1,3,2,1,1,3,1,2,1,1,2,3],
   [3,3,1,3,2,1,1,3,1,2,1,1,2,3],
   [2,3,1,3,2,1,1,2,1,3,1,1,2,3,1],
   [3,3,1,3,2,1,1,2,1,3,1,1,2,3,1]]
def rightProfile : Profile := ⟨[1,1,1,1,1,1],[1,2,3,1],bans,cap⟩
def leftProfile : Profile := ⟨[1,2,3,1],[1,1,1,1,1,1],bans,cap⟩
def reversed (p : Profile) : Profile := {p with bans := p.bans.map List.reverse}

theorem bans_ne : ∀ b ∈ bans, b ≠ [] := by
  intro b hb
  intro he
  subst b
  have H : [] ∉ bans := by decide +kernel
  exact H hb
theorem rev_ne (p : Profile) (h : ∀ b ∈ p.bans, b ≠ []) :
    ∀ b ∈ (reversed p).bans, b ≠ [] := by
  intro b hb
  obtain ⟨a,ha,rfl⟩ := List.mem_map.mp hb
  simpa using h a ha

theorem reverse_avoids (p : Profile) (ne : ∀ b ∈ p.bans, b≠[]) (w : List Nat)
    (h : Avoids p w) : Avoids (reversed p) w.reverse := by
  apply (avoids_iff_infix _ _ (rev_ne p ne)).2
  intro b hb hf
  obtain ⟨a,ha,rfl⟩ := List.mem_map.mp hb
  exact (avoids_iff_infix p w ne).1 h a ha (by simpa using hf.reverse)

def impossible35 (p : Profile) (ctr : Option Int) (l r : Word) : Bool :=
  let w := wordOf l r
  match ctr with
  | none => hasBan p w
  | some k =>
    let start := k - (l.length : Int)
    let mark := -start
    let mismatch := (w.zipIdx).any fun (d,i) =>
      match rootAt p (start + (i:Int)) with
      | none => false
      | some e => d != e
    mismatch ||
      (if mark < 0 then hasBan p w
       else hasBan (reversed p) (w.take mark.toNat) ||
            hasBan p (w.drop (mark.toNat+1)))

def decode35 (enc : String) : Option Tree :=
  match parse 71 enc.toList with
  | some (t,[]) => some t
  | _ => none

def replay35 (p : Profile) (ctr : Option Int) (enc : String) : Bool :=
  match decode35 enc with
  | none => false
  | some t => check 35 (impossible35 p ctr) 3 p.cap [] [] t

theorem replay35_sound (p : Profile) (ctr : Option Int) (encoded : String)
    (h : replay35 p ctr encoded = true) (u v : Nat → PartialQuotient)
    (hu : ∀ i, (u i).val ≤ 3) (hv : ∀ i, (v i).val ≤ 3)
    (legal : ∀ i ≤ 35, ∀ j ≤ 35, impossible35 p ctr (pref u i) (pref v j) = false) :
    (3 : ℝ) + value 0 u + value 0 v ≤ (p.cap : ℝ) := by
  cases ht : decode35 encoded with
  | none => simp [replay35,ht] at h
  | some t =>
    have ht' : check 35 (impossible35 p ctr) 3 p.cap [] [] t = true := by
      simpa [replay35,ht] using h
    have H := check_sound 35 (impossible35 p ctr) 3 p.cap u v hu hv legal t
      0 (by decide) 0 (by decide)
    norm_num at H
    exact H (by simpa [pref] using ht')

def DirectionalAvoidance (p : Profile) (s : Int → Nat) : Prop :=
  (∀ j : Int, ∀ b ∈ (reversed p).bans, j+(b.length:Int)≤0 → window s j b.length ≠ b) ∧
  (∀ j : Int, ∀ b ∈ p.bans, 0<j → window s j b.length ≠ b)

theorem stream_avoids_for (p : Profile) (u : Nat → PartialQuotient)
    (h : ∀ k b, b ∈ p.bans →
      ((List.range b.length).map (fun j => (u (k+j)).val)) ≠ b) (n : Nat) :
    Avoids p ((pref u n).map Subtype.val) := by
  intro i hi b hb he
  have hl := congrArg List.length he
  simp [pref] at hl
  have hn : b.length ≤ n-i := by omega
  apply h i b hb
  rw [← he]
  apply List.ext_getElem
  · simp [pref,hn]
  · intro j hj hk
    simp only [List.getElem_map,List.getElem_range,List.getElem_take,List.getElem_drop,pref]

theorem root_avoids_directional (p : Profile) (u v : Nat → PartialQuotient)
    (ne : ∀ b ∈ p.bans, b ≠ [])
    (hl : ∀ n, Avoids p ((pref u n).map Subtype.val))
    (hr : ∀ n, Avoids p ((pref v n).map Subtype.val)) :
    DirectionalAvoidance p (fun z => (rooted u v z).val) := by
  constructor
  · intro z b hb side
    have bl : 0 < b.length := List.length_pos_iff.mpr (rev_ne p ne b hb)
    let n := (-z).toNat
    have nn : (n : Int) = -z := Int.toNat_of_nonneg (by omega)
    have hbn : b.length ≤ n := by omega
    have hA := reverse_avoids p ne _ (hl n)
    have hA' : Avoids (reversed p) (natPrefix u n).reverse := by
      simpa [natPrefix, pref, List.map_map, Function.comp_def] using hA
    rw [← root_left u v,natPrefix_left_window] at hA'
    have hstart : -(n : Int) = z := by omega
    rw [hstart] at hA'
    have H := hA' 0 (by simp; omega) b hb
    simpa only [List.drop_zero,take_window,min_eq_left hbn] using H
  · intro z b hb side
    have bl : 0 < b.length := List.length_pos_iff.mpr (ne b hb)
    let i := (z-1).toNat
    have zi : (i : Int) = z-1 := Int.toNat_of_nonneg (by omega)
    let n := i+b.length
    have hA : Avoids p (natPrefix v n) := by
      simpa [natPrefix,pref,List.map_map,Function.comp_def] using hr n
    rw [← root_right u v,natPrefix_right_window] at hA
    have H := hA i (by simp [n,bl]) b hb
    have nsub : n-i = b.length := by simp [n]
    have start : (1:Int)+(i:Int) = z := by omega
    simpa only [drop_window,take_window,start,nsub,min_self] using H

theorem near_legal (p : Profile) (s : Int → PartialQuotient) (k : Int)
    (hk : 0<k) (i j : Nat) (hc : (s k).val=3)
    (hf : ∀ z d, rootAt p z = some d → (s z).val = d)
    (hb : DirectionalAvoidance p (fun z => (s z).val)) :
    impossible35 p (some k) (pref (outwardLeft s k) i) (pref (outwardRight s k) j) = false := by
  let l := pref (outwardLeft s k) i
  let r := pref (outwardRight s k) j
  let w := wordOf l r
  let z : Int := k-i
  have hw : w = window (fun z => (s z).val) z (i+1+j) := wordOf_stream s k i j hc
  have hlen : w.length=i+1+j := by rw [hw,window_length]
  have hf' : FixedCompatible p k l r := by
    apply fixed_of_window p _ k l r
    · simpa [w,l,r,z,prefix_length,hlen] using hw
    · exact hf
  change impossible35 p (some k) l r = false
  unfold impossible35
  dsimp only
  apply Bool.or_eq_false_iff.mpr
  constructor
  · apply List.any_eq_false.mpr
    rintro ⟨d,a⟩ hm
    cases hroot : rootAt p (k - (l.length:Int) + (a:Int)) with
    | none => simp
    | some e => simp [hf' d a hm e hroot]
  · change (if -(k-(l.length:Int))<0 then hasBan p w
      else hasBan (reversed p) (w.take (-(k-(l.length:Int))).toNat) ||
        hasBan p (w.drop ((-(k-(l.length:Int))).toNat+1))) = false
    have hl : l.length=i := prefix_length _ _
    rw [hl]
    change (if -z<0 then hasBan p w
      else hasBan (reversed p) (w.take (-z).toNat) ||
        hasBan p (w.drop ((-z).toNat+1))) = false
    split
    · rename_i hp
      rw [hw]
      apply (noBan_iff _ _).2
      apply avoids_window
      intro a b ha hbb hmem
      exact hb.2 a b hmem (by omega)
    · rename_i hn
      rw [hw,take_window,drop_window]
      apply Bool.or_eq_false_iff.mpr
      have hcast : ((-z).toNat:Int) = -z := Int.toNat_of_nonneg (by omega)
      constructor
      · apply (noBan_iff _ _).2
        apply avoids_window
        intro a b ha hbb hmem
        apply hb.1 a b hmem
        have hm : min (-z).toNat (i+1+j) ≤ (-z).toNat := min_le_left _ _
        omega
      · apply (noBan_iff _ _).2
        apply avoids_window
        intro a b ha hbb hmem
        exact hb.2 a b hmem (by omega)

theorem bulk_legal (p : Profile) (s : Int → PartialQuotient) (k : Int)
    (hk : 35<k) (i j : Nat) (hi : i≤35) (hc : (s k).val=3)
    (hb : DirectionalAvoidance p (fun z => (s z).val)) :
    impossible35 p none (pref (outwardLeft s k) i) (pref (outwardRight s k) j) = false := by
  change hasBan p (wordOf _ _) = false
  rw [wordOf_stream s k i j hc]
  apply (noBan_iff _ _).2
  apply avoids_window
  intro a b hlo hhi hmem
  exact hb.2 a b hmem (by omega)

structure Manifest where
  bulk : String
  right : Array String
  left : Array String

def allGuards (m : Manifest) : Bool :=
  m.right.size = 35 && m.left.size = 35 &&
    replay35 rightProfile none m.bulk &&
    (List.range 35).all (fun k => replay35 rightProfile (some (k+1)) m.right[k]!) &&
    (List.range 35).all (fun k => replay35 leftProfile (some (k+1)) m.left[k]!)

theorem reflected_bulk (enc : String) :
    replay35 leftProfile none enc = replay35 rightProfile none enc := by rfl

theorem receipt_positive {m : Manifest} (h : allGuards m = true) (reflected : Bool)
    (k : Int) (hk : 0<k) :
    ∃ enc, replay35 (if reflected then leftProfile else rightProfile)
      (if k≤35 then some k else none) enc = true := by
  simp only [allGuards,Bool.and_eq_true] at h
  by_cases H : k≤35
  · have hkn : (k-1).toNat < 35 := by omega
    have he : (((k-1).toNat:Nat):Int)+1=k := by omega
    cases reflected
    · simp only [if_false,if_pos H]
      refine ⟨m.right[(k-1).toNat]!,?_⟩
      have E := List.all_eq_true.mp h.1.2 (k-1).toNat (List.mem_range.mpr hkn)
      change replay35 rightProfile (some (((k-1).toNat:Int)+1)) m.right[(k-1).toNat]! = true at E
      rw [he] at E
      exact E
    · simp only [if_true,if_pos H]
      refine ⟨m.left[(k-1).toNat]!,?_⟩
      have E := List.all_eq_true.mp h.2 (k-1).toNat (List.mem_range.mpr hkn)
      change replay35 leftProfile (some (((k-1).toNat:Int)+1)) m.left[(k-1).toNat]! = true at E
      rw [he] at E
      exact E
  · refine ⟨m.bulk,?_⟩
    cases reflected
    · simpa [H] using h.1.1.2
    · simpa [H,reflected_bulk] using h.1.1.2

theorem positive_guard35 {m : Manifest} (h : allGuards m = true) (reflected : Bool)
    (s : Int → PartialQuotient)
    (hs : ∀ z, (s z).val ≤ 3)
    (hf : ∀ z d, rootAt (if reflected then leftProfile else rightProfile) z = some d → (s z).val = d)
    (hb : DirectionalAvoidance (if reflected then leftProfile else rightProfile) (fun z => (s z).val))
    (k : Int) (hk : 0<k) :
    (s k).val+value 0 (outwardLeft s k)+value 0 (outwardRight s k) ≤ (cap:ℝ) := by
  let p := if reflected then leftProfile else rightProfile
  have hcap : p.cap = cap := by cases reflected <;> rfl
  by_cases h3 : (s k).val=3
  · obtain ⟨enc,hrec⟩ := receipt_positive h reflected k hk
    have H : (3:ℝ)+value 0 (outwardLeft s k)+value 0 (outwardRight s k) ≤ (p.cap:ℝ) := by
      by_cases he : k≤35
      · simp only [he,if_true] at hrec
        apply replay35_sound p (some k) enc hrec _ _ (fun _ => hs _) (fun _ => hs _)
        intro i hi j hj
        exact near_legal p s k hk i j h3 hf hb
      · simp only [he,if_false] at hrec
        apply replay35_sound p none enc hrec _ _ (fun _ => hs _) (fun _ => hs _)
        intro i hi j hj
        exact bulk_legal p s k (by omega) i j hi h3 hb
    simpa [h3,hcap] using H
  · have hd : ((s k).val:ℝ) ≤ 2 := by exact_mod_cast (show (s k).val≤2 by have := hs k; omega)
    have hL := (Berstein.UnrestrictedTail.ternaryTail_mem (outwardLeft s k) (fun _ => hs _)).2
    have hR := (Berstein.UnrestrictedTail.ternaryTail_mem (outwardRight s k) (fun _ => hs _)).2
    norm_num [cap]
    linarith


#print axioms replay35_sound
#print axioms near_legal
#print axioms positive_guard35
end Berstein.HazelGuard35
