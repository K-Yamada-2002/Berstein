import AnnulusShapeBridge

namespace Berstein.RightAnnulus
open HallRay.ContinuedFraction Berstein.GraphCertificate Berstein.TernaryGraphLift
open Berstein.SemanticAtlas Berstein.FixedExceptionSuffix Berstein.GuardCases Berstein.GuardTree
open Berstein.CFPrefixBounds Berstein.SuffixTransport Berstein.Pad20

structure SeedArm where
  head : Word
  post : Word
  state : Nat
  shapePre : Word
  shapeEnd : Word
  frozenEnd : Word
  collar : Word

def SeedArm.word (a : SeedArm) (n : Nat) : Word := a.head++repeatWord period n++a.post
def SeedArm.frozen (a : SeedArm) (n : Nat) : Word := a.head++repeatWord period n++a.frozenEnd

def checkArm (I : Input) (D : Atlas) (p : Profile) (a : SeedArm) : Bool :=
  decide (a.state < I.states ∧ 2 ≤ a.head.length ∧ a.collar.length = 4) &&
  allDigits a.head && allDigits a.post &&
  decide (period++a.post = a.shapePre++a.shapeEnd) &&
  decide (period++a.post = a.frozenEnd++a.collar) &&
  Berstein.DirectChart.qSub (enclose a.shapeEnd.reverse Berstein.UnrestrictedTail.releaseBox) (desc D a.state).shape &&
  (side I a.state).parity == decide ((a.head.length+a.post.length)%2=1) &&
  checkSummary p (desc D a.state).suffix (a.collar.map Subtype.val)

theorem repeatWord_length (w : Word) (n : Nat) : (repeatWord w n).length = n*w.length := by
  induction n with
  | zero => simp [repeatWord]
  | succ n ih =>
    rw [repeatWord,List.length_append,ih,Nat.add_mul]
    omega

theorem period_repeat_digit (n : Nat) (x : PartialQuotient) (h : x ∈ repeatWord period n) :
    x.val ≤ 3 := by
  induction n with
  | zero => simp [repeatWord] at h
  | succ n ih =>
    rw [repeatWord,List.mem_append] at h
    rcases h with ha | ha
    · exact List.all_eq_true.mp (show allDigits period = true by decide +kernel) x ha |> of_decide_eq_true
    · exact ih ha

theorem all_scale_arm {I : Input} {D : Atlas} {p : Profile} (a : SeedArm)
    (five : ∀ b ∈ p.bans, b.length = 5) (pass : checkArm I D p a = true) (n : Nat) :
    WellWord I D (numericalProfile p) a.state (a.word (n+1)) ∧
    (a.word (n+1)).map Subtype.val = (a.frozen n).map Subtype.val ++ a.collar.map Subtype.val ∧
    LegalCut p ((a.frozen n).map Subtype.val) (a.collar.map Subtype.val) [] (desc D a.state).suffix := by
  simp only [checkArm,Bool.and_eq_true,decide_eq_true_eq,beq_iff_eq] at pass
  obtain ⟨⟨⟨⟨⟨⟨⟨⟨st,hlen,cz⟩,dh⟩,ds⟩,sh⟩,cf⟩,ok⟩,par⟩,sum⟩ := pass
  have col : a.word (n+1) = a.frozen n ++ a.collar := by
    simp only [SeedArm.word,SeedArm.frozen,repeatWord_snoc,List.append_assoc,cf]
  have sum := checkSummary_sound p (desc D a.state).suffix (a.collar.map Subtype.val) sum
  have shaped : (desc D a.state).shape.mem (denominatorRatio (a.word (n+1))) := by
    apply period_terminal_shape a.head period a.post a.shapePre a.shapeEnd n _ sh hlen _ ok
    intro d hd
    simp only [List.mem_append] at hd
    rcases hd with (hd|hd) |hd
    · exact of_decide_eq_true (List.all_eq_true.mp dh d hd)
    · exact period_repeat_digit _ _ hd
    · exact of_decide_eq_true (List.all_eq_true.mp ds d hd)
  have ternary : ∀ d ∈ a.word (n+1), d.val ≤ 3 := by
    intro d hd
    simp only [SeedArm.word,List.mem_append] at hd
    rcases hd with (hd|hd) |hd
    · exact of_decide_eq_true (List.all_eq_true.mp dh d hd)
    · exact period_repeat_digit _ _ hd
    · exact of_decide_eq_true (List.all_eq_true.mp ds d hd)
  have pares : (side I a.state).parity = decide ((a.word (n+1)).length%2=1) := by
    rw [par]
    have PL : period.length = 12 := by decide +kernel
    simp only [SeedArm.word,List.length_append,repeatWord_length,PL]
    rw [show (a.head.length+(n+1)*12+a.post.length)%2 =
      (a.head.length+a.post.length)%2 by omega]
  have eq : (a.word (n+1)).map Subtype.val = (a.frozen n).map Subtype.val ++ a.collar.map Subtype.val := by
    simp [col]
  refine ⟨⟨ternary,?_,?_,pares,shaped,st⟩,eq,start_five five (by simpa using cz) sum⟩
  · intro i hi b hb
    simp [numericalProfile] at hb
  · refine ⟨?_,?_⟩
    · rw [eq]
      exact sum.suffix.trans (List.suffix_append _ _)
    · intro x hx _
      simp [suffixStates,numericalProfile] at hx

#print axioms all_scale_arm
end Berstein.RightAnnulus
