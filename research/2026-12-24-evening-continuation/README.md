# Evening exploration continuation, 2026-12-24 JST

**No additional interval of the classical spectra has been established in
these searches.** The connected certified lower reach remains
4.311899782449943131. Candidate ranges and measured local successes below
are not spectral exclusion or theorem statements.

## Verified pieces now in main

- #119: unrestricted six-local safety classification near 4.27 and seven-local
  extension obstruction; 11/13-local contextual relaxations; exact local
  inverse geometry; whole-language clocks; fine-height diagnostics and
  run-compressed dependency bookkeeping.
- #120: exact general symmetric/asymmetric hazardous-window cap formulas,
  joint short-language envelopes, finite closeness nets, arm-exchange
  quotient, dynamic inverse bands, nonuniform shape atlas, hazard-history
  local comparisons, old-envelope candidate charts and bridge remapping.
- #121: Y58 bridges (D208 and D3328 fixed comparison), additional safe
  eight-local strict expansions, tighter necessary donor cells.
- #122: history-conditioned Y70 strict language enlargement and negligible
  marginal gain on a fixed all-clone local probe.

All verified method changes are linked from docs/method-changes.md on main.
The table verifier is unchanged except where explicitly described for
independent local tests. The old numerical interval registry and figure
are unchanged; the Lean experiment is maintained separately in draft #118.

## Frozen search outcomes and practical next steps

1. **Hazel old product P53.** Initial checkpoint had 42,229,825 locally
   proved atoms, 2,253 missing atoms on 1,929 rows. Exact nested height
   refinement and compact donor projection in #119 recovered much of the
   local missing width without changing its physical shape/ratio chart.
   D416 additional 49,152 pops gave 84,054,001 locally proved fine atoms,
   8,453 pending rows. D3328 focused single root 73299:[1450,1451]
   after 48,013 pops gave 640,293,729 locally proved fine atoms and
   18,298 pending rows. D3328 run wall 1131.487 s, CPU 1091.991 s;
   no closure. More precise grids alone do not resolve the propagation
   of unresolved donor dependencies.
2. **Rare history wording, same geometry.** The unmodified old Hazel
   table passes 4,650/5,000 and 4,410/5,000 sample rows respectively under
   universal filters at k=7 and k=8. History-by-history local checks
   add no all-pair passes in this case (proved maximal filter actually
   occurs at each old state). Fresh k7 root-directed search capped at
   16,384 pops, 763,836 locally proved atoms, 63,034 pending. This is a
   test of a sufficient coverage condition, not an exclusion.
3. **Asymmetric 19-digit old-envelope product.** 86 states, guarded
   root 121903:[1450,1451] potentially covers
   [4.311899513633541336030669,4.311900487239505416261743].
   40,088 pops, 30,941,487 fine locally proved atoms, 134,940 pending,
   no removals, 301.444 seconds of the main loop. The static audits and
   root pass are in #120, no closed table.
4. **Geometry-preserving X57 bridge.** Exact remap of all 1,424,080
   old blocks, 2,415,312 target and 46,450,052 donor ranges to D3328.
   Reopen old heuristic deletions involving state35. The focused run
   76651:[1450,1451], 32,768 pops and 650.977 main-loop seconds,
   645,474,240 fine locally proved atoms, 10,948 pending. Not closed.
5. **Geometry-preserving Y58 bridge.** Original D208 near-closed graph
   can warm-add 10,223 exact local target atoms (10,060 new, 163 old);
   all 10,223 independently replayed subject to the old locally proved
   mask. D208 after 131,072 additional pops had 40,596,150 local atoms,
   30,993 pending, main-loop 671.575 s / wall 754.614 s. Warm checkpoint
   instead retained only 1,820 pending rows, a better next start.
   Parent D3328 exact fixed probes at 5,310 fine failures find 321
   recoveries using only old proved donor rows, or 991 with new-state
   candidate rows. The X57 counterparts are 3/292 (all pass-set
   inclusions independently replayed); both new candidate proofs require
   closure. A separate strict Y58 run re-captures 321 old-only and
   670 new-candidate local successes before garbage-collecting the
   frozen initial proof graph. This uses only old originally wanted rows
   plus new-state outer candidate rows, not the huge broad old mask.
6. **4.27–4.29 islands.** Verified actual new short-language extensions
   permit root words excluded by F4; three fine proximity windows are
   not intervals. Y6 wide candidate 4.29 root: 1201s/64,530 pops,
   2,002,897 local atoms/33,578 pending, selected-dependency core0.
   Compact retry 901.245s/640 pops, 1,547 local/18 pending/core0.
   Y8 warm same root: 450.558s/102 pops, 164 local/8 pending/core0.
   The warm mapped candidate (1,633,720 atoms) is not prior proof
   transport: 31 endpoint-compatible state pairs, exact 353,440-row
   candidate mapping audit and 101/128 local acceptance. Marker
   4.2836 root: 1000.09s then 210.03s followup, 81,032 local atoms/
   14,529 pending in final, core0. New atlas excludes unrealizable
   shapes, but only three of 128 fixed sample local failures recover.
7. **4.1 transfer / whole-language clock.** Narrow X36 symmetric
   200,000 pops (wall 583s, CPU565s), 187,502 local rows including
   781 inverse local rows, wanted 539,656, missing381,108, core0.
   Ready-only re-link on this fixed dyadic candidate reduces local rows
   187,502→47,336→2,383→21; inverse regions at those final21 rows
   reduce to zero (not nonexistence of an inverse closure on the
   original larger mask). Dynamic q-cut tight band narrows actual
   needed child cell sets; run-based core extraction obtains 16,671
   locally valid canonical continuous runs /212,602 expanded cells,
   core0 after 4,117,670→3,878,772 candidate-cell sweep, CPU167.633s.
   This points to overly coarse joint-band obligations, not a genuine
   gap in the spectrum.

More generous context is not alone sufficient: the Y70 true strict
history-dependent extension yields only +3 all-clone old-only local
passes and +0 when candidate new rows allowed. Prefer actual shape
and band/dependency conditioning, compact new root trials, and
warm Y58 or new short-language interval islands rather than blindly
growing the same uniform donor graph/depth. The outer-support
tests remove only fixed-chart candidate cells; no spectral impossibility.

## Private restart inputs

The owner has the following hash-pinned restart archives; they are
not necessary for replaying the publicly committed verified packages.
The restart states are exploratory and must not be presented as
accepted fixed proof tables. Recreate static charts and candidate masks
from their documented exact input pins, not from screenshots.

- Berstein-2026-12-24-numeric-evening-root-checkpoints.tar.zst
  d14f48d57a52341608b240c223ab50cd96a70e29a6f6d20427c5e4de2454ecfe
  (P53 D416/D3328 and k7 checkpoints, measured logs, exact decode checks).
- Berstein-2026-12-24-evening-island-restart.tar.zst
  95f5ff4c759b2c7675e0f0ad79b88a8fc82ea8f83edd8340c9c41178dec100b0
  (all three roots and warm transfer input masks, hashes, logs).
- Berstein-2026-12-24-transfer-evening-checkpoints.tar.zst
  5c838fcde9c1db1325bc2402126237f30b49eaebf09bbff6ba44350e57918292
  (old return18/X40, narrower X36, band/inner checkpoints).
- Berstein-2026-12-24-Y58-bridge-restart.tar.zst
  8576679812f421c610beaf0b51858972f5e657e84d635f1508467ce17d39ecde
  (warm and final D208 exact checkpoint roundtrips, complete source,
  candidate inputs and independent warm local replay). Use warm first.

All computation was on the existing cloud machine without paid external
resources. Raw replay inputs and caps are separate from the scientific
conclusion. Verified-method PRs have independently tested outputs and
centralized changes; this continuation log deliberately remains a draft.

The supplied seeded-focus.cpp is the discovery-only strict Y58 engine
used in the final attempt. Its two include paths are made relative to
the already published #119 source. Compile with C++17 and
-I/path/to/main/research/2026-12-24-run-mask/source. The original full
source bytes and exact input/command recipe are preserved in the
restart archive. Both seed lists are independently *rechecked* with
actual captures before the graph is collected. No new acceptance rule
is added to the independent fixed proof verifier.

## Final strict Y58 run

The original physical chart and only the old wanted mask plus new-state
outer candidates were used. The old proven mask plus new-state candidates
was separately preferred. All 1,424,080 old live blocks restored;
321/321 old-only and 670/670 candidate seeds were recaptured by exact
local tests. Before ordinary pruning, the best pending count was 1,830
with 661,421,658 fine locally supported atoms. Subsequent sweeping made
the situation worse: 16,384 pops, 716,881 checks, 60,807 deleted atoms,
609,941,972 locally supported fine atoms, 32,337 pending rows,
1,396,993 live checkpoint blocks. 425.536 seconds main phase after
prephase (300-second nominal budget with periodic repair overrun);
22:58:40 to 23:11:07 JST. No full proof (exit status 2).
Recover from warm Y58 rather than repeatedly prune a large chart.
Prefer more compact donor geometry, shape-specific recursive bands,
and additional separated islands around 4.27/4.29; none of these
negative search results is a proof of a spectral gap.

Final root continuation archive:
- Berstein-2026-12-24-evening-final-root-restart.tar.zst
  533438a668238c4977b09b81a47b4fe0193772a99388aae23de817b8118fc033
  (296,200,284 bytes; exact raw checkpoint roundtrips for N57, N58,
  asymmetric19, physical input masks, source and restart recipes).
  N58 raw final checkpoint SHA256
  eae26442572e6314e591826d3a5ef0edf01dcea21be8858927194b39406d4d24.
  Full table acceptance is not claimed. All evening calculations
  finished by 23:11 JST; 71 minutes of wall-clock exploration plus
  archiving and documentation.
