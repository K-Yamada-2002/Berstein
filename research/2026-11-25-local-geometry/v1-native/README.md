# 22 JST: alias-preserving V1 transfer for 4.1

This is a **draft diagnostic**, not a V1 certificate for a new interval
or an exclusion from either spectrum. The separately proved full
local dimension and non-splice point are in [PR #19](https://github.com/K-Yamada-2002/Berstein/pull/19).

## Recover a complete positive control before diagnosing failure

The previous width-coordinate prototype lost the known `{313}` control.
Here we keep common V1 side interpolation knots, actual derivative-anchor
ratios, and exact endpoint identities. For grammar-aware extremes we use
canonical eventually periodic digit strings, with outward dyadic enclosures
of rational CF cylinders. For a constant derivative alias use the
primitive quadratic polynomial and the selected root of `d+c*child_anchor`,
not a floating point equality. For intermediate shape invariance, the
optional shape update intersects the original suffix bounds with iterative
hulls of all legal predecessor images, retaining any configured physical
seed. Each stage contains the image of the next stage; the final result
is still forward invariant.

The independent exact geometry checker uses another Möbius recurrence
and checks the eventual-periodic identities and derivative algebra,
including shape images and concrete seed bindings. On regenerated
`{313}`, the original 2,131,652 Boolean rows, reindexed **without
adding any**, pass the pinned independent C++ auditor in both shards:
1,078,237 and 1,053,415 rows, no failures (wall times 210.86 s and
202.20 s while overlapping with other work). The actual g192 seam
and its reflection were also sampled. This is a complete calibration
of post-fixedness of the ported positive mask, not a rerun of all
physical grafts into the old published interval.

Ablating equality/correlation on eight old control cells separates the
loss mechanisms. All eight pass V1. Replacing the signed endpoint
difference by independent ranges loses g226/+105 type30, g192/−106
type30, and g226/+106 type30 on the same actual mask. Varying the two
anchor ratios independently additionally loses g152/−26 type29.
Thus even the known control fails if the equal endpoints and shared
ratio are not preserved. Converting to width ratio is legitimate
as `rho_width = rho_anchor * w_R/w_L`, but treating those factors
as independent loses the cancellation this experiment detects.

## Matched negative trials

- W8, 36 sides, 32 bands, exact V1, width index 115, ratio pitch 41/40,
  total length ≤4 plus spine-7: zero at r13, 416.51 s. The actual
  A/B q types 7 and 8 disappear at r7 and r9.
- W8, total length ≤5 plus spine-6: zero at r13, 1,221.79 s under
  concurrent work. Unlike mere grid refinement, this tests a larger
  child menu; max-depth-5 arithmetic needs the early 128-bit scale
  bounds in the search source to avoid constructing an out-of-range
  intermediate ratio. Depth five retained more real donors for the
  physical root before r9, but did not find a fixed family.
- W8, length ≤4, same menu as the first run, with 12 grammar-driven
  shape hull updates: total shape width 65.69% of the original,
  36 sides, independent semantic check passes. Still zero at r13
  after 526.46 s under concurrent work. This tested smaller invariant
  shape boxes, not just more iterations. Do not restart those masks.
- W17 (old 17 words), memory one plus complete DFA suffix, 101 sides,
  32 bands, depth and spine 4, pitch 21/20: cap at 1,550 s, last full
  round r6 with 11,544,219 provisional rows, not closure.
- New W17-longer list: exact compiler and independent geometry replay
  prepared 127 sides and two root bindings, with 10 hull steps reducing
  total shape width to 80.52%. No complete closure run on this variant.
- The very small `{13,31}` safe background (all 3s flanked by 2 or 3)
  with 6 sides and total length 6 reaches zero at r8 (54.22 s).
  The 5-rule and 11-rule partially relaxed alternatives are distinct:
  `131` is prohibited, and the 1-tail beside a 2-neighboring 3 may
  be `11`, or in the 11-rule variant also `123` paired with a
  `21` tail. Exact finite tests give caps 4.083491 and 4.088448.
  Any future compact patch can graft these backgrounds beyond an
  all-2 collar; the local (q) core requires its own dominance audit.
  `neighbor-ceiling.py` also generates maximal raw-cylinder choices
  at specified radii by splitting dangerous 1/2 rectangles. It
  found 13, 15, and 37 words at radii 3, 4, and 5. These are generated
  safe grammars, not benchmarked covering families.

## First failing actual cells

At W8 A/B (g1/−45, q near knot 0.2431), the pinned verifier on the
frozen pre-r9 mask rejects type8 in both orientations. Splitting the
ratio into 64 slices does **not** rescue type8 on any slice. Fixing
the physical ratio and narrowing the parent band to [0.243,0.245]
does give a valid one-step cover with the same provisional donors.
A separate actual-prefix reconstruction gives a common inner and
outer covering component about q+[−81.043,+36.704]e−12 before r9.
For depth five there are 33 such point donor arcs versus 20 at length
four; the component reaches roughly q+183.967e−12. After W8 r10
even the physical outer donor union omits q; changing verification
precision alone cannot rescue that frozen mask.

For W17 A′/B′ the deleted type31 at g4663/−33 behaves differently.
Before r2, the independent check passes only 3/4 equal ratio slices;
at 64 slices the failures are exactly slices 58–63 (zero-based).
The actual physical ratio is at about 0.8684 of its bin, so it lands
in the passing region. At the physical ratio the complete type31
already passes, even without specializing the two shape ranges.
However, its only actual q-reaching child is the move (3,empty)
from g5572/+9 with types 30 and 31. By r5 the whole physical donor
union omits q. This is why fixing the root's ratio alone does not
produce a post-fixed family.

The structural control is decisive for the choice of root: the
alternate collar A′/B′ cannot realize **any** centered Markov
value in a tiny whole band containing q (not merely under W17).
With the 39 globally necessary words a direct exact prefix check
exhausts its frontier in 12 layers at radius 7e−14; without any
necessary words there are 270 live states on the exact algebraic
chart, so the necessary-rule qualification matters. The subsequent
[exact rooted endpoint proof](https://github.com/K-Yamada-2002/Berstein/pull/20)
fully describes this particular gap. Use A′ only on one side of it;
the preceding q donor tests calibrate the algorithm, not a feasible q
coverage target.

A recovery experiment splits only the four root bins, including
the two reciprocal partners, into quarters. It maps the **pre-r2**
provisional mask to the new 107 bins, never drops old data for a new
run, and watches the actual physical bins. The A′ type31 still fails
in the coarse quarter containing the real ratio, as the pinned
sliced auditor predicts. The separately generated 103-bin variant
places only two narrow 1/64 cuts around each actual scale. That
version passes a one-step pinned audit of all 28 parent rows at
g4663/−32 on the initial remapped mask; the reflected g1763/41
still misses type31 because the child ratio enclosure is not fully
correlated. No fixed family has been obtained. Prioritize the only
real donor g5572/+9 and local descendant support; do not spend
another cold W8 or coarse W17 run without a changed invariant.

See [bounded runs and continuation](bounded-runs.md) for the final checkpoints and physical candidate bits.

## Replay

The scripts use Python 3 with assertions enabled, a C++17 compiler,
and the pinned upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`.
Run from an isolated scratch directory; leave previous masks read-only.
The C++ search rounds are diagnostic. A future nonempty fixed family
still needs independent full closure, independent binding of the
actual root coordinates, and all-position dominance before an
interval claim or changes to the figures.

    W8=131,2313,3132,323,23121,12132,22312,21322
    python3 -B generate-native.py positive 313
    python3 -B generate-native.py w8 "$W8" --width 115 --pitch 41/40 --spine 7 --syntactic-tags
    python3 -B generate-native.py w8-d5 "$W8" --width 115 --pitch 41/40 --spine 6 --depth 5
    python3 -B generate-native.py tuned-w8 "$W8" --width 115 --pitch 41/40 --spine 7 --shape-steps 12
    python3 -B generate-native.py w17 ../safe-rule-5-8.json --width 47 --pitch 21/20 --spine 4 --depth 4 --memory 1
    python3 -B generate-native.py near-safe-low near-safe-low.rules.json --width 100 --pitch 21/20 --spine 5 --depth 5 --memory 1 --shape-steps 10
    python3 -B generate-native.py near-safe-expanded near-safe-expanded.rules.json --depth 4 --memory 1 --width 90 --pitch 26/25 --spine 5 --shape-steps 10
    python3 -B audit-native.py positive.dat positive.json
    python3 -B audit-native.py w17.dat w17.json
    c++ -O3 -std=c++17 native-depth5.cpp -o native
    python3 -B physical-watches.py w17.json w17-study.json.watch
    ./native w17.dat w17-study.json --round-limit 7
    python3 -B refine-ratio-grid.py w17 w17-ratio w17-study.json.watch-r2-before.bin
    python3 -B refine-ratio-grid.py w17 w17-physical w17-study.json.watch-r2-before.bin physical
    python3 -B priority-sparse.py native-depth5.cpp native-sparse.cpp
    c++ -O3 -std=c++17 native-sparse.cpp -o native-sparse
    ./native-sparse w17-ratio.dat w17-ratio-study.json --resume w17-ratio-seed.bin --round-limit 14
    python3 -B no-reverse.py native-depth5.cpp native-rescan.cpp
    c++ -O3 -std=c++17 native-rescan.cpp -o native-rescan
    V1_WORKERS=2 ./native-rescan near-safe-low.dat near-safe-low-rescan.json --round-limit 35

For the positive mask, use the `generate.cjs` and `unpack.py` in
`research/2026-11-24-short313-sqrt20` to regenerate `geometry.meta.json`
and decode `adopted.bin`; run
`python3 -B reorder-reference.py geometry.meta.json positive.json adopted.bin positive-mask.bin`.
Then run the unmodified pinned C++ auditor for geometries 0–162 and
162–324. For local audit scripts:

    python3 -B ablate-v1.py "$UP/Markov_interior/old/audit.cpp" ablate.cpp
    c++ -O3 -std=c++17 ablate.cpp -o ablate
    python3 -B diagnostic-slices.py "$UP/Markov_interior/old/audit.cpp" ratio-slices.cpp
    c++ -O3 -std=c++17 ratio-slices.cpp -o ratio-slices
    sed '/^int main(/,$d' ratio-slices.cpp > physical-window.cpp
    cat physical-main.inc >> physical-window.cpp
    c++ -O3 -std=c++17 physical-window.cpp -o physical-window
    ./ratio-slices w17.dat w17-study.json.watch-r2-before.bin 4663 -33 31 1 4 16 64
    python3 -B physical-control.py w17 w17-study.json.watch-r2-before.bin 1 31 whole
    python3 -B physical-donor-exact.py w17 w17-study.json.watch-r5-after.bin 1 4.1
    python3 -B physical-donor-exact.py w8 w8-study.json.watch-r9-before.bin 0 4.1

Do not force values or substitute masks from an unbound input. Configure
run limits to the machine; recorded wall times include some overlap.
