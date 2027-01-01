# Cross-fiber mesh refinement at the two targeted hole rationals

1 January 2027 JST. This is the geometry addendum to the eleven-point
grid and the two new short-fiber proofs. All 13 literal certificates
are included for self-contained geometry replay. The underlying
finite-family proofs are in the companion grid-residual and
hole-fibers packages (same five ordinary bans, exact return
identities, strict noncentral guard, and legal padding at every
cut). There is **no new interval inclusion or proved spectral gap**.

The previous restricted-model hole was
(4.100400001,4.100548029) of width 0.000148028.
Among its reduced rationals of denominator≤249, exact enumeration
finds seven; 775/189 has the smallest denominator and 857/209
is the closest to its midpoint (see target-selection receipt).
Both were already known exact spectral points from the old
denominator≤220 theorem. The new proofs supply much larger
concrete strict fiber families at these two values, not new point
membership.

## Three-way comparison, with a point-only control

As before, orient each exact-level family so the smaller fractional
tail is left. For level i let K_i denote its physical left arm set,
and its matched right set is t_i−3−K_i. For every ordered pair
whose full independent stem rectangle is strictly between the
ordinary bound G=139957/34155 and 4.52173, one may mix those
left and right arms and obtain actual S points by the ordinary
strict finite-defect return proof. The two new families'
separate padding obligations are checked in their literal
certificate audits: 775/189 needs no extra pad, while 857/209
left cuts take one digit 1 before all-2 and right cuts are
immediate. Thus mixed arms can all be truncated and completed
using the padding appropriate to their own language state.

The same exact geometry comparison as the previous grid package
now handles arbitrary denominators (189 and209): outward-round
t_j itself when forming integer-grid outer cross-sums, rather
than assuming it lies exactly on the chosen rounding grid.
Of the 169 ordered pairs, **129** have certified strict
rectangles; no universal membership statement is made for the
other 40.

For each family, sample up to 32 actual repeated-loop periodic
codes across its sorted physical left cylinder list. Cross these
with sampled right arms of every safe pair, enclose each actual
height by exact rational arithmetic rounded outward at 10^24,
retain only enclosures wholly inside [4.1,4.102], and add the
known exact rational levels (floor/ceiling enclosures for the
two extra rationals). The chain of enclosures from the left
endpoint to the right endpoint gives a rigorous upper bound
on any actual S/L/M gap wholly inside the window, because each
adjacent pair of actual witness heights is separated by at most
the maximum of the two cross-endpoint distances. The exact order
of points inside their enclosures is not assumed.

Compare the following three cases, using identical old samples
and safety checks:

| family used | witness enclosures in window | maximal chain step upper |
|---|---:|---:|
| previous eleven families | 5183 | 0.00014802971135895402 |
| previous eleven + **only** the two known rational points | 5185 | 0.00012459779103258278 |
| thirteen enriched families, safe cross-pairs | 13196 | 0.0000983790926740572 |

The last case has at least **12,748 distinct actual points**
certified by disjoint exact enclosures. The maximal step upper
improves by ~21% relative to the point-only control.
Its exact value is

    49189546337028601277 / 500000000000000000000000.

Thus the improvement is attributable to the new fiber families,
not just adding the already known two rational levels.
This is an upper bound on any gap within the window, not a proof
there is a gap or that there are no smaller gaps; we do not
assert an improved globally best known bound.

## Specifically inside the old restricted hole

The point-only control has just two enclosures wholly in the
old hole (the two added rationals), and maximal local witness
chain step ≤0.00007846889952147052.
The enriched family has **1490** enclosures wholly in that
open window and at least **1486 distinct actual heights**;
its maximum local chain step is bounded by

    7515047713529298369 / 200000000000000000000000
      ≈ 0.00003757523856764649.

Here local chain steps include all consecutive enclosure pairs
whose possible joining span intersects the old window. Hence
any actual gap contained in the old window must be crossed by
one of those steps. This is a concrete new local mesh bound,
not mere membership of two points.

## Restricted-model outer cover, not classical gaps

Enclose each finite family's whole left Cantor set by the
union of first complete loop image intervals, rounded outward
at scale 10^9, and form exact outward rounded cross-sums.
In the old hole the enlarged restricted model still has 67
uncovered intervals, the largest width exactly 9393/250000000
=0.000037572. Across the entire [4.1,4.102] window its largest
uncovered interval moves to

    (4.101501104, 4.101599482), width 49189/500000000 = 0.000098378.

There are 725 uncovered intervals of this outer model.
These counts and maximal width are the same even when enclosing
all 169 modeled cross-pairs, including the 40 whose whole
mixed rectangles were not safety-certified. In particular the
reported holes exclude all cross-products of the chosen finite
families, not just the certified-safe subset.
They are **not holes of the full Markov/Lagrange spectra**:
other representations outside these finite families can enter.

The near equality between the largest restricted-model hole
width and the actual witness-chain upper local/global bounds
identifies where this finite family has stopped improving,
without claiming any genuine gap. Merely re-running the same
first-return geometry with these fixed families cannot turn
the restricted outer holes into coverage of the entire window;
new representations would be needed.

## Exact replay

The two independent geometry implementations use different
Möbius multiplication orders, union methods and repeated-code
enclosure paths. Both reproduce the physical diameters,
all 169 rectangle predicates, both point-only and enriched
chains, the local old-hole controls and the restricted outer gaps.
They separately check every literal residual return identity
for all 13 levels; the finite IFS separation, weight and
ordinary padding audits are in the companion literal proof
packages.

    python3 -BS check_target_selection.py | diff -u target-selection.json -
    python3 -BS hole_geometry.py manifest.json | diff -u geometry.json -
    python3 -BS audit_hole_geometry.py manifest.json geometry.json | diff -u audit-geometry.json -
    sha256sum -c SHA256SUMS

The certificates are unchanged literal gzip JSON. No
interval record or Lean assertion is updated by this addendum.

### Optional next diagnostic, not pursued here

Inside the new restricted-model hole (4.101501104,4.101599482),
the arithmetic target 525/128=4.1015625 has the smallest reduced
denominator, and 808/197 is another point with denominator≤220
(parent exact integer enumeration). The previous denominator-220
certificate likely already proves both values as strict fiber
centers. A future extension should first recover those records
and target a genuinely stronger short-entry family, not duplicate
membership. No search was run at either of these points in this
addendum.
