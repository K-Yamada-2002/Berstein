# Local dimension and narrow controls, not extra interval certificates

## Two-sided full-dimension subsets around exact points

Take any of the 11 recorded exact guarded rational points. Independently
check the ordinary rival sites within radius 25 in each periodic arm,
then, far out on that arm, truncate at a chosen phase and follow it by
52 twos and an arbitrary binary tail. `pad_dimension.py` checks the
periodic-to-pad seams and compares the new residual hull with the
original periodic tail by exact fractions. Choose an even number of
whole periods before the final fixed phase, so the parity of the prefix
is fixed. For all 11 recorded points, both arms separately have both
signs available; use matching signs to put the entire product to one
side of the exact center. The rational check and data are in
`dimension-controls.ndjson`. If the chosen phases are repeated ever
farther out, the central heights tend to the point, strictly above
every rival site for sufficiently distant joins. Every site near the
binary tail itself has digit at most two. For the Lagrange construction,
copies of larger marked blocks can be separated far inside these
binary tails by twos. No new competing 3 is introduced.

For any two prefixes surviving this argument, the marked heights have
the form 3+F_p(K)+F_q(K), for the Gauss–Cantor set K of infinite binary
continued fractions. K has Hausdorff dimension strictly larger than
1/2 without any numerical dimension input: the minimum derivative
of an inverse branch F_w on [1/3,3/4] is
`1/(d+3c/4)^2`. Over the four binary blocks of length two, the sum
of the square roots of these lower derivatives is exactly
`4/11 + 4/15 + 2/9 + 2/13 = 6476/6435 > 1`.
The uniformly contracting inverse branches have disjoint cylinders,
so the standard lower pressure bound gives HD(K)>1/2.
The Möbius images are smoothly conjugate regular Cantor sets and retain
the non-essential affineness of the Gauss complete shift. By Moreira's
regular Cantor sum theorem, each of these subsets has dimension one
([primary paper, pp. 150–151](https://annals.math.princeton.edu/wp-content/uploads/annals-v188-n1-p03-p.pdf#page=6)).
In particular, for each certified rational point the intersections
with arbitrarily small left and right open neighborhoods both have
dimension one in L and M. This excludes an open complementary interval
abutting these **particular values**, not nearby smaller gaps or
empty interior. No literature priority claim.

## Two useful falsifying controls

- `binary_gap_endpoints.py 4.359` uses exact arithmetic in Q(√3)
  and 27 prefix nodes to determine the maximal open gap **of the
  one-marked-3, binary-arm product** through 4.359. Its endpoints are
  137/26 − 41√3/78 and 14119/3266 + 209√3/9798. The endpoint
  periods and prefixes are in `binary-gap-endpoints.json`. The
  independent elementary rational-box check excludes
  [4.3589,4.3591] in that product in 43 nodes. The ternary lasso
  449/103 lies strictly inside this relative gap and has an
  independently checked all-position and seam guard. Thus it is
  not a gap of either classical spectrum.
- `43086/10559` is inside the already known #45 true gap. Use
  `necessary_adaptive.py 43086/10559 12 out.txt` to get the 99
  necessary banned words; each word fixes a local height larger than
  the proposed rational at some position. On the unrestricted
  empty/empty marked ternary product including cross-mark checking,
  the exact rational search exhausts in 943 states. A distinct
  balanced-prefix checker audits the bans at the upper endpoint and
  excludes the whole [43086/10559 − 2e−9, 43086/10559 + 2e−9] in
  257 prefix visits, using 97 independently revalidated bans.
  This is independent of the previous #45 pipeline and does not
  discover any new classical gap.

At the comparatively expensive 4.10000083 targets the necessary
prefix exclusion did not close. In fact, the guarded binary-product
search finds explicit full-dimensional subsets **inside** each of the
four tiny windows around 4.10000080, .83, .90 and 4.10000110 (radius
3e−9). The `outer` fields enclose these subsets; the program does
not assert that the outer intervals are contained. The listed fixed
prefixes plus 52 twos have concrete, strict all-position rival
bounds independent of any necessary-language seed. One-sided
Lagrange realization works as above. The particular windows thus
cannot be entirely absent, while still allowing smaller holes.

## Replay
`python3 pad_dimension.py exact-points.ndjson` gives every phase pair.
Use `python3 binary_gap_endpoints.py 4.359` and run the lasso/point
auditors on `short-ternary-in-binary-gap.json` for the relative contrast.
For #45, the range fractions are listed under `independent-known45.ndjson`;
use `cold_gap_interval.py LOWER UPPER adaptive-known45-deeper.txt`.
For the four independent positive products, the exact endpoints,
prefixes and rival bounds are in `scan41-positive.ndjson`.
