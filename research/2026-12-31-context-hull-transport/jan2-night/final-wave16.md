# Wave 16 and record-choice structural diagnosis

Exploratory continuation of draft #201. Main numerical interval and Lean
endpoint unchanged. All geometry uses the hash-pinned final wave15
candidate; no partially checked atom is counted.

## Width-ratio demand and independent root graph

The exact final wave15 mask is the input to wave16. Compact-RAM
newest-first extraction takes 1m18.952s actual elapsed and terminates
at 238,229,126 demanded atoms in 2,069,178 rows, of which
1,144,507 atoms in 298,397 rows need fresh repair.
The separate raw-record bitset audit verifies 237,084,619 nonrepair
atoms and every 4,796 literal root incidence, zero invalid, over
8,643,519 records and 567,545,161 spans.
Hashes: wanted 42213acdc7e60484321f966169156bbe7bf6270ae8085c0ed7872d2e6c40d2fc,
targets e1d928815076ae37fbe3b1f83af8245cebe76c5e23d514b2c6f1b62ba2210b84.
Raw demand archive SHA ee424bd5d797164bda2f129c49fc12d061e4354e07b40f9d15d4f8c02a6e0c89.

### How much can changing the old record selection help?

A complete actual matched control on the earlier wave14 input changes
record selection from newest-first to highest support horizon first.
The horizon is the number of rounds of the monotone recorded-proof-only
support operator that all donors survive (two finite layers are used,
with newest-first tie-breaking). This is an exact graph heuristic,
not an additional geometric proof. All old valid choices are scanned.
The first two support layers have 256,520,413 and 230,368,332 atoms.
The resulting demanded mask and repair list are nevertheless
**byte-identical** to the original actual wave14 (239,170,248 demand,
1,701,816 repairs) and independent raw-record audit zero invalid.
No repair-count improvement from this selection heuristic.

For the actual wave16 input we additionally compute an unavoidable
subgraph for the restricted old-choice model. An old record is intact
for a parent atom exactly when it associates at least one donor span
with that atom and every such span is present in the full frozen
candidate. A unique intact choice has every one of its donor atoms
forced in *any* subtable following the old choices from the literal
roots: deleting irrelevant candidate atoms cannot make an originally
invalid record intact or create a new old record. Starting at the
4,796 roots, recursively expand only parent atoms having exactly one
intact old record; stop at multiple-choice atoms or unsupported atoms.
This is a rigorous lower bound on dependency demand within that
restricted model, not necessarily the full minimal demand.

The independent bitset implementation counts valid old choices
separately, checks exact repair identities, and recomputes
reachability in the unique-choice graph. It matches exactly:
85,753,511 mandatory atoms = 26,744,782 unique expansions +
58,591,226 stopped multiple-choice atoms + **417,503 unsupported
atoms** that require repair if those uniquely available ancestors are
kept. The latter are about 36.5% of the actual wave16 repair count.
This lower bound does not apply if fresh proofs are synthesized for
currently supported ancestors or the root construction changes.
It explains why merely choosing a different already recorded proof
is insufficient to discharge all current obligations. New geometric
proofs, not just a different retrieval policy, are needed.

Raw matched control and mandatory graph archive SHA256
fca539f1ae7ea0188ff48184af76ddeaa18349bb39c6f118518cbc7a3a86c199.
Both exact masks and repair IDs plus independent audit logs in the
archive were verified by extraction.

## Historical donor row plus parent-height-neighbor replay

The wave16 clipped proposal expands the parent atom association by
eight height cells, but only as a heuristic donor-row candidate list.
All available surviving bands of those rows are proposed. The exact
primary re-proves each actual target atom, records only donor ranges
used by its proof, and then the independent checker is run on those
exact new captured spans, with no fallback to the frozen full table.
This re-proves **923,154 of 1,144,507 target atoms** in 241,647
nonempty accepted rows (80.7%). The primary geometry takes 92.763s,
the independently checked thin bank (4,404,668 spans) 15.636s,
zero failures. The old-record candidates themselves are not accepted
without new geometry. The 221,353 residual target atoms are passed
to the ordinary adaptive primary verifier.
Raw clipped replay archive SHA256
8a53a450367b6016977bc76eb378c6c2af914b94835dbd4cc802cd96c9b6e6d6.

Adaptive ordinary primary verifies 150,428 residual atoms and
deletes 70,925; independent thin recheck of every accepted atom
has zero failures (818,775 spans). Complete primary partition
1,144,507 targets, 1,073,582 retained, 70,925 deleted, no unfinished.
Primary archive and final priority rescue/entry receipts follow.

## Wave16 full final partition

The 4,096 highest-incidence deleted atoms are separately tested with
the fine-partition/history/labelled method; 526 newly accepted atoms
in 517 rows pass independent exact per-atom thin-bank replay with no
failures. All 298,397 original target rows / 1,144,507 target atoms
are completely partitioned: **1,074,108 retained tested, 70,399
deleted**, no unfinished. Candidate 426,208,114 atoms. Conditional
21-root guard union unchanged; the actual entrance replay remains
2,943 atoms on 4,796 literal thin donors (all remain in the final
candidate). No spectral interval or endpoint change.

- Primary raw archive cd5ed0a99d0b482e52af7f4af134af25e039a3812961617c1cf0a06213864d70.
- Final raw archive B7-2027-01-02-wave16-final.tar.zst SHA256
  9c2826e357e141d4436c44c661266853f5763d6dfd5d3bf052fe0f1b5e575f19.
- Final mask 69c0f1bd489ae28c046fd34f2f41c7e49b0946559c8cfec2d464d75a51059381
- Raw final bank ecff2fed9dbf8202d01a7add4cca16cd25010bf734052aa51f05b609b977e292
- Trim f5c4c3f1b60b39857f33dfcc3c6a05003ce25f9ddaddd04cb6d6f8f0f4470bbb

The full final archive includes the verified raw bank/mask/roots
and rescue/entry receipts. Wave17 actual compact-RAM root demand was
started separately from the final mask; all new results need separate
validation. The whole-recorded-choice fixed-point diagnostic and a
single-root versus all-root demand control are also underway; neither
is counted as an interval.
