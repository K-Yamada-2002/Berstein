import HazelBranchProgress19
import HazelLanguageConcat
import HazelRankPhysical

/-! Active-run bound across an actual concatenation of legal chunks,
including empty-word restrictions. The rank of a continuing arm loses
at least the number of active digits and at least one. This is the
semantic premise needed for a local rank-discharge. -/
namespace Berstein.HazelBranch19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveWidthGeometry
set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

inductive ActiveWord : Nat → List Nat → Nat → Prop
  | nil (i : Nat) : ActiveWord i [] i
  | cons {i j k : Nat} {d : Nat} {w : List Nat} :
      active i d=true → edge i d=some j → ActiveWord j w k →
      ActiveWord i (d::w) k

theorem ActiveWord.scanned {i j : Nat} {w : List Nat} (h : ActiveWord i w j) :
    scan i w=(w.length,some j) := by
  induction h with
  | nil => rfl
  | cons ha he h ih => simp [scan,ha,he,ih]

theorem ActiveWord.walked {i j : Nat} {w : List Nat} (h : ActiveWord i w j) :
    walk i w=some j := (scan_some_count h.scanned).2

theorem active_of_scan {i j : Nat} {w : List Nat}
    (h : scan i w=(w.length,some j)) : ActiveWord i w j := by
  induction w generalizing i j with
  | nil =>
    have H : i=j := by simpa [scan] using h
    subst j
    exact .nil i
  | cons d ds ih =>
    simp only [scan] at h
    split at h <;> rename_i ha
    · cases he : edge i d with
      | none => simp [he] at h
      | some k =>
        rw [he] at h
        change ((scan k ds).1+1,(scan k ds).2)=(ds.length+1,some j) at h
        cases hz : scan k ds with
        | mk n t =>
          rw [hz] at h
          simp only [Prod.mk.injEq,Nat.add_right_cancel_iff] at h
          obtain ⟨hn,ht⟩ := h
          subst n; subst t
          exact .cons ha he (ih hz)
    · simp at h

theorem ActiveWord.split {i j : Nat} {a b : List Nat} (h : ActiveWord i (a++b) j) :
    ∃ k, ActiveWord i a k ∧ ActiveWord k b j := by
  induction a generalizing i j with
  | nil => exact ⟨i,.nil i,h⟩
  | cons d ds ih =>
    cases h with
    | cons ha he htail =>
      obtain ⟨k,hl,hr⟩ := ih htail
      exact ⟨k,.cons ha he hl,hr⟩

theorem ActiveWord.scan_ge {i j : Nat} {a : List Nat} (h : ActiveWord i a j) (b : List Nat) :
    a.length≤(scan i (a++b)).1 := by
  induction h with
  | nil => simp
  | cons ha he htail ih =>
    simp only [List.cons_append,scan,ha,if_true,he,List.length_cons]
    omega

theorem active_monitored {i d : Nat} (h : active i d=true) : monitored i=true := by
  unfold active monitored at *
  have E : masks[i]! ≠ 0 := by
    intro he
    simp [he] at h
  simp [E]

theorem ActiveWord.monitored_of_nonempty {i j : Nat} {w : List Nat}
    (h : ActiveWord i w j) (hn : w≠[]) : monitored i=true := by
  cases h with
  | nil => contradiction
  | cons ha he htail => exact active_monitored ha

theorem ActiveWord.transfer {i j k : Nat} {d : Nat} {w : List Nat}
    (h : ActiveWord i (d::w) k) (hi : i<42)
    (hr : sides[i]!.restrictTo=some j)
    (hd : ∃ q, edge j d=some q) :
    ActiveWord j (d::w) k := by
  cases h with
  | @cons i original k d w ha he htail =>
    obtain ⟨q,hq⟩ := hd
    have hlegal : legal i [d] original=true := by
      unfold legal
      have H : walk i [d] = some original := by
        change (edge i d).bind (fun x => some x)=some original
        simp [he]
      simp [H]
    have hdigit : d∈[1,2,3] := by
      have H := legal_good_digits hlegal
      have hh := H d (by simp)
      simp
      omega
    obtain ⟨hact,hE⟩ := restriction_active hi hr hdigit ha hq
    have eq := Option.some.inj (hE.symm.trans he)
    subst q
    exact .cons hact hq htail

/-- A physically consistent sequence of chunks of one arm. The common
rank of a pair need only dominate this arm's charge. A continued
empty chunk must strictly decrease the rank just as a nonempty one. -/
inductive ChunkChain : Nat → Nat → List Nat → Prop
  | stop {i r : Nat} : i<42 → 0<r → ChunkChain i r []
  | next {i j r q : Nat} {w u : List Nat} :
      i<42 → 0<r → legal i w j=true →
      (progress i w j).1<r →
      (0<(progress i w j).2 → q≤r-(progress i w j).2) →
      ChunkChain j q u → ChunkChain i r (w++u)

theorem ChunkChain.positive {i r : Nat} {w : List Nat} (h : ChunkChain i r w) : 0<r := by
  cases h <;> assumption

theorem ChunkChain.hasWalk {i r : Nat} {w : List Nat} (h : ChunkChain i r w) :
    ∃ j, walk i w=some j := by
  induction h with
  | @stop i r hi hr => exact ⟨i,rfl⟩
  | @next i j r q w u hi hr hl hf hc htail ih =>
    obtain ⟨k,hk⟩ := ih
    have hl2 : legal j u k=true := by simp [legal,hk]
    have H := legal_append hi hl hl2
    unfold legal at H
    cases he : walk i (w++u) with
    | none => simp [he] at H
    | some l => exact ⟨l,rfl⟩

theorem ChunkChain.active_prefix_lt {i r : Nat} {w : List Nat} (h : ChunkChain i r w) :
    ∀ p t, p <+: w → ActiveWord i p t → p.length<r := by
  induction h with
  | stop hi hr =>
    intro p t hp ha
    have : p=[] := List.prefix_nil.mp hp
    subst p
    simpa using hr
  | @next i j r q w u hi hr hl hf hc htail ih =>
    intro p t hp ha
    by_cases hz : p=[]
    · subst p; simpa using hr
    by_cases hshort : p.length≤w.length
    · have hprefix : p<+:w := List.prefix_of_prefix_length_le hp (List.prefix_append w u) hshort
      obtain ⟨v,hv⟩ := hprefix
      have H := ha.scan_ge v
      rw [hv] at H
      have hm := ha.monitored_of_nonempty hz
      have H' : (progress i w j).1=(scan i w).1 := by
        unfold progress
        simp [hm]
      omega
    · have hprefix : w<+:p := List.prefix_of_prefix_length_le (List.prefix_append w u) hp (by omega)
      let v := p.drop w.length
      have hpv : w++v=p := List.prefix_iff_eq_append.mp hprefix
      have hv : v<+:u := by
        rw [←hpv] at hp
        exact (List.prefix_append_right_inj w).mp hp
      have hvne : v≠[] := by
        intro E
        rw [E,List.append_nil] at hpv
        subst p
        omega
      rw [←hpv] at ha
      obtain ⟨m,haw,hav⟩ := ha.split
      have hmwalk := haw.walked
      have hdest : j=m ∨ sides[m]!.restrictTo=some j := by
        simpa [legal,hmwalk,Bool.or_eq_true,beq_iff_eq] using hl
      have hm42 := walk_valid_state hi hmwalk
      cases hv0 : v with
      | nil => contradiction
      | cons d ds =>
        have H : d::ds <+: u := by rwa [hv0] at hv
        have hav' : ActiveWord m (d::ds) t := by simpa [hv0] using hav
        have ⟨endp,hend⟩ := htail.hasWalk
        obtain ⟨extra,hU⟩ := H
        rw [←hU] at hend
        have hed : ∃ j', edge j d=some j' := by
          change (edge j d).bind (fun k => walk k (ds++extra))=some endp at hend
          cases he : edge j d with
          | none => simp [he] at hend
          | some x => exact ⟨x,rfl⟩
        have hActive : active m d=true := by cases hav'; assumption
        have hDigit : d∈[1,2,3] := by
          have h := legal_good_digits (show legal m (d::ds) t=true by simp [legal,hav'.walked])
          have hh := h d (by simp)
          simp
          omega
        have hcont : continuation m j=true := by
          obtain ⟨x,hx⟩ := hed
          exact List.any_eq_true.mpr ⟨d,hDigit,by simp [hActive,hx]⟩
        have hm : monitored i=true := by
          have full := ha.monitored_of_nonempty (by simpa [hv0])
          exact full
        have hc' := progress_continued hm haw.scanned hcont
        have haq : ActiveWord j (d::ds) t := by
          rcases hdest with rfl|hrestrict
          · exact hav'
          · exact hav'.transfer hm42 hrestrict hed
        have Hpref : d::ds <+: u := by rwa [hv0] at hv
        have Htail := ih (d::ds) t Hpref haq
        have Hrank : q ≤ r-(progress i w j).2 := hc (by rw [hc'.2]; omega)
        have hlen : p.length=w.length+(d::ds).length := by
          rw [←hpv,hv0,List.length_append]
        omega

#print axioms ActiveWord.scanned
#print axioms ChunkChain.active_prefix_lt
end Berstein.HazelBranch19
