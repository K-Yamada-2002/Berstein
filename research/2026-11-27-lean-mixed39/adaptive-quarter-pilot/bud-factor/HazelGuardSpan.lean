import GuardSpliceParam
import HazelPadPilot
import AdaptiveBudGuardRooted
import PerronClassical

/-! The Hazel guard/one-sided splice is checked independently of the
width-table geometry. This file checks all guarded entry ranges and their
overlap; the still-missing physical realization is explicit in the theorem. -/
namespace Berstein.HazelGuardSpan
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases
open Berstein.Splice20 Berstein.PrefixPath

def padding : Berstein.SpliceParam.Padding where
  pad := HazelPad.pad
  pad_range := fun w => HazelPad.checked_pad_range (HazelPad.context w)
  separator := 3
  separator_range := by decide

structure Entry where
  row : Nat
  left : List Nat
  right : List Nat
  loCell : Nat
  hiCell : Nat
  low : Rat
  high : Rat
  guards : List (Option Int × String)

def Entry.profile (e : Entry) : Profile :=
  ⟨e.left, e.right, HazelPad.profile.bans, e.low⟩

/-- Physical realization is NOT certified by guard replay. In particular,
this is not just a numerical inclusion or a claim about a chart row. -/
def Entry.realized (e : Entry) (t : ℝ) : Prop :=
  ∃ s : Int → PartialQuotient,
    (∀ z, (s z).val ≤ 3) ∧
    (∀ z d, rootAt e.profile z = some d → (s z).val = d) ∧
    ArmAvoidance e.profile (fun z => (s z).val) ∧
    (3 : ℝ) + value 0 (outwardLeft s 0) + value 0 (outwardRight s 0) = t

def Entry.check (e : Entry) : Bool :=
  decide ((18/5 : Rat) ≤ e.low ∧ e.low ≤ e.high) &&
  totalReplay e.profile (fixtureLookup e.guards)

theorem Entry.sound (e : Entry) (hc : e.check = true) {t : ℝ}
    (hr : e.realized t) (hl : (e.low : ℝ) ≤ t) :
    t ∈ Berstein.markovSpectrum ∩ Berstein.Perron.classicalSpectrum := by
  have hs := Bool.and_eq_true_iff.mp hc
  have hcap : (18/5 : Rat) ≤ e.profile.cap := (of_decide_eq_true hs.1).1
  have hguard := receipts_of_totalReplay e.profile (fixtureLookup e.guards) hs.2
  obtain ⟨s, hd, hf, hb, hcenter⟩ := hr
  have hne : ∀ b ∈ e.profile.bans, b ≠ [] := HazelPad.ne
  have hrev : ∀ b ∈ e.profile.bans, b.reverse ∈ e.profile.bans := HazelPad.rev
  have hseam (u v : List Nat) (hu : Avoids e.profile u) (hv : Avoids e.profile v) :
      Avoids e.profile (Berstein.SpliceParam.seam padding u v) := by
    change Avoids HazelPad.profile u at hu
    change Avoids HazelPad.profile v at hv
    change Avoids HazelPad.profile (HazelPad.seam3 u v)
    exact HazelPad.seam u v hu hv
  have ht : (e.profile.cap : ℝ) ≤ t := hl
  have hc' : (((18/5 : ℚ) : ℝ)) ≤ (e.profile.cap : ℝ) := by exact_mod_cast hcap
  push_cast at hc'
  constructor
  · exact markov_of_rooted e.profile s hd hf hb hcap hguard t ht hcenter
  · apply Berstein.Perron.perron_gt_two_subset_classical (by linarith : 2 < t)
    exact Berstein.SpliceParam.perron_of_rooted e.profile s hd hf hb padding hne hrev hseam hcap hguard t hcenter ht

def chainCheck (front goal : Rat) : List Entry → Bool
  | [] => decide (goal ≤ front)
  | e :: es => e.check && decide (e.low ≤ front ∧ front ≤ e.high) &&
      chainCheck e.high goal es

/-- Every height in the specified range is either the initial lower endpoint
or is covered by an accepted row's guarded entry. The initial endpoint is
handled separately so the empty-list case is mathematically correct. -/
theorem chain_sound (front goal : Rat) (es : List Entry) (h : chainCheck front goal es = true)
    (lo : ℝ)
    (base : ∀ t : ℝ, lo ≤ t → t ≤ (front:ℝ) →
      t ∈ Berstein.markovSpectrum ∩ Berstein.Perron.classicalSpectrum)
    (phys : ∀ e ∈ es, ∀ t : ℝ, (e.low:ℝ) ≤ t → t ≤ (e.high:ℝ) → e.realized t) :
    ∀ t : ℝ, lo ≤ t → t ≤ (goal:ℝ) →
      t ∈ Berstein.markovSpectrum ∩ Berstein.Perron.classicalSpectrum := by
  induction es generalizing front with
  | nil =>
    intro t hl hh
    simp [chainCheck] at h
    exact base t hl (hh.trans (by exact_mod_cast h))
  | cons e es ih =>
    simp only [chainCheck,Bool.and_eq_true,decide_eq_true_eq] at h
    have hphys : ∀ a ∈ es, ∀ t : ℝ, (a.low:ℝ) ≤ t → t ≤ (a.high:ℝ) → a.realized t :=
      fun a ha => phys a (List.mem_cons_of_mem _ ha)
    apply ih e.high h.2 _ hphys
    intro t hl hh
    by_cases hf : t ≤ (front:ℝ)
    · exact base t hl hf
    · have hlow : (e.low:ℝ) ≤ t :=
        (by exact_mod_cast h.1.2.1 : (e.low:ℝ) ≤ front).trans (le_of_not_ge hf)
      exact Entry.sound e h.1.1 (phys e (by simp) t hlow hh) hlow

def lower : Rat := 4311899782451/10^12
def upper : Rat := 452/100

/-- The final interval theorem is conditional on physical realization of
each entry. It does not assert that the Hazel table has been Lean-verified. -/
theorem guarded_span (es : List Entry) (hn : es ≠ []) (hc : chainCheck lower upper es = true)
    (phys : ∀ e ∈ es, ∀ t : ℝ, (e.low:ℝ) ≤ t → t ≤ (e.high:ℝ) → e.realized t)
    {t : ℝ} (hl : (lower:ℝ) ≤ t) (hh : t ≤ (upper:ℝ)) :
    t ∈ Berstein.markovSpectrum ∩ Berstein.Perron.classicalSpectrum := by
  cases es with
  | nil => contradiction
  | cons e es =>
    have h := hc
    simp only [chainCheck,Bool.and_eq_true,decide_eq_true_eq] at h
    have base (x : ℝ) (hx : (lower:ℝ) ≤ x) (hy : x ≤ (lower:ℝ)) :
        x ∈ Berstein.markovSpectrum ∩ Berstein.Perron.classicalSpectrum := by
      have hlow : (e.low:ℝ) ≤ x :=
        (by exact_mod_cast h.1.2.1 : (e.low:ℝ) ≤ lower).trans hx
      have hhigh : x ≤ (e.high:ℝ) :=
        hy.trans (by exact_mod_cast h.1.2.2)
      exact Entry.sound e h.1.1 (phys e (by simp) x hlow hhigh) hlow
    exact chain_sound lower upper (e::es) hc _ base phys t hl hh

def parseNat (s : String) : Except String Nat :=
  match s.toNat? with
  | some n => .ok n
  | none => .error s!"invalid natural {s}"

def parseWord (s : String) : Except String (List Nat) := do
  let ds := s.toList.map (fun c => c.toNat - 48)
  unless !ds.isEmpty && ds.all (fun d => decide (1 ≤ d ∧ d ≤ 3)) do
    throw "invalid ternary word"
  pure ds

def parseEntry (lines : Array String) (i : Nat) : Except String Entry := do
  let ts := (lines[i]!.splitOn " ").toArray
  unless ts.size == 7 do throw "header"
  let row ← parseNat ts[0]!
  let l ← parseWord ts[1]!
  let r ← parseWord ts[2]!
  let a ← parseNat ts[3]!
  let b ← parseNat ts[4]!
  let low ← parseNat ts[5]!
  let high ← parseNat ts[6]!
  let positions : List (Option Int) := none :: ((List.range 41).filter (· != 20)).map (fun k => some ((k:Int)-20))
  let guards := positions.zip ((List.range 41).map (fun j => lines[i+1+j]!))
  pure ⟨row,l,r,a,b,(low:Rat)/10^13,(high:Rat)/10^13,guards⟩

def parseEntries (s : String) : Except String (List Entry) := do
  let lines := (s.splitOn "\n").toArray
  unless lines.size == 810*42+1 && lines.back! == "" do throw "manifest size"
  (List.range 810).mapM (fun i => parseEntry lines (42*i))

def audit (entries : List Entry) : IO Unit := do
  let mut front := lower
  for e in entries do
    unless e.check do throw (IO.userError s!"guard failed at row {e.row}")
    unless e.low ≤ front && front ≤ e.high do throw (IO.userError s!"chain failed at row {e.row}")
    front := e.high
  unless chainCheck lower upper entries do throw (IO.userError "chain rejected")
  IO.println s!"accepted {entries.length} entries, {entries.length*41} guard cases; final height {front}"

#print axioms Entry.sound
#print axioms chain_sound
#print axioms guarded_span
end Berstein.HazelGuardSpan

def runHazelGuardSpan (args : List String) : IO Unit := do
  let [path] := args | throw (IO.userError "expected manifest path")
  let es ← match Berstein.HazelGuardSpan.parseEntries (← IO.FS.readFile path) with
    | .error e => throw (IO.userError e)
    | .ok es => pure es
  Berstein.HazelGuardSpan.audit es
