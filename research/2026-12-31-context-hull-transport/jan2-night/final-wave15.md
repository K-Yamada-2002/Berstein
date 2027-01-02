# Wave 15 complete, accelerated by recertifying historical donor rows

2 January 2027 evening. B7 remains exploratory. No global table closure,
new spectral interval, gap or Lean update.

## Full actual repair

The exact audited wave15 demand contained 1,320,571 target atoms in
312,107 rows. The new historical-row proposal scans all old records
associated with each target atom and permits any currently live
band in those donor rows. It does not trust the old invalidated
record itself. Its output contains 29,088,691 candidate spans for
1,053,075 associated atoms. An exact primary thin replay re-proves
874,672 atoms in 212,711 rows (119.897s geometry time), capturing only
those ranges used by the new proof. A fully independent thin verifier
on these exact captured sets verifies all 874,672 atoms and
5,063,864 spans, zero failures (26.436s geometry time).
Thus 66.2% of the entire wave's repair atoms were discharged with
re-used donor-row candidates, not with an unconstrained fresh search.

For the remaining 445,899 atoms / 177,448 rows, adaptive ordinary
single-traversal geometry completes every row, retaining 358,775,
deleting 87,124 atoms. Exact independent thin replay on the actual
captured sets accepts all 358,775 atoms and 1,508,196 spans with zero
failures. Primary and independent geometry times were 134.705s and
4.792s respectively. These are actual measured runs, not extrapolation.
The disjoint exact parent-atom identity partition is checked before
combining captures; no unprocessed row is credited.

Prioritize top 8,192 deleted atoms by all historical wanted-parent
incidence counts. All 87,124 initial deletions are referenced; the
scan reads 8,643,519 records and 567,471,460 spans. The specialist
fine-partition/history/labelled method completes all 7,528 selected
rows in 141.039s and re-proves 1,035 atoms; all 1,035 pass an independent
exact per-atom captured-bank replay, zero failures. This is a heuristic
priority, not a statement that every referenced atom is required.

**Final exact wave15 partition:** 312,107 rows / 1,320,571 targets,
1,234,482 retained tested (874,672 historical +358,775 ordinary
+1,035 specialized), 86,089 deleted, zero unfinished rows or atoms.
6,645,761 raw captured spans. Candidate 426,278,513 atoms. The exact
21 guard union is unchanged at
[4.301922980815770948,4.311817639275288707] conditional on a closed
table; no new lower spectral endpoint. Independent literal entry replay
of all 2,943 entrance atoms passes using the same 4,796 captured donor
atoms, all still in the final mask.

## Additional controls

A matched pilot on 4,096 actual residual wave15 rows grants a
parent-height margin of eight cells to historical donor-row
proposals. It independently proves 3,628 of 9,821 target atoms on
their exact new sparse captures; all are also accepted by the full
ordinary residual pass, so there is no extra final atom credit.
This is a potential acceleration for future repair waves.

The compact-RAM newest-first demand program preprocesses the raw bank
in sequential order, packs donor spans into 64-bit words, assigns
disjoint first-valid record masks, then traverses only that compact
graph entirely in memory. All 200 synthetic controls (four programs)
match exactly. On the complete actual earlier wave14 input it produces
byte-identical wanted and repair files, with 245,800,417 packed spans
(1,966,403,336 bytes), 5,819,067 selected-record dispatches. The measured
elapsed time is 1m40.272s versus 11m18.999s for the winner-bitset
actual control; concurrent loads differ, so these times are observations,
not an isolated benchmark. The mathematical fixed point is unchanged.

## Durable exact checkpoint

- Wave15 demand archive SHA256 89a8c1b3c2251e243d77d875e49fc480030f39b873172c52b24546f0313433b7.
- Clipped actual capture archive SHA256 7a16e865ad4d7c98e801987e55b779c9c395f739bce5cccf0975817cbcce1e00.
- Primary exact merge archive SHA256 a77e5a33b218b37756649eb7c28223edba8cb8898e4b27bd4716e439fa0e3dce.
- Final archive B7-2027-01-02-wave15-final.tar.zst SHA256
  cdcabbe316d8e3e309f2bc4aae6e8b11f74919f27d7c3808fc2738ef20ca2bf2;
  contains the full final bank/mask/roots plus priority rescue and entry
  receipts. All raw archives have exact hash manifests, independently
  checked by re-extraction. Restore final archive atop the historical
  banks to run further demand; earlier primary and clip archives are
  retained for proof replay.
- Final mask 2eb6c15e911d8b77479d040f7ae3534effc0811937884f617476e5f91837163f
- Raw final bank 89f569a87234c03d78810f7d7719eb22ad1a0d2803770afe1a40b8ace2c90520
- Trim delta ec00697f215b967cc59bf7d94054d650d7625221b0ec59e55089bb11f75c06b7

Phase2 source and concise receipts jan2-night-phase2.tar.zst
SHA256 6d8db95ff456f40884f3b0d0e7deb3e15e1d594870ab46e4c526d7ce46292e2d.
The companion note on ternary self-sum gaps is an analytical
corollary for the restricted self-sum (not the classical spectra).
Wave16 continuation uses the compact-RAM selection and parent-height
proposal variation, with independent demand audit and full replay
required before credit. No speculative terminal result is recorded
here.
