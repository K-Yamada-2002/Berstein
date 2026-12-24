import HazelStreamReplay

/-! The pure per-row parser/checker acceptance must imply RowAccepted
even for arbitrary text and arbitrary cache. This theorem does not
certify the outer IO, but closes the pure replay API's proof boundary. -/
namespace Berstein.AdaptiveHazelTraceCheck
open Berstein.AdaptiveBudCoverTree Berstein.AdaptiveHazelPacket

private theorem exc_bind_error {α β : Type} (e : String) (f : α → Except String β) :
    ((Except.error e : Except String α) >>= f) = Except.error e := rfl
private theorem exc_bind_ok {α β : Type} (x : α) (f : α → Except String β) :
    ((Except.ok x : Except String α) >>= f) = f x := rfl
private theorem exc_throw {α : Type} (e : String) :
    (throw e : Except String α) = Except.error e := rfl
private theorem exc_map_error {α β : Type} (e : String) (f : α → β) :
    f <$> (Except.error e : Except String α) = Except.error e := rfl
private theorem exc_pure {α : Type} (x : α) : (pure x : Except String α) = Except.ok x := rfl
attribute [local simp] exc_bind_error exc_bind_ok exc_throw exc_map_error exc_pure

private theorem guardedRows_sound
    {m : Except String (Array (List (Nat × Nat)))}
    {rows : Array (List (Nat × Nat))}
    (h : (do
      let out ← m
      if out.size != 1478232 then throw "wrong row count"
      if !validRows out then throw "invalid fixed rows"
      if !rootRowCheck out then throw "invalid root row"
      pure out) = .ok rows) :
    rows.size = 1478232 ∧ validRows rows = true ∧ rootRowCheck rows = true := by
  cases m with
  | error e => simp at h
  | ok out =>
    by_cases hs : out.size = 1478232 <;>
      by_cases hv : validRows out = true <;>
      by_cases hr : rootRowCheck out = true <;>
      simp [hs,hv,hr] at h
    subst rows
    exact ⟨hs,hv,hr⟩

/-- Even arbitrary file text cannot produce a successfully parsed table
without the exact size, legal bands and root-row comparison. -/
theorem parseRows_implies_valid {s : String} {rows : Array (List (Nat × Nat))}
    (h : parseRows s = .ok rows) :
    rows.size = 1478232 ∧ validRows rows = true ∧ rootRowCheck rows = true := by
  unfold parseRows at h
  exact guardedRows_sound h

theorem checkedRowCached_implies_accepted
    {parts : Nat} {rows : Array (List (Nat × Nat))} {cuts : Array Rat}
    {id : Nat} {lines : Array String} {cache cache' : AxisCache} {counts : Counts}
    (h : checkedRowCached parts rows cuts id lines cache = .ok (counts,cache')) :
    RowAccepted rows id ∧ counts.rows = 1 := by
  unfold checkedRowCached at h
  split at h
  · cases hp : parseNat (parseTokens lines[0]!)[1]! with
    | error e => simp [hp] at h
    | ok x =>
      simp [hp] at h
      split at h
      · contradiction
      · cases ht : readProof parts (canonicalRow rows id) cuts (lines.push "") 1 (canonicalNeed rows id) {} with
        | error e => simp [ht] at h
        | ok data =>
          obtain ⟨j,box,c,tree⟩ := data
          simp [ht] at h
          split at h
          · contradiction
          · split at h
            · split at h
              · split at h
                · rename_i hc
                  refine ⟨⟨tree,?_⟩,?_⟩
                  · exact (checkCachedTree_eq _ _ _ _ _).symm.trans hc
                  · exact (congrArg (fun p : Counts × AxisCache => p.1.rows) (Except.ok.inj h)).symm
                · contradiction
              · contradiction
            · contradiction
  · simp at h

/-- The exact partition plus successful pure cached replay of every
listed row entails the mathematical all-row condition. Different rows
may use different shape refinements or certificate text. -/
theorem checked_cached_partition_to_all
    {rows : Array (List (Nat × Nat))} {cuts : Array Rat}
    (hs : rows.size = 1478232) (hv : validRows rows = true)
    (batches : List (List Nat)) (hp : partitionCheck rows batches = true)
    (ha : ∀ ids ∈ batches, ∀ id ∈ ids,
      ∃ (parts : Nat) (lines : Array String) (cache cache' : AxisCache) (counts : Counts),
        checkedRowCached parts rows cuts id lines cache = .ok (counts,cache')) :
    ∃ certs : Array (CoverTree TraceDonor), checkAll rows certs = true := by
  apply partition_to_all hs hv batches hp
  intro ids hids id hid
  obtain ⟨parts,lines,cache,cache',counts,h⟩ := ha ids hids id hid
  exact (checkedRowCached_implies_accepted h).1

/-- The spectral conclusion now consumes successful pure replay directly.
The actual IO/hash-bound acceptance receipts are still operational
evidence for the premise, not a reduction of it by the Lean kernel. -/
theorem hazel_span_of_cached_partition
    {rows : Array (List (Nat × Nat))} {cuts : Array Rat}
    (hs : rows.size = 1478232) (hv : validRows rows = true)
    (batches : List (List Nat)) (hp : partitionCheck rows batches = true)
    (ha : ∀ ids ∈ batches, ∀ id ∈ ids,
      ∃ (parts : Nat) (lines : Array String) (cache cache' : AxisCache) (counts : Counts),
        checkedRowCached parts rows cuts id lines cache = .ok (counts,cache'))
    (es : List Berstein.HazelGuardSpan.Entry)
    (he : Berstein.HazelEntryGeometry.spanCheck (fun id => (rows[id]?.getD [])) es = true)
    {t : ℝ} (hl : (Berstein.HazelGuardSpan.lower:ℝ) ≤ t)
    (hu : t ≤ (Berstein.HazelGuardSpan.upper:ℝ)) :
    t ∈ Berstein.markovSpectrum ∩ Berstein.Perron.classicalSpectrum := by
  obtain ⟨certs,hc⟩ := checked_cached_partition_to_all hs hv batches hp ha
  exact Berstein.HazelComplete.hazel_span_spectra hc es he hl hu

/-- Direct end-to-end pure checker theorem. Parsing the rows supplies
the fixed size and valid-row premises; matching the exhaustive partition,
accepted row calls and the entrance/guard span check supplies the rest. -/
theorem hazel_span_of_parsed_cached_partition
    {rowText : String} {rows : Array (List (Nat × Nat))} {cuts : Array Rat}
    (hrows : parseRows rowText = .ok rows)
    (batches : List (List Nat)) (hp : partitionCheck rows batches = true)
    (ha : ∀ ids ∈ batches, ∀ id ∈ ids,
      ∃ (parts : Nat) (lines : Array String) (cache cache' : AxisCache) (counts : Counts),
        checkedRowCached parts rows cuts id lines cache = .ok (counts,cache'))
    (es : List Berstein.HazelGuardSpan.Entry)
    (he : Berstein.HazelEntryGeometry.spanCheck (fun id => (rows[id]?.getD [])) es = true)
    {t : ℝ} (hl : (Berstein.HazelGuardSpan.lower:ℝ) ≤ t)
    (hu : t ≤ (Berstein.HazelGuardSpan.upper:ℝ)) :
    t ∈ Berstein.markovSpectrum ∩ Berstein.Perron.classicalSpectrum := by
  obtain ⟨hs,hv,_⟩ := parseRows_implies_valid hrows
  exact hazel_span_of_cached_partition hs hv batches hp ha es he hl hu

#print axioms parseRows_implies_valid
#print axioms checkedRowCached_implies_accepted
#print axioms checked_cached_partition_to_all
#print axioms hazel_span_of_cached_partition
#print axioms hazel_span_of_parsed_cached_partition
end Berstein.AdaptiveHazelTraceCheck
