# H2 2027-01-02 afternoon: exact rational root identity and local conditional covers

**Scope.** Continuation of draft #195, pinned prior head
`5e11494d6125b3a3438458be41c2526ecab59329`. The frozen stage7 residual
is 531 flags, unchanged; the established connected interval remains
[4.311350055452570359, 4.52] in L∩M. Nothing here closes a full first
failure box or a global flag, except where explicitly called a
conditional *subbox* of a single first failure box. No classical spectral
gap, interval, endpoint, or Lean claim follows.

## Rational rooted history theorem

Let the literal source shapes be s in (0,1), and for a nonzero digit d
use f_d(r)=1/(d+r). For H2 the two seeds are 8/13 and 10/13,
whose canonical finite continued-fraction digits after zero are
(1,1,1,1,2) and (1,3,3). Both end with a digit at least 2.
For any finite word d_1…d_k in {1,2,3}, the new rational reverse shape
f_{d_k}∘…∘f_{d_1}(s) has canonical finite CF

    [0; d_k, …, d_1, seed_digits].

Indeed, prepend d at each step; the final seed digit stays at least 2,
so no terminal-1 ambiguity is introduced. Equivalently every physical
shape remains strictly between 0 and 1, and an inverse step cannot
meet 1/d because then its predecessor would have to be 0 or 1
(the two possible endpoint decompositions). Otherwise the inverse digit
is uniquely floor(1/r) and the reduced denominator decreases at each
inverse Euclidean step. The two seed suffixes are incomparable, so
the rational source shape uniquely identifies its root label and
finite nonzero digit word, if any. Forward replay of this word through
the actual monitor determines the exact activated vertex and parity.
Failure of a seed suffix or monitor path excludes that physical shape.

For a general family of seed fractions, enumerate all matching canonical
suffixes; uniqueness follows only for a suffix antichain. If additional
zero-menu edges change chart state but not the shape, the nonzero digit
word is still uniquely determined for each matching seed. Possible
labelled endpoint states are obtained by epsilon closure before, between,
and after the fixed digit sequence. Zero-menu edges do not change the
parity of nonzero digits, but an application with extra orientation
changes must carry that orientation state explicitly. The H2 literal
monitor here uses ordinary nonzero digit edges, and terminal menu
restrictions are checked separately.

Two independent implementations used Euclidean inverse recovery
(`rooted-rational.py`) versus canonical suffix recognition and direct
matrix multiplication (`audit-rooted-rational.py`). They agree on all
898 source arms from the prior 449 exact physical witnesses and all
3,043 reduced rationals with denominator at most 100 (30 positive).

## New exact finite conditional exclusions

For actual reduced shape p/q the physical tail-cylinder width over
extrema m,h is

    (h-m)/((q+p m)(q+p h))
      = q^-2 [h/(1+r h)-m/(1+r m)], r=p/q.

The expression follows directly by subtracting the two fractional-linear
endpoint values with absolute determinant 1. With one arm fixed to a
rational singleton and source width ratio in a positive interval, exact
corner bounds of the normalized factors give a finite square interval
for the opposite denominator. Enumerate every reduced numerator in the
entire logged opposite shape box at each such denominator, and reject
those whose ratio enclosure misses the logged ratio interval. If all
remaining candidates fail both canonical seed suffixes, the singleton
source shape cannot occur in that two-arm parameter box.

A full matched census of every singleton occurrence in the old
depth-10 contextual exterior supports examined 812 occurrences.
794 are already impossible from denominator/ratio conditions on the
entire original opposite box. **18** are not excluded by those
conditions alone, but all of the remaining rational candidates fail the
root suffix test. These 18 occurrences (17 distinct logged first boxes,
four distinct source shapes and six opposite shapes) are thus excluded
without requiring the finer disconnected opposite support. The independent
direct-corner and suffix implementation reproduces the census
byte-for-byte, SHA256
`42695ebade2fb4fa598400cc1cfb3b42e607aa048974ee5cb8831f265a759601`.
The per-label singleton census gives identical occurrence counts.

Most of the 18 were already removable via the prior more refined
disconnected support test. The separate comparison on the finer labelled
component census adds exactly **two** component exclusions beyond
the corresponding earlier denominator/support-only test:

* Logged first box 58: left shape 327/1102 (root 1, legal word 22123,
  vertex 30). The entire opposite shape and width-ratio box forces
  denominator 1335 and sole compatible numerator 842. Canonical CF
  digits of 842/1335 are (1,1,1,2,2,2,1,3,2,2), neither seed suffix.
* Logged first box 447: left shape 493/1861 (root 1, word 32313,
  vertex 33). The entire opposite box forces denominator 9051 and
  numerator 2543. CF digits of 2543/9051 are (3,1,1,3,1,2,1,1,1,2,10),
  again neither seed suffix.

All 18 broad tests are supplied in a **standalone** package with the
pinned chart and frozen stage7 source logs/active lists. No large rank
tables or prior proof builders are needed for this local theorem:

    cd standalone
    python -BS verify.py | diff -u receipt.json -

The two original examples can separately be replayed with
`verify-two.py` and `receipt-two.json`. All six raw input hashes are
checked, the 531 deferred records are rebound to the exact active list,
the fixed source shapes have their actual root word reconstructed,
and the full opposite-box bounds and all rational candidates are
independently regenerated. These are exclusions of specified physical
source-shape singletons in logged first boxes, not exclusion of entire
first boxes or values from M.

## Root-and-parity exterior support receipts

The backward shape enclosure is now indexed by literal entrance and
digit parity. Along each admissible incoming edge invert f_d, and retain
exact finite seed hits of the requested label/parity. At the depth cutoff
use the full [0,1] ancestor interval only for labels/parities reachable
from that seed in a forward finite graph. There are two roots and their
canonical relative signs require opposite root labels and parity XOR
equal to the source sign. The independent direct-matrix enumerator,
with a synchronous labelled graph fixed point, checks 154 contextual
vertex records and 16,406 label-specific interval components. The unions
are byte-equivalent to the old 61 contextual support lists with 4,158
components, and the literal old-hand/core trigger binding of all 488
first-box records is independently checked.

Labelled census totals 5,300 context/root/parity combinations: 2,956
empty (all four labels empty together in 739 contexts), eight old
preimage exclusions, 2,336 unresolved combinations. No complete
first box is excluded. The emptiness is not an incremental improvement
attributable to joint labels, since they are empty together. At depth
10 the two new singleton component eliminations described above are
the only incremental component count difference of the rooted-rational
classifier in that finer labelled census. Exact independent replay
matches all records.

## Local donor atlas and adaptive covers

A new direct atlas searches all heights in a logged target interval at
the actual fixed physical source parameters, not just a single central
sample. It uses exact rank-valid donor strips and conservative geometry
pruning; both arm orders are explored when widths are near balance.
The original bounded depth-16 experiment for eight selected actual
physical witnesses produces one complete *fixed-parameter* height
cover (index 504); seven partial. A separate raw-rank, exact
matrix-corner audit verifies the bands using 91 cited raw rank rows.

Independent replays also check:
- five first-box adaptive shape/ratio and old-receiver clipping
  controls (495 accepted donor-band incidences, no whole first box);
- two dynamic direct searches over labelled support (540 accepted
  donor-band incidences, no whole first box);
- two dynamic component-gap partition pilots (1,412 accepted
  donor-band incidences, no whole first box).

These counts include repeated independent proof incidences in different
parameter/context cases. Empty portions are verified; unresolved
branches are explicitly retained. The broader conditional cover remains
the difficult task. The new adaptive controls do not promote the
previously fixed global residual.

## Cold exact regeneration

The original flag computation was resumed and then accelerated by an
independent C++ port of its exact integer cell projection. For
S=Q*x+v*y, U=2^80, Q=2^40, write S=aU+b; splitting D*S/U as
D*a+floor(D*b/U) with remainder avoids the potential 128-bit overflow.
The very large width-allowance comparisons are instead performed against
the exact integer ceiling threshold, avoiding overflow of v*Q (some
allowance values require 104 bits). The new C++ output matches the
536,166-line Python-generated prefix byte-for-byte and the already
published full SHA256 of all 1,167,207 flags:
`619d062bed0dd67afcd772c7a911b57e7cf24133174dafb7d9e63757ff0cd967`.
The regenerated sorted pair plan matches
`3692d43c11ea4afdbe0fea172f4d7801ee187494c55a8e3b125958336da70787`.
All previous chart/rank/active/input hashes are checked. The C++ method
has not changed a single flag or alarm.

## Reproduction

This archive's `pair31/` subtree overlays the January 1 evening
#195 workspace. Restore its exact prior public split overlay and the four
raw rank inputs pinned in its inputs.sha256 first. Place all new scripts
and `jan2-output/` into that workspace. The standalone subtree requires
only Python 3 and its own source files.

    python export-flag-inputs.py
    g++ -O3 -std=c++17 regenerate-flags-fast.cpp -o regenerate-flags-fast
    ./regenerate-flags-fast
    sha256sum new-flags-fast.txt
    cp new-flags-fast.txt new-flags.txt
    bash regenerate-plan.sh
    sha256sum -c ../inputs.sha256
    python rank-query.py

    python -BS test-rooted-rational.py
    python -BS labelled-support.py 10 >jan2-output/labelled-support10.rebuilt.json
    python -BS audit-labelled-support.py jan2-output/labelled-support10.rebuilt.json
    python -BS audit-context-binding-from-labels.py
    python -BS labelled-rational-census.py jan2-output/labelled-support10.json > /tmp/h2-rational-producer.json
    python -BS audit-labelled-rational-census.py jan2-output/labelled-support10.json > /tmp/h2-rational-audit.json
    cmp /tmp/h2-rational-producer.json /tmp/h2-rational-audit.json
    python -BS two-extra-exclusions.py
    python -BS audit-two-extra.py
    python -BS broad-singleton-census.py > /tmp/h2-broad-singletons.json
    python -BS audit-broad-singleton-census.py > /tmp/h2-broad-singletons-audit.json
    cmp /tmp/h2-broad-singletons.json /tmp/h2-broad-singletons-audit.json
    python -BS audit-direct-atlas.py jan2-output/direct-atlas.json
    python -BS audit-adaptive-direct.py jan2-output/adaptive-d4.json jan2-output/adaptive-d3.json
    python -BS audit-adaptive-labelled.py jan2-output/search-control-d2.json
    python -BS audit-adaptive-components.py jan2-output/components-control-d3.json

Independently replayed positive receipt files accompany the code.
Search enumeration and interrupted moving-chain attempts are not claims.
The proof of the next whole first box and global closure is still open.

### Positive conditional neighborhood at index 504

The complete fixed physical parameter atlas was enlarged to a genuine
nondegenerate rational parameter rectangle. Start with the independently
verified actual finite rooted witness for logged first box 504 (literal
activated contexts 33 and 13 with no remaining core suffix). Enlarge
each coordinate by 2^-k times the corresponding full logged box width,
clipping to that logged box. For the ratio coordinate enlarge the exact
outward physical ratio enclosure, not a selected midpoint. Scale k=9
passed and k=8 failed in the tested direct atlas; the dynamic direct
search control also did not close k=8.

The exact rectangle is preserved in
`pair31/jan2-output/point-neighborhood-refined.json`, along with the
root witness, complete raw-rank proof and scale controls. It has widths
22536755/281474976710656 (left shape),
19972273/281474976710656 (right shape), and
15954066549685375696676182376009737198768174503841522331919014014418206504803706525866938813/426293923782414778384886909350828494443138228763409949992968571068361304963239900041552504161304576
(ratio, see exact receipt for authoritative fraction).
Approximate widths 8.01e-8, 7.10e-8, 3.74e-8 respectively.
For every real parameter triple in this entire closed rectangle and the
specified literal context, each of fifteen donor bands carries a fixed
inward interval. The union of the fifteen fixed intervals covers the
**entire original logged normalized target**, approximately
[0.7447581395377763, 0.7447647356257877]. This is stronger than
a pointwise collection with independently moving endpoints. The
independent raw-rank and direct matrix-corner checker accepts all fifteen
bands, across fifteen raw rank rows for the two point/positive-box
checks combined. It verifies the exact same parameter rectangle for
all donor bands, all touched receiver ratio bins, literal activated
monitor restrictions, and positive integer mass gain. The separately
replayed physical witness merely establishes that the neighborhood
contains an actual finite rooted parameter; it is not used to assert
all other parameter triples are realizable. The complete original
first box and all other contexts remain unresolved.

    python -BS audit-stage7-physical.py jan2-output/physical504.json
    python -BS audit-point-neighborhood.py jan2-output/point-neighborhood-refined.json

The exact parameter/target rationals and independent raw rank receipt
are authoritative. The all-arm-order bounded candidate search on
index 385 hit the 10,000 node cap without a donor, an exploratory
negative control only (not a refutation of that construction).
