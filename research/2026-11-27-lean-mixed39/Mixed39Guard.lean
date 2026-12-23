import Mixed39Cell4Actual

namespace Berstein.Mixed39.Guard
open HallRay.ContinuedFraction
open Berstein.Mixed39.Cell4 (box pq ternary_mem)
set_option maxRecDepth 2048
set_option maxHeartbeats 2000000

def cutoff : ℚ := 1751/400

def banned : List (List Nat) := [[1,3,1,3],[3,1,3,1],[2,1,3,1,2]]

def hasBan (w : List Nat) : Bool :=
  banned.any fun v => v.isInfixOf_internal w

def natPrefix (u : Nat → PartialQuotient) (n : Nat) : List Nat :=
  (List.range n).map fun i => (u i).val

theorem prefix_succ (u : Nat → PartialQuotient) (n : Nat) :
    natPrefix u (n+1) = natPrefix u n ++ [(u n).val] := by
  simp [natPrefix, List.range_succ]

def upper (w : List Nat) : ℚ := (CFPrefixBounds.enclose (w.map pq) box).hi

theorem upper_sound (u : Nat → PartialQuotient) (hu : ∀ n, (u n).val ≤ 3) (n : Nat) :
    value 0 u ≤ (upper (natPrefix u n) : ℝ) := by
  have hd : ∀ x : PartialQuotient, pq x.val = x := by
    intro x
    apply Subtype.ext
    exact max_eq_left (by exact x.property)
  have hs := CFPrefixBounds.value_sound u n box (by decide +kernel)
    (ternary_mem (fun k => u (n+k)) (fun k => hu (n+k)))
  simpa [upper, natPrefix, List.map_map, Function.comp_def, hd] using hs.2

def bgCheck : Nat → List Nat → List Nat → Bool
  | 0, a, b => hasBan (a.reverse ++ 3 :: b) || decide (3 + upper a + upper b ≤ cutoff)
  | fuel+1, a, b =>
    hasBan (a.reverse ++ 3 :: b) || decide (3 + upper a + upper b ≤ cutoff) ||
      (if a.length ≤ b.length then a.length < 6 &&
        [1,2,3].all (fun d => bgCheck fuel (a ++ [d]) b)
      else b.length < 6 && [1,2,3].all (fun d => bgCheck fuel a (b ++ [d])))

theorem digit_mem (d : PartialQuotient) (hd : d.val ≤ 3) : d.val ∈ [1,2,3] := by
  have h0 := d.property
  simp
  omega

theorem bgCheck_sound (u v : Nat → PartialQuotient)
    (hu : ∀ n, (u n).val ≤ 3) (hv : ∀ n, (v n).val ≤ 3)
    (legal : ∀ i ≤ 6, ∀ j ≤ 6, hasBan ((natPrefix u i).reverse ++ 3 :: natPrefix v j) = false) :
    ∀ fuel i j, i ≤ 6 → j ≤ 6 → bgCheck fuel (natPrefix u i) (natPrefix v j) = true →
        3 + value 0 u + value 0 v ≤ (cutoff : ℝ) := by
  have leaf : ∀ i j, 3 + upper (natPrefix u i) + upper (natPrefix v j) ≤ cutoff →
      3 + value 0 u + value 0 v ≤ (cutoff : ℝ) := by
    intro i j h
    have h' : (↑(3 + upper (natPrefix u i) + upper (natPrefix v j) : ℚ) : ℝ) ≤ ↑cutoff := by
      exact_mod_cast h
    push_cast at h'
    linarith [upper_sound u hu i, upper_sound v hv j]
  intro fuel
  induction fuel with
  | zero =>
      intro i j hi hj h
      simp [bgCheck, legal i hi j hj] at h
      exact leaf i j h
  | succ fuel ih =>
      intro i j hi hj h
      simp only [bgCheck, legal i hi j hj, Bool.false_or, Bool.or_eq_true, decide_eq_true_eq] at h
      rcases h with h | h
      · exact leaf i j h
      · split at h
        · rename_i hlen
          have h' := Bool.and_eq_true_iff.mp h
          have hi' : i+1 ≤ 6 := by
            simpa [natPrefix] using h'.1
          apply ih (i+1) j hi' hj
          rw [prefix_succ]
          exact List.all_eq_true.mp h'.2 _ (digit_mem (u i) (hu i))
        · rename_i hlen
          have h' := Bool.and_eq_true_iff.mp h
          have hj' : j+1 ≤ 6 := by
            simpa [natPrefix] using h'.1
          apply ih i (j+1) hi hj'
          rw [prefix_succ]
          exact List.all_eq_true.mp h'.2 _ (digit_mem (v j) (hv j))

theorem background_radius_six_checks : bgCheck 12 [] [] = true := by decide +kernel

theorem clipped_to_radius_five_fails : bgCheck 10 [] [] = false := by decide +kernel

theorem background_height (u v : Nat → PartialQuotient)
    (hu : ∀ n, (u n).val ≤ 3) (hv : ∀ n, (v n).val ≤ 3)
    (legal : ∀ i ≤ 6, ∀ j ≤ 6, hasBan ((natPrefix u i).reverse ++ 3 :: natPrefix v j) = false) :
    3 + value 0 u + value 0 v ≤ (cutoff : ℝ) :=
  bgCheck_sound u v hu hv legal 12 0 0 (by decide) (by decide) background_radius_six_checks

theorem natPrefix_nested (u : Nat → PartialQuotient) (i j : Nat) (h : i ≤ j) :
    natPrefix u i <+: natPrefix u j := by
  induction j with
  | zero =>
    have he : i = 0 := by omega
    subst i
    exact List.prefix_rfl
  | succ j ih =>
    by_cases he : i = j+1
    · subst i; exact List.prefix_rfl
    · rw [prefix_succ]
      exact (ih (by omega)).trans (List.prefix_append _ _)

theorem hasBan_mono {a b : List Nat} (hab : a <:+: b) (h : hasBan a = true) :
    hasBan b = true := by
  obtain ⟨w, hw, hb⟩ := List.any_eq_true.mp h
  exact List.any_eq_true.mpr ⟨w, hw, List.isInfixOf_internal_iff_isInfix.mpr
    ((List.isInfixOf_internal_iff_isInfix.mp hb).trans hab)⟩

theorem window_nested (u v : Nat → PartialQuotient) (d i j : Nat)
    (hi : i ≤ 6) (hj : j ≤ 6) :
    (natPrefix u i).reverse ++ d :: natPrefix v j <:+:
        (natPrefix u 6).reverse ++ d :: natPrefix v 6 := by
  obtain ⟨a, ha⟩ := natPrefix_nested u i 6 hi
  obtain ⟨b, hb⟩ := natPrefix_nested v j 6 hj
  refine ⟨a.reverse, b, ?_⟩
  rw [← ha, ← hb, List.reverse_append]
  simp [List.append_assoc]

/-- Any locally legal radius-six window in the ternary language bounds
its height regardless of the ternary tails beyond that window. -/
theorem local_window_height (u v : Nat → PartialQuotient) (d : PartialQuotient)
    (hu : ∀ n, (u n).val ≤ 3) (hv : ∀ n, (v n).val ≤ 3) (hd : d.val ≤ 3)
    (legal : hasBan ((natPrefix u 6).reverse ++ d.val :: natPrefix v 6) = false) :
    (d.val : ℝ) + value 0 u + value 0 v ≤ (cutoff : ℝ) := by
  by_cases h3 : d.val = 3
  · simp only [h3, Nat.cast_ofNat] at legal ⊢
    apply background_height u v hu hv
    intro i hi j hj
    cases hb : hasBan ((natPrefix u i).reverse ++ 3 :: natPrefix v j) with
    | false => rfl
    | true =>
      rw [hasBan_mono (window_nested u v 3 i j hi hj) hb] at legal
      contradiction
  · have h2 : (d.val : ℝ) ≤ 2 := by exact_mod_cast (by omega : d.val ≤ 2)
    have hU := (ternary_mem u hu).2
    have hV := (ternary_mem v hv).2
    norm_num [box, cutoff] at hU hV ⊢
    linarith

inductive NearSite where
  | left (dist0 : Nat)
  | right (dist0 : Nat)

/-- `n` represents distance `n+1` from the marked 3. -/
def exposed (site : NearSite) (a b : List Nat) :
    Option (Nat × List Nat × List Nat) :=
  match site with
  | .left n => (a[n]?).map fun d => (d, a.drop (n+1), (a.take n).reverse ++ 3 :: b)
  | .right n => (b[n]?).map fun d => (d, (b.take n).reverse ++ 3 :: a, b.drop (n+1))

def span (w : List Nat) : ℚ :=
  let b := CFPrefixBounds.enclose (w.map pq) box
  b.hi - b.lo

def rootedCheck : Nat → NearSite → List Nat → List Nat → Bool
  | 0, site, a, b =>
    hasBan a || hasBan b ||
      (match exposed site a b with
       | none => false
       | some (d,l,r) => decide (d + upper l + upper r ≤ cutoff))
  | fuel+1, site, a, b =>
    hasBan a || hasBan b ||
      let al := [1,2,3].all (fun d => rootedCheck fuel site (a ++ [d]) b)
      let ar := [1,2,3].all (fun d => rootedCheck fuel site a (b ++ [d]))
      match exposed site a b with
      | none => match site with
        | .left _ => al
        | .right _ => ar
      | some (d,l,r) => decide (d + upper l + upper r ≤ cutoff) ||
          if span r ≤ span l then al else ar

def allNear (a b : List Nat) : Bool :=
  (List.range 6).all fun i => rootedCheck 22 (.left i) a b && rootedCheck 22 (.right i) a b

/-- A kernel replay of the three families of rooted trees. The generic
soundness bridge for the recentering of the two infinite arms is separate. -/
theorem rooted_checks :
    allNear [1,2] [1,2] = true ∧
    allNear [1,1] [1,3,2] = true ∧
    allNear [1,1] [1,3,3] = true := by decide +kernel

/-- Word-level contract for recentering a finite prefix pair at the
specified noncentral distance. This is independent of the numeric check. -/
def RecenterMatches (site : NearSite) (u v w z : Nat → PartialQuotient) (center : Nat) : Prop :=
  ∀ i j d l r, exposed site (natPrefix u i) (natPrefix v j) = some (d,l,r) →
    d = center ∧ l = natPrefix w l.length ∧ r = natPrefix z r.length

theorem rootedCheck_sound (site : NearSite) (u v w z : Nat → PartialQuotient)
    (center : Nat)
    (hu : ∀ n, (u n).val ≤ 3) (hv : ∀ n, (v n).val ≤ 3)
    (hw : ∀ n, (w n).val ≤ 3) (hz : ∀ n, (z n).val ≤ 3)
    (hla : ∀ n, hasBan (natPrefix u n) = false)
    (hlb : ∀ n, hasBan (natPrefix v n) = false)
    (matchWords : RecenterMatches site u v w z center) :
    ∀ fuel i j, rootedCheck fuel site (natPrefix u i) (natPrefix v j) = true →
      (center : ℝ) + value 0 w + value 0 z ≤ (cutoff : ℝ) := by
  have leaf : ∀ i j d l r, exposed site (natPrefix u i) (natPrefix v j) = some (d,l,r) →
      (d : ℚ) + upper l + upper r ≤ cutoff →
      (center : ℝ) + value 0 w + value 0 z ≤ (cutoff : ℝ) := by
    intro i j d l r he hbd
    obtain ⟨hd, hl, hr⟩ := matchWords i j d l r he
    have h' : (↑((d : ℚ) + upper l + upper r) : ℝ) ≤ ↑cutoff := by exact_mod_cast hbd
    push_cast at h'
    have hL := upper_sound w hw l.length
    have hR := upper_sound z hz r.length
    rw [← hl] at hL
    rw [← hr] at hR
    rw [hd] at h'
    linarith
  intro fuel
  induction fuel with
  | zero =>
    intro i j h
    cases he : exposed site (natPrefix u i) (natPrefix v j) with
    | none => simp [rootedCheck, hla i, hlb j, he] at h
    | some triple =>
      obtain ⟨d,l,r⟩ := triple
      exact leaf i j d l r he (by simpa [rootedCheck, hla i, hlb j, he] using h)
  | succ fuel ih =>
    intro i j h
    have branchL : ([1,2,3].all fun d => rootedCheck fuel site (natPrefix u i ++ [d])
          (natPrefix v j)) = true → (center : ℝ) + value 0 w + value 0 z ≤ (cutoff : ℝ) := by
      intro hL
      apply ih (i+1) j
      rw [prefix_succ]
      exact List.all_eq_true.mp hL _ (digit_mem (u i) (hu i))
    have branchR : ([1,2,3].all fun d => rootedCheck fuel site (natPrefix u i)
          (natPrefix v j ++ [d])) = true → (center : ℝ) + value 0 w + value 0 z ≤ (cutoff : ℝ) := by
      intro hR
      apply ih i (j+1)
      rw [prefix_succ]
      exact List.all_eq_true.mp hR _ (digit_mem (v j) (hv j))
    cases he : exposed site (natPrefix u i) (natPrefix v j) with
    | none =>
      cases site with
      | left n => exact branchL (by simpa [rootedCheck, hla i, hlb j, he] using h)
      | right n => exact branchR (by simpa [rootedCheck, hla i, hlb j, he] using h)
    | some triple =>
      obtain ⟨d,l,r⟩ := triple
      simp only [rootedCheck, hla i, hlb j, Bool.false_or, he, Bool.or_eq_true,
        decide_eq_true_eq] at h
      rcases h with h | h
      · exact leaf i j d l r he h
      · split at h
        · exact branchL h
        · exact branchR h

/-- The digit function of the inward arm. This is the direction change
from Freiman.Spectral.towardDigits, here with fixed center 3. -/
def toward (u v : Nat → PartialQuotient) (n k : Nat) : PartialQuotient :=
  if k < n then u (n - 1 - k) else if k = n then pq 3 else v (k - n - 1)

theorem toward_le (u v : Nat → PartialQuotient) (n : Nat)
    (hu : ∀ k, (u k).val ≤ 3) (hv : ∀ k, (v k).val ≤ 3) :
    ∀ k, (toward u v n k).val ≤ 3 := by
  intro k
  unfold toward
  split
  · exact hu _
  · split
    · decide
    · exact hv _

theorem natPrefix_length (u : Nat → PartialQuotient) (n : Nat) :
    (natPrefix u n).length = n := by simp [natPrefix]

theorem natPrefix_split (u : Nat → PartialQuotient) (a b : Nat) :
    natPrefix u (a+b) = natPrefix u a ++ natPrefix (fun k => u (a+k)) b := by
  simp [natPrefix,List.range_add,List.map_map,Function.comp_def]

theorem toward_prefix_full (u v : Nat → PartialQuotient) (n m : Nat) :
    natPrefix (toward u v n) (n+1+m) =
      (natPrefix u n).reverse ++ 3 :: natPrefix v m := by
  rw [natPrefix_split, prefix_succ]
  have hcut : natPrefix (toward u v n) n = (natPrefix u n).reverse := by
    apply List.ext_getElem (by simp [natPrefix_length])
    intro i hi hj
    have hlt : i < n := by simpa [natPrefix_length] using hi
    simp [natPrefix,toward,hlt]
  rw [hcut]
  have hcenter : (toward u v n n).val = 3 := by
    simp only [toward, lt_irrefl, if_false, if_true]
    rfl
  rw [hcenter]
  have hafter : (fun k => toward u v n (n+1+k)) = v := by
    funext k
    have h1 : ¬ n+1+k < n := by omega
    have h2 : n+1+k ≠ n := by omega
    have h3 : n+1+k-n-1 = k := by omega
    simp [toward,h1,h2,h3]
  rw [hafter]
  simp [List.append_assoc]

theorem exposed_left_matches (u v : Nat → PartialQuotient) (n : Nat) :
    RecenterMatches (.left n) u v (fun k => u (n+1+k)) (toward u v n) (u n).val := by
  intro i j d l r h
  have hi : n < i := by
    by_contra hm
    have hne : (natPrefix u i)[n]? = none := List.getElem?_eq_none (by simpa [natPrefix_length] using hm)
    simp [exposed, hne] at h
  have hget : (natPrefix u i)[n]? = some (u n).val := by
    have hi' : n < (natPrefix u i).length := by simpa [natPrefix_length] using hi
    rw [List.getElem?_eq_getElem hi']
    simp [natPrefix]
  have htake : (natPrefix u i).take n = natPrefix u n := by
    rw [show i = n + (i-n) by omega, natPrefix_split]
    simp [natPrefix_length]
  have hdrop : (natPrefix u i).drop (n+1) = natPrefix (fun k => u (n+1+k)) (i-(n+1)) := by
    have he : n+1+(i-(n+1)) = i := by omega
    conv_lhs => rw [← he, natPrefix_split]
    simp [natPrefix_length]
  simp only [exposed,hget,Option.map_some,Option.some.injEq,Prod.mk.injEq] at h
  obtain ⟨rfl,rfl,rfl⟩ := h
  rw [htake,hdrop]
  refine ⟨rfl, by rw [natPrefix_length], ?_⟩
  rw [List.length_append, List.length_reverse, List.length_cons, natPrefix_length,natPrefix_length]
  rw [show n+(j+1)=n+1+j by omega, toward_prefix_full]

theorem exposed_right_matches (u v : Nat → PartialQuotient) (n : Nat) :
    RecenterMatches (.right n) u v (toward v u n) (fun k => v (n+1+k)) (v n).val := by
  intro i j d l r h
  have he : exposed (.left n) (natPrefix v j) (natPrefix u i) = some (d,r,l) := by
    unfold exposed at h ⊢
    cases hg : (natPrefix v j)[n]? <;> simp [hg] at h ⊢
    exact ⟨h.1,h.2.2,h.2.1⟩
  obtain ⟨hd,hr,hl⟩ := exposed_left_matches v u n j i d r l he
  exact ⟨hd,hl,hr⟩

noncomputable def sideHeight (u v : Nat → PartialQuotient) (n : Nat) : ℝ :=
  (u n).val + value 0 (fun k => u (n+1+k)) + value 0 (toward u v n)

theorem far_bound (u v : Nat → PartialQuotient) (n : Nat) (hn : 6 ≤ n)
    (hu : ∀ k, (u k).val ≤ 3) (hv : ∀ k, (v k).val ≤ 3)
    (hlegal : ∀ k, hasBan (natPrefix u k) = false) :
    sideHeight u v n ≤ (cutoff : ℝ) := by
  have hpre : natPrefix (toward u v n) 6 =
      (natPrefix (fun j => u (n-6+j)) 6).reverse := by
    apply List.ext_getElem (by simp [natPrefix_length])
    intro i hi hj
    have hi' : i < 6 := by simpa [natPrefix_length] using hi
    have ht : i < n := by omega
    have he : n-1-i = n-6 + (6-1-i) := by omega
    simp [natPrefix,toward,ht,he]
  have hsegment : natPrefix u (n+7) =
      natPrefix u (n-6) ++
        ((natPrefix (toward u v n) 6).reverse ++ (u n).val ::
          natPrefix (fun j => u (n+1+j)) 6) := by
    rw [hpre, List.reverse_reverse]
    conv_lhs => rw [show n+7 = (n-6+6+1)+6 by omega, natPrefix_split, prefix_succ, natPrefix_split]
    simp only [show n-6+6=n by omega, List.append_assoc, List.singleton_append]
  have hlocal : hasBan ((natPrefix (toward u v n) 6).reverse ++ (u n).val ::
      natPrefix (fun j => u (n+1+j)) 6) = false := by
    have hin : (natPrefix (toward u v n) 6).reverse ++ (u n).val ::
        natPrefix (fun j => u (n+1+j)) 6 <:+: natPrefix u (n+7) := by
      rw [hsegment]
      exact (List.suffix_append _ _).isInfix
    cases hb : hasBan ((natPrefix (toward u v n) 6).reverse ++ (u n).val ::
        natPrefix (fun j => u (n+1+j)) 6) with
    | false => rfl
    | true =>
      have ht := hasBan_mono hin hb
      rw [hlegal] at ht
      contradiction
  have h := local_window_height (toward u v n) (fun j => u (n+1+j)) (u n)
    (toward_le u v n hu hv) (fun j => hu _) (hu _) hlocal
  dsimp [sideHeight]
  linarith

def RootFamily (a b : List Nat) : Prop :=
  (a = [1,2] ∧ b = [1,2]) ∨ (a = [1,1] ∧ b = [1,3,2]) ∨ (a = [1,1] ∧ b = [1,3,3])

/-- Bound all noncentral heights on both sides of the marked 3 in any
of the three #39 root families, for arbitrary legal ternary arms. -/
theorem offcenter_bound (u v : Nat → PartialQuotient) (i j : Nat)
    (root : RootFamily (natPrefix u i) (natPrefix v j))
    (hu : ∀ k, (u k).val ≤ 3) (hv : ∀ k, (v k).val ≤ 3)
    (hla : ∀ k, hasBan (natPrefix u k) = false)
    (hlb : ∀ k, hasBan (natPrefix v k) = false) (n : Nat) :
    sideHeight u v n ≤ (cutoff : ℝ) ∧ sideHeight v u n ≤ (cutoff : ℝ) := by
  by_cases hfar : 6 ≤ n
  · exact ⟨far_bound u v n hfar hu hv hla, far_bound v u n hfar hv hu hlb⟩
  have hc : allNear (natPrefix u i) (natPrefix v j) = true := by
    rcases root with ⟨ha,hb⟩ | ⟨ha,hb⟩ | ⟨ha,hb⟩
    · rw [ha,hb]; exact rooted_checks.1
    · rw [ha,hb]; exact rooted_checks.2.1
    · rw [ha,hb]; exact rooted_checks.2.2
  have hh := Bool.and_eq_true_iff.mp (List.all_eq_true.mp hc n (List.mem_range.mpr (by omega)))
  constructor
  · exact rootedCheck_sound _ u v _ _ _ hu hv (fun k => hu _) (toward_le u v n hu hv) hla hlb
      (exposed_left_matches u v n) 22 i j hh.1
  · have h := rootedCheck_sound _ u v _ _ _ hu hv (toward_le v u n hv hu) (fun k => hv _) hla hlb
      (exposed_right_matches u v n) 22 i j hh.2
    dsimp [sideHeight]
    linarith

end Berstein.Mixed39.Guard
#print axioms Berstein.Mixed39.Guard.background_height

#print axioms Berstein.Mixed39.Guard.local_window_height

#print axioms Berstein.Mixed39.Guard.rooted_checks

#print axioms Berstein.Mixed39.Guard.rootedCheck_sound

#print axioms Berstein.Mixed39.Guard.exposed_left_matches
#print axioms Berstein.Mixed39.Guard.exposed_right_matches

#print axioms Berstein.Mixed39.Guard.offcenter_bound
