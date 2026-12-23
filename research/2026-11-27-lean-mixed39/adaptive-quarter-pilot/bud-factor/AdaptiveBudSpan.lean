import AdaptiveBudEntryArithmetic

namespace Berstein.AdaptiveBudTraceCheck
open Berstein.AdaptiveBudPacket Berstein.AdaptiveBudCoverTree
open Berstein.GuardCases Berstein.Splice20 Berstein.Pad20

structure Entry where
  id : Nat
  words : PairWords
  loCell : Nat
  hiCell : Nat
  low : Rat
  high : Rat
  guards : List (Option Int × String)

def Entry.band (e : Entry) : Band := ((e.loCell:Rat)/36,(e.hiCell:Rat)/36)
def Entry.profile (e : Entry) : Profile := ⟨e.words.left,e.words.right,AdaptiveBudPacket.bans,e.low⟩

def Entry.check (e : Entry) (rows : Array (List (Nat × Nat))) : Bool :=
  entryGeomCheck e.id e.words && entryHeightCheck e.id e.words e.band e.low e.high &&
  (rows[e.id]?.getD []).contains (e.loCell,e.hiCell) &&
  decide ((18/5:Rat)≤e.low ∧ e.low≤e.high) &&
  totalReplay e.profile (fixtureLookup e.guards)

theorem Entry.sound {rows : Array (List (Nat × Nat))} {certs : Array (CoverTree TraceDonor)}
    (hc : checkAll rows certs = true) (e : Entry) (he : e.check rows = true)
    {t : ℝ} (hl : (e.low:ℝ) ≤ t) (hh : t ≤ (e.high:ℝ)) :
    t ∈ Berstein.markovSpectrum ∩ Berstein.Perron.classicalSpectrum := by
  unfold Entry.check at he
  simp only [Bool.and_eq_true,decide_eq_true_eq,List.contains_iff_mem] at he
  obtain ⟨⟨⟨⟨hg,hheight⟩,hb⟩,hsmall⟩,hguard⟩ := he
  obtain ⟨hid,hbox,hInv,hleg⟩ := entryGeom_sound rows e.id e.words hg
  obtain ⟨hord,hmin,hmax⟩ := entryHeightCheck_sound rows e.id e.words hg e.band e.low e.high hheight
  have hband : e.band ∈ canonicalNeed rows e.id := by
    unfold canonicalNeed Entry.band
    exact List.mem_map.mpr ⟨(e.loCell,e.hiCell),hb,rfl⟩
  have hne : ∀ b ∈ e.profile.bans, b ≠ [] := BudGuard.ne
  have hrev : ∀ b ∈ e.profile.bans, b.reverse ∈ e.profile.bans := BudGuard.rev
  have hpads : checkPad e.profile false = true := BudGuard.pad_accept
  have hside (u : List Nat) (hu : Avoids e.profile u) :
      Avoids e.profile (u ++ (pad false u :: sep)) := by
    apply one_side e.profile false u hpads hu
    · exact (show [] ∈ suffixStates BudGuard.profile by decide +kernel)
    · exact (show [2,1,3,1] ∈ suffixStates BudGuard.profile by decide +kernel)
    · simp
    · exact hne
  have hseam (u v : List Nat) (hu : Avoids e.profile u) (hv : Avoids e.profile v) :
      Avoids e.profile (seam false u v) := by
    apply seam_of_one_side e.profile false u v hne
    · exact (show ∀ b ∈ BudGuard.profile.bans, b.length ≤ sep.length by simp [BudGuard.profile,AdaptiveBudPacket.bans,sep])
    · exact hrev
    · exact hside u hu
    · exact hside v hv
  exact spectra_from_band hc (entryNode e.id e.words) e.words e.profile hid hbox hInv hleg rfl rfl rfl
    hne hrev false hseam hsmall.1 (receipts_of_totalReplay _ _ hguard) e.band hband hord (hmin.trans hl) (hh.trans hmax) hl

def chainCheck (rows : Array (List (Nat × Nat))) (front : Rat) (goal : Rat) : List Entry → Bool
  | [] => decide (goal≤front)
  | e::es => e.check rows && decide (e.low≤front ∧ front≤e.high) && chainCheck rows e.high goal es

theorem chain_sound {rows : Array (List (Nat × Nat))} {certs : Array (CoverTree TraceDonor)}
    (hc : checkAll rows certs = true) (front goal : Rat) (es : List Entry)
    (h : chainCheck rows front goal es = true) (lo : ℝ)
    (hbase : ∀ t : ℝ, lo≤t → t≤(front:ℝ) → t ∈ Berstein.markovSpectrum ∩ Berstein.Perron.classicalSpectrum) :
    ∀ t : ℝ, lo≤t → t≤(goal:ℝ) → t ∈ Berstein.markovSpectrum ∩ Berstein.Perron.classicalSpectrum := by
  induction es generalizing front with
  | nil =>
    intro t hl hh
    simp [chainCheck] at h
    exact hbase t hl (hh.trans (by exact_mod_cast h))
  | cons e es ih =>
    simp only [chainCheck,Bool.and_eq_true,decide_eq_true_eq] at h
    apply ih e.high h.2
    intro t hl hh
    by_cases H : t ≤ (front:ℝ)
    · exact hbase t hl H
    · exact Entry.sound hc e h.1.1 ((by exact_mod_cast h.1.2.1 : (e.low:ℝ) ≤ front).trans (le_of_not_ge H)) hh

theorem bud_span_spectra {rows : Array (List (Nat × Nat))} {certs : Array (CoverTree TraceDonor)}
    (hc : checkAll rows certs = true) (hroot : rootRowCheck rows = true) (es : List Entry)
    (h : chainCheck rows (437739/100000) (452/100) es = true)
    {t : ℝ} (hl : (4377195833024/10^12:ℝ) ≤ t) (hh : t ≤ 452/100) :
    t ∈ Berstein.markovSpectrum ∩ Berstein.Perron.classicalSpectrum := by
  have base (x : ℝ) (hx : (4377195833024/10^12:ℝ) ≤ x)
      (hy : x ≤ ((437739/100000:Rat):ℝ)) :
      x ∈ Berstein.markovSpectrum ∩ Berstein.Perron.classicalSpectrum :=
    bud_interval_spectra hc hroot hx (by simpa using hy)
  exact chain_sound hc _ _ es h _ base t hl (by simpa using hh)

def parseEntry (lines : Array String) (start : Nat) : Except String Entry := do
  let ts := parseTokens lines[start]!
  unless ts.size == 7 do throw "entry header"
  let id ← parseNat ts[0]!
  let l ← parseWord ts[1]!
  let r ← parseWord ts[2]!
  let a ← parseNat ts[3]!
  let b ← parseNat ts[4]!
  let low ← parseNat ts[5]!
  let high ← parseNat ts[6]!
  let positions : List (Option Int) := none :: ((List.range 41).filter (· != 20)).map (fun k => some ((k:Int)-20))
  let gs := positions.zip ((List.range 41).map (fun j => lines[start+1+j]!))
  pure ⟨id,⟨l,r⟩,a,b,(low:Rat)/10^13,(high:Rat)/10^13,gs⟩

def parseEntries (s : String) : Except String (List Entry) := do
  let lines := (s.splitOn "\n").toArray
  unless lines.size == 197*42+1 && lines.back! == "" do throw "manifest size"
  (List.range 197).mapM (fun i => parseEntry lines (42*i))

def audit (rows : Array (List (Nat × Nat))) (entries : List Entry) : IO Unit := do
  let mut front : Rat := 437739/100000
  for e in entries do
    unless entryGeomCheck e.id e.words do throw (IO.userError s!"geometry failed {e.id}")
    unless entryHeightCheck e.id e.words e.band e.low e.high do throw (IO.userError s!"height failed {e.id}")
    unless (rows[e.id]?.getD []).contains (e.loCell,e.hiCell) do throw (IO.userError s!"row failed {e.id}")
    unless totalReplay e.profile (fixtureLookup e.guards) do throw (IO.userError s!"guard failed {e.id}")
    unless e.low≤front && front≤e.high do throw (IO.userError s!"chain failed {e.id}")
    front := e.high
  unless chainCheck rows (437739/100000) (452/100) entries do throw (IO.userError "span checker rejected")
  IO.println s!"accepted {entries.length} entries with {entries.length*41} guard cases; final lower bound {front}"

#print axioms Entry.sound
#print axioms chain_sound
#print axioms bud_span_spectra
end Berstein.AdaptiveBudTraceCheck

def runBudSpan (args : List String) : IO Unit := do
  let [rowsPath,entryPath] := args | throw (IO.userError "expected rows and manifest paths")
  let rows ← match Berstein.AdaptiveBudTraceCheck.parseRows (← IO.FS.readFile rowsPath) with
    | .error e => throw (IO.userError e)
    | .ok rows => pure rows
  let es ← match Berstein.AdaptiveBudTraceCheck.parseEntries (← IO.FS.readFile entryPath) with
    | .error e => throw (IO.userError e)
    | .ok es => pure es
  Berstein.AdaptiveBudTraceCheck.audit rows es
