# Real-width macro cover with adaptive parent boxes: an exact local comparison

2026-12-25 JST, pin Berstein main 688bf3a709898625e204203ef38fb0f0be33118f.
No new interval, endpoint, true gap, or closed actual table is claimed here.

The five-ban golden-guard language (1312,2131,1313,3131,1113111) is
the previously verified safe language from 2026-11-27-golden-guard.
Retain its full live future from the all-2 root using the previously
published branch-clock generator with memory 3, shape cap .02,
up to three ordinary block moves and at most eight digits
(mandatory first branch block retained). The graph has 44 states,
3,690 nonidentity edges, 45 reachable graph/raw-context pairs and
3,764 exact path checks; independently verified all word matrices,
tail hull and past-shape inclusions, absence of zero-digit cycles,
and shortest branch blocks for all 13 live raw suffix contexts.

Use rational outer tail hulls [a,b] and past shape r (NOT necessarily
exact tail extrema). Normalize P_r(t)=(t-a)(1+rb)/((b-a)(1+rt)).
The physical weight q is right hull width / total hull width,
not a coefficient of a bilinear projective form. For a move w with
child hull mapped to [l,h] in [a,b], its relative width is

 v(r) = (h-l)/(b-a) * (1+ra)/(1+rl) * (1+rb)/(1+rh).

On r in [r0,r1] the middle factor is decreasing, the last increasing.
Taking opposite endpoints in the factors gives explicit rational
lower/upper bounds v-,v+. In particular these are relative bounds;
their error shrinks with the child-cylinder scale. With both arm width
bounds and q in [q0,q1], child q'=q*v_R/((1-q)*v_L+q*v_R)
is enclosed by the monotone corner formulas. These bounds are independent
of the target height z. A donor rectangle uses the *intersection* of
allowed child's z-runs over all child q bins meeting this enclosed range.

For a child's normalized height interval [u,v], reflect it as
[1-v,1-u] when the left word reverses parity, and set the new
relative sign to old sign XOR both word parities. Each parent endpoint
is the weighted sum of the two linear interpolations between mapped
child-hull endpoints. On a given parent shape/q box this endpoint is
monotone in each past shape for fixed q, and affine in q. Thus the
max of the lower endpoint and min of the upper endpoint are found at
the eight corners. Their intervening interval is a sufficient donor
interval for **all** configurations in the box. Intersect across
subboxes and union across permitted donors. Any full nonempty closed
mask would imply infinitely growing cylinders (zero moves acyclic,
q bounded away from 0 and 1); no such mask was obtained.

For a strict local comparison, the unadapted rule uses the *whole*
declared shape intervals and whole q bin. The adaptive rule dyadically
partitions only a failed parent box and can select different donors
on children. Both use the identical fixed exploratory donor mask:
full-local-frozen.mask has q in [.1,.9], 16 q bins, 192 z cells,
full graph, 830,110 locally retained cells at the cap after 20 unadapted
rounds. It is an **unproved candidate**; donor paths outside a proved
closed core may fail. The SHA of the decompressed mask is
eb141d75b6555a7673da9e658c7844a0683c6e8bb3d6d0fa26b30c185794a99b.
A fixed-seed sample found eight strict-gain rows in the first 11
nonempty rows inspected (15 extra locally passing cells total floating).
The included proof certifies **one** extra entire z cell per row
exactly: 8 cells (8 separate conditional local results). On these
same parent cells, the independent Fraction checker exhausts every
legal macro word pair for the specific unsplit width-product rule,
with the exact minimum child-bin span and every child common z-run.
It computes an uncovered rational midpoint of a positive open interval
in each case (widths about 2.0e-5 to 3.57e-3 in normalized z).
It checks every recorded adaptive donor rectangle at its exact box
corners and every child-mask obligation, then the full union/intersection
tree and target coverage. No floating rounding or search prefilter used
in either exact part. This is not a necessary exclusion of arbitrary
cover constructions, sharper width bounds, or any classical spectrum.

Replay in this directory (Python 3.10+, xz):
    xz -dc full-local-frozen.mask.xz > /tmp/f5-width-local.mask
    python3 -B full_clock_language_audit.py bans.json full-m3.graph | cmp - full-language.audit.json
    python3 -B local_exact.py full-m3.graph /tmp/f5-width-local.mask full-local.proof | cmp - full-local.audit.jsonl
The exact replay took 49.239s wall (49.022 user) on the current cloud CPU.

Recreate floating candidates independently, only if desired:
    g++ -O3 -std=c++17 source/macro_width.cpp -o /tmp/mw
    /tmp/mw full-m3.graph 16 192 .10 20 /tmp/f5
    g++ -O3 -std=c++17 source/local_scan.cpp -o /tmp/ml
    /tmp/ml full-m3.graph /tmp/f5.mask 31 8 /tmp/local.proof
The first process was stopped at its actual 20-round cap (CPU 339.445s,
wall 5m40.090s), still nonempty but not closed. Search order/float
compiler may affect candidate details; only the stored exact replay
is the mathematical certificate. The adaptive full-mask checker
adapt_exact.py is supplied for future positive cases; no complete
actual adaptive claim presently made.
