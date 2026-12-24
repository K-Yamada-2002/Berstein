# Uniform-chart finite support and reusable donor captures (2026-12-24)

Baseline Berstein commit `3c82124eead8affc6c7fa13caae1c7f4ddbef746`;
fixed upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`.
The charts are the A/B disjoint product (80 states, 80 ratio bins, D=192)
and the alternate thirteen-ban background (38 states, 120 bins, D=192).
Both use memory 1, the two next-digit restrictions, and 64 elementary
ratio slices per bin. **No new spectrum interval or global spectrum
gap is established here.**

## Necessary finite support (complete independent audit)

A chart atom requires every height in its closed height band for every
parameter in the stated shape/ratio rectangle. Fix a rational sample
shape on each arm and an exact rational parent width ratio. Enclose
each legal finite-depth cylinder by an outward continued-fraction
interval. The normalized coordinate of a growing arm is

    C_r(x;m,M) = (x-m)(1+rM)/((M-m)(1+rx)).

For fixed r, and x in the true hull, C is increasing in x and decreasing
in each of m,M. The finite cylinder hulls and normalized image are
therefore enclosed using integer outward rounding. Reflect the second
coordinate if the orientation bit requires it. The union of all
outer hull sums

    (X + lambda Y)/(1+lambda)

contains the actual normalized sum at that sampled parameter. If an
atom is not wholly within this finite union, it cannot be accepted
uniformly in this particular chart. The observation remains valid
for any depth of the *certificate search*, not merely the finite hull
depth used to witness a missing point. It does not rule out any height
at other shape/ratio parameters or different entries/languages.

The depth-three scans test middle, lower, upper and selected opposite
shape pairs and endpoints of each ratio bin. The independent
`independent_outer.cpp` builds every legal prefix via GMP exact rational
maps, normalizes endpoints by monotonicity directly (rather than using
the original verifier's independently rounded factors), converts once to
outward dyadic bounds, and sweeps the integer hull sums. Every rejected
atom was independently rechecked; the two masks agree in their entire
atom counts, with no independent extra exclusion.

| Candidate | Nonempty rows before | Initial atoms | Uniform atoms necessarily excluded | Remaining |
| --- | ---: | ---: | ---: | ---: |
| Alternate13, 10 sample parameter pairs | 346,560 | 66,539,520 | 6,715,921 | 59,823,599 |
| Mixed A/B, 6 sample parameter pairs | 510,720 | 98,058,240 | 9,857,410 | 88,200,830 |

See `receipts/*-independent3.json`. Both tests remove approximately
10% of the original candidate, not a proof of closure. The current
guarded root remains in each mask. The additional depth-two sample audit
(`alternate-outer2-audit.json`) checked 20,071 exclusions by a third
Python Fraction implementation.

## A concrete uniform atom obstruction at a shallow dependency

In a root-reachable exploratory HINT2 repair, the root 691948:120 had a
captured dependency path via 973555, 977043, 708186 to row 925794,
atom 188 (the nearest deleted donor was four dependency edges from
the root; three sibling paths ended at the same atom of 925794 or 925796).
After those deletions, the saved reachable demand graph contracted from
12,730,082 wanted/9,146,969 locally proved atoms to 76 wanted/22 locally
proved atoms. The path is a search-log diagnosis, **not** itself a
certificate of impossibility. This folder does not publish the large
unfinished checkpoint.

For a separate rigorous result, consider row **925794:188**, states
72 and 26, orientation 0, D=192. Use exact sampled chart parameters

    Q = 2^40, r_x = 785492140036/Q, r_y = 440409453827/Q,
    lambda = 277618088122/Q.

These rational parameters are within their chart boxes. The exact
height point

    z = 2055459/2097152 = 12332754/12582912

lies strictly inside [188/192,189/192], but the complete legal six-digit
outer cylinders on the two sides (443 and 454 cylinders, hence
201,122 pairs) do not contain z in any projected hull. The independent
Fraction replay in `source/audit_point.py` uses exact continued-fraction
composition and direct normalized monotonicity bounds. The nearest
outer hull endpoints around z are about 0.9801192118227816 and
0.9801376931083399, with exact difference in
`receipts/mixed-nearest-audit.jsonl` (approximately 0.0000184813).
At depth five on both sides one enclosing pair remained.

A point-skip test at total balanced depth twelve found 771 uncovered
points in an exact 65,537-point rational lattice of the coarse atom;
the independent exhaustive witness above establishes at least one
without relying on that faster traversal. Thus this **uniform chart
atom is genuinely impossible**, not just rejected by a sufficient
checker. It is not a gap in L or M, and the sampled parameters
need not be a realized physical entry. Splitting the height grid is
a natural response: in seven fixed parameter samples the depth-16
point test found exclusions only in the lower half of this atom,
while the upper half had no missing sampled point. That last
comparison is only a finite diagnostic, not a proof of the upper
half's inclusion. Both physical root atoms themselves covered all
65,537 sampled points at each of seven parameter samples and balanced
total depths 20 and 24; again, no interval follows.

## Search-only dependency optimization, checked by positive controls

`make_global.py` first traverses **all available moves** of a parent
parameter box using only already demanded child atoms. In mode 2 it
first tries each landing's already locally proved subset. It then
traverses the full surviving candidate for the uncovered residual.
The geometry, legality, narrowing, and exact closed-cover checks are
unchanged; only donor order and recorded dependencies differ. Mode 0
is the earlier per-landing preference. The same fixed input chart
and root run [2,33) were used for each control at S=16, total depth 5.

| Fixed seed | Root row | Mode 0 atoms/rows | Mode 1 atoms/rows | Mode 2 atoms/rows |
| --- | ---: | ---: | ---: | ---: |
| Bud | 1593 | 164,617 / 6,290 | 76,690 / 4,856 | 76,690 / 4,856 |
| Petal | 1036 | 139,407 / 5,627 | 50,692 / 3,866 | 50,692 / 3,866 |

All six resulting subtables passed the **unmodified original fixed
verifier**, not merely the search's own closure test. The proof of
the original intervals and the interval registry are unchanged.
Running time was not consistently shorter; the gain is the substantially
smaller dependency closure on these two fixed examples.

`make_chunked.py` additionally assigns the already captured donor
intervals to fixed-height target chunks inside the same successful
grouped query. Each chunk is a separate dependency block; a deleted
child atom need not invalidate unrelated target heights. For eight-atom
chunks, Bud retained 76,651 atoms / 5,115 rows; Petal 51,757 / 4,078.
Both also passed the original verifier. Smaller chunks add bookkeeping,
and improvement of speed or ultimate convergence is not assumed.

`make_conditioned.py` incorporates the previously justified
child-bin-conditioned ratio projection (see existing
`research/2026-12-23-wave-conditioned/verify.patch`) **only after ordinary
exact coverage fails**. The previously rescued coarse Petal row 466
with S=2,T=4 is a capture control: one ordinary failure, successful
conditioned retry, 31 target atoms in five separate blocks. Each block
was independently accepted by the existing conditioned checker with
only its own listed donor intervals available (165 counted dependency
atoms; zero failures). This does not assert the whole coarse Petal
chart closes. It demonstrates capture validity on an actual rescue.

## Refinement of exploratory checkpoints

Two shape/ratio subdivisions may be doubled without changing the base
row domain: every old dyadic sampled shape/ratio is retained at an
even-index new sample. `migrate_refinement.py` preserves the old HINT2
rows/blocks and optionally reopens candidates while clearing obsolete
demands. Likewise a height atom can be split into two new atoms
without changing the closed height band represented by its scaled
indices. `migrate_height.py` scales all old target and donor runs,
narrows the chosen root, and invalidates its old block so it can
reprove before the next reachability collection. Reopening is
explicitly enumerated fine atoms, not a claim those atoms close.
Both checkpoint conversions were exercised on Bud and the **resulting
entire fixed subtables independently replayed**:
- S16→32/T48→96 after 1,024 pops: 76,690 atoms / 4,856 rows.
- D36→72, old root 1593:15, refined root 1593:30 after 1,024 pops:
  144,043 atoms / 5,087 rows.

These are search aids, not new mathematical certificates. A migrated
checkpoint is never itself accepted as proof. A later positive
candidate still requires full independent fixed replay and physical
entry/noncentral guards.

## Reproduce

From a disposable directory with the pinned public Berstein checkout
available, run:

    bash replay-support.sh /path/to/Berstein /scratch/wave-support
    bash replay-controls.sh /path/to/Berstein /scratch/wave-controls
    bash replay-migration.sh /path/to/Berstein /scratch/wave-controls

The scripts use only fixed public inputs, Python 3, C++17 and GMP.
The two earlier research-only repair files are included unmodified in
`source/baseline/` with their exact public commit/hash; no separate
research checkout is needed when the original width chart, fixed inputs,
and verifier are available on main.
They compare exact chart/input hashes and arithmetic counts (wall
times omitted), replay the independent rational witness and every
positive subtables' original fixed checker. No unfinished HINT2 states
from the new root exploration are included or needed. All candidate
restarts and unclosed results remain separate experimental work.
