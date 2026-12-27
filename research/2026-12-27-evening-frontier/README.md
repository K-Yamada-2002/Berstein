# 27 December evening: rank repair, cache reuse, and contextual guards

Exploratory continuation of the earlier short-language and rank10
draft. Numerical baseline was main dbf9314fea862b1a4e91f3987b9f0fe8dc0c4102.
The separate independently reviewed structural PR #151 was merged to
main during this run. It has no new interval. This draft is not part of
the verified interval ledger. The current certified connected lower
reach remains the #138/#139 result.

## Rank10: completed first inverse pass; later repair not closed

All 416,633 starting flags were checked by the reviewed original
inverse verifier. 408,470 accepted the first pass, 8,163 refused and
must be repaired; 4,116,744,611 incoming pairs and 3,139,237,541 boxes.
The exact contiguous receipts and aggregate hashes are in the earlier
[rank10 package](../2026-12-27-afternoon-search/rank10/README.md).
The later pass is split into disjoint complete-row subsets
[0,1290356) and [1290356,1478232) (6,385 + 1,778 refused flags,
5,199 + 1,504 distinct cells). Both runs load all 416,633 flags.
The completed phase receipts contain their exact pending-cell
partitions and duty multisets, independently matched by
`rank10/audit-phased.py`. Partial progress is not a complete repair
certificate. The local generator and exact row partition do not yet
give the global infinite path.

New direct selected-cover diagnostic on fixed, seeded 8,470
row/rank queries (marked and unmarked): 8,461 strict safe at
S16/total depth8, four additional strict at S32/total depth16,
four additional short hybrid (actual fired duties protected by a
strict recursive certificate). One query, row 777148 rank1, 117
atoms, still failed even with S64/total depth16 hybrid, whereas the
old rank-only control accepts it. The ratio-conditioned version
also fails at the recorded leaf. In that leaf the old donor
appends digit 2 on the first arm, landing at row 120479, atom 31,
which carries a zero-count incoming condition for state17 word
1131211231. Dropping only that flag or retaining only that flag
each separately permits the leaf (different donors); the joint
full flag set blocks the tested repertoire. Exact outward
landing refinement still leaves compatible other-arm continuations
at depth14. This is a concrete interacting guard obstruction in
this local method, not a mathematical impossibility for the whole
chart or spectrum.

The two matched inverse acceleration controls intentionally do not
change the hash-pinned first-pass verifier: attempting a whole
parent/rank strict direct-safe proof on its second use halves
boxes but is much slower (102,327 attempted full queries, 101,828
accepted, 64,855 later hits; 24.5s versus 129.3s shared-machine
wall time). Triggering only after a previous expensive inverse
query leaves failure IDs identical and modestly reduces work;
the matched sample is too small to establish a reliable speedup.

## R13 auxiliary candidate: dependency reuse, still no core

[Exact local-proof reuse rule, round 3, independent controls, and
atom-selective capture pilot](cache/README.md). Whole-row proof
reuse narrows the next exact query set from 2,627,968 to 364,731
rows. On a matched real 80-row deletion/replay control the
finer parent-atom dependency labels spare 65.4% of the atoms that
would be rechecked under whole-row invalidation; all retained
atoms pass an independent donor-only replay against the new table.
The global whole-row core after round 3 is empty, and the root's
band is still conditional only. Round 4 uses the exact invalidated
row set against the frozen round-3 mask.

## A mixed literal context offers a distinct lower guard

For the original four-word background plus the first state17
shortening and the added state32 word, replacing the second
state17 shortening 1131211231 by the literal extension
11312112312 (keeping the already excluded active extension
11312112313) allows next digit 1 but excludes next digit 2 after
that ten-active-digit prefix. The last 2 is **not active**.
A direct active-history edge screen and a separate state-aware
literal-prefix product DFA agree on the cap approximately
4.311784014239660211..., the latter with 75 states/187 edges,
every noncentral 3 and the fixed root splice checked. Thus a
conditional stronger cap <4.311784014240 exists without
forbidding the ten-digit prefix itself. This is a potentially
useful intermediate target, not a proved interval. The exact
mixed-prefix census and a replacement policy are different
obligations; the old rank rule cannot discard a whole mixed
suffix using its full length. See [a finite countdown protection
principle for mixed suffixes](guard/mixed-duty.md).

Exact one-word replacement screens for the other candidates keep
all other restrictions fixed. Only the reference second state17
shortening attains a cap lower than the current certified lower
reach by at least 1e-9 in the tested same-length replacement
family; two alternatives to the added state32 ten-digit word
(17/3132313231, 30/1323132313) attain the same practical lower
cap with minute improvements. Their exact landing and closure
obligations are separate.

## Reproduction scope

The pinned main checkout supplies the original chart, rank residuals,
and sources; the afternoon draft supplies the R13 auxiliary chart
and candidate masks. Rebuild or materialize these actual data files
as in the earlier receipts, bind all SHA-256s, and use a clean
working directory. To compile the direct drivers and local-phased
driver use C++20, with include paths to the pinned
`research/2026-12-25-revisable/steer` and `reroute` directories.
The local-phase driver arguments are chart, rows, bres, lowres,
failed-IDs, first row, end row; full flag input on stdin. Set
LOCAL_PHASE_WORKERS (2/3 in measured runs), LOCAL_PHASE_DIR (fresh
directory). Its completed shard files contain every assigned cell,
and the independent audit matches duty lists to the actual original
flag list. Never supply a partial first-pass receipt as a complete one.

For the physical cache work use the actual auxiliary chart and geometry
mask, compile trim-cache and trim-atomcache with C++17/OpenMP, and
cache-targets/core with C++20. The independent cache-audit driver
includes the afternoon R13 verify-independent.cpp (pass its path
with -I); its donor-only tests do not infer correctness from the
capture producer. All large working masks/cache binaries are
restart data, not public theorem certificates. They are omitted
from this draft; no claimed closure requires them because no
new interval is asserted.

Run the independent contextual guard from its folder with
`python3 -BS audit-literal-product.py <chart> <layers.json>`.
The screen scripts take the pinned main research directory as
their positional argument, and use active10.json in their working
directory. The literal DFA checks the mixed continuation directly
and is not dependent on the discovery screen. In all cases keep
the exact value, a verified model guard, local coverage, and
actual infinite spectral realization separate.

### Further guard censuses

The preparatory mixed-context census uses the active remaining length
for rank residuals and the full literal suffix for height compatibility.
It yields 130,947 flags for the mixed 11312112312 and 22,299 for the
original active 11312112313. The broad shortened prefix had 131,307
flags; the contextual alternative does not reduce the total initial
flag count, but allows a literal continuation previously disallowed.
These are new preparatory inputs, not accepted inverse proofs. The
specific diagnostic landing remains compatible with the mixed suffix.

For the alternative third-word guard, exact direct-inversion census
gives 57,467 flags for 17/3132313231 and 57,908 for 30/1323132313, versus
74,027 for the original 32/3231323132. The first alternative gives a
full candidate census of 400,073 flags (16,560 fewer) and 19 prefix
keys; the entry is unaffected. The independently reconstructed
literal-prefix product graph verifies a conditional cap
4.311744152619 (same practical reach as the original all-active
candidate). Changing the full flag set invalidates automatic reuse of
the old inverse-repair receipts; this is an alternative for a future
replay, not a proved extension.
