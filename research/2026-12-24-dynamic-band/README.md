# Dynamic inverse q-cut bands on the whole-language X36 graph

24 December 2026 JST. Same nine forbidden words of X, exact
branch-clock graph with 16 ordinary / 36 total states and 939
moves (post-contraction quotient). **No new spectral interval,
(H), endpoint, gap or complete actual band mask.**

## Uniform q slab, vertical bands and minimal q spans

For a fixed state pair/sign, a parent q slab [k,k+1] in lattice
coordinates and the full independent raw past-shape box, use
the physical projective chart's homogeneous affine child
forms (D,X,Y) at the four shape corners. When D>0 at q slab
endpoints and parent z-interval endpoints, positivity and
child rectangle inclusion follow throughout from the same
multi-affine interpolation as the prior polygon/shape proof.

A child rectangle is one contiguous q span of integer slabs
and a common vertical z interval of retained unit rows in
every slab of that span. The four child rectangle inequalities
pull back to affine inequalities in parent z at each q endpoint
and all four shape corners. Thus the parent z region covered
by a fixed donor into a fixed common child band is an interval.
The union of such intervals may cover an entire collection of
parent z cells at once, without proving each triangle separately.
An exact whole-band checker validates uniformity, all admitted
cells, every child rectangle's actual membership in the same
mask, positive denominator, strict physical monotonicity and
the complete union of intervals. Finite closure would then
give actual infinite tails by the preceding projective argument;
graph legality, physical root and transfer are still separate.
All reported actual checks here are local.

The older experimental band sweep chose four fixed vertical
segments before estimating the possible child q span across the
whole segment. This can unnecessarily require a rectangle
extending into adjacent q bins even when the parent height
varies within a segment. Instead solve the equations

    X(q_endpoint,z) - k D(q_endpoint,z) = 0

for each integer child q cut k and each shape corner at both
parent q endpoints. These are linear equations in z. Between
successive crossing values (and within the clipped chart),
the minimum and maximum touched q-bin indices across the whole
q slab and shape box are constant. Thus the search can choose
their minimal contiguous span for that height piece. At a
boundary the closed donor intervals may include the exact cut.
The floating candidate generator uses these crossings to
propose common child rectangles, not as trusted proof data.
The exact checker recomputes inverse affine inequalities for
the chosen rectangles over the entire parent q slab; it
ignores recorded floating interval endpoints and requires
exact union coverage. A larger q span cannot create a new
common horizontal child band that is absent from the minimum
span, but this does not exclude other child regions, shape
or q refinements, moves, or true realizability.

## Exact strict local comparison

Frozen X36 point-sampling candidate: 16 q slabs, 128 z cells,
q_min=.12, |z|_max=.94, 4,676,070 of 5,308,416 rectangular
cells retained by 60 **floating point-sampling** rounds.
Mask SHA256:
25a969209ae164d6ced816bf09ebc440c634770ff1680dbeb8be9932ff74c2f2.
This is not a rigorous elimination/closure result.

Compare the same actual all-2/all-2 state pair, negative sign
(g=1), q-bin 7 with 124 active parent z cells, entire independent
past-shape box, and same fixed candidate mask:

* The earlier **fixed four-segment** q-span rule: exactly
  exhaust 37 choices on each arm including identity, excluding
  both identities (1,368 legal ordered pairs, no ratio or
  move-menu filter), use exact positivity and q-chart clipping
  as in the previous fixed sweep, compute the minimum q span
  for the whole clipped segment, intersect all child z runs
  across the span, and pull them back. The resulting 2,542
  viable spans / 841 nonempty inverse intervals fail to cover
  all of parent z-cell 116. This rules out this specific
  fixed-segment finite sufficient test, not the existence of
  tails or a spectral gap.
* The dynamic q-cut search proposes 9 inverse intervals,
  covering **all 124** original cells, independently checked
  by exact rational inverse interval union. There is no change
  to parent geometry, mask, graph or shape box.

The negative comparison is replayable without the original
5 MB mask via dynamic-fixed-projection.json.xz (36 KB). It
stores bit-packed actual row bytes for all 7,954 q-slab lookups
made during the exact exhaustive test, together with source
and graph SHA256. The sparse replay refuses any unrecorded
query and requires every recorded row to be used. The positive
dynamic receipt uses a separately extracted 15-row, 4.7 KB
projection. The optional original mask argument to replay.sh
checks the pinned SHA and extracts both projections again
byte-identically. This binds the data to the real earlier mask;
the projection replay per se verifies the fixed projected
test, not the credibility of a source file one hasn't read.

For two other local parent q slabs (state pair all2/all2,
positive sign, q-bin 7 and 8), the ordinary fixed four-segment
band search produces an exact proof of 122+122=244 active
rectangles using only five inverse intervals per q slab
(total ten). The recorded 14 queried slab rows supply a
4.4 KB projection. This comparison shows potential proof
compression on those actual local rows, not a controlled
whole-table performance improvement.

## Reproduction

Run bash replay.sh (Python stdlib and xz). The fixed-rule
exhaustion and dynamic positive inverse union are exact;
deleting a queried row causes rejection. An optional pinned
path to x-post-narrow.frozen regenerates all three
projections. Both search sources are included: band_receipt.cpp
uses the fixed-segment q span rule; band_dynamic.cpp uses
critical inverse q cuts, with floating proposals. Compile
g++ -O3 -std=c++17. The independent whole-mask checker is
band_exact.py, with --local only for the isolated certificates
above. No complete actual band replay has been obtained.
