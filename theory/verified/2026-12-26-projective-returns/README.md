# Independently reviewed projective interpolation and return criteria

2026-12-26. These are deliberately limited excerpts of the analytical
Codex stack, not acceptance of the full stack.

* [Finite projective interpolation](projective-interpolation.md):
  for prescribed open intervals of radius at most epsilon at finitely
  many ordered anchors, existence of an increasing projectivity is
  equivalent to the order test and two alternating four-point
  cross-ratio tests. The near-identity coefficient bound is explicit.
  [Independent proof audit](alternation-audit.md).
* [Return with suffix rewrites](return-with-rewrites.md):
  a sufficient conditional criterion for (H) in a strongly connected
  continued-fraction graph. The two words may shorten as well as grow.
  Starting near the sum minimum protects their lengths, and a
  nonrepeating trajectory forces both widths to zero. The existence
  of the required returning region remains open.
  [Independent proof audit](ends-audit.md).
* [Independent Farey sweep](farey-independent.py), with
  [exact output](farey-independent.json), reproduces three limited
  exclusion boxes from [PR #128's Farey proof](https://github.com/K-Yamada-2002/Berstein/blob/8f4865ca1daf1aeb0302693bf89db178802412c1/research/2026-12-25-revisable/farey/README.md).
  It enumerates denominators up to 19, 217 and 18 and tests
  1,444, 933,156 and 1,518 interval pairs respectively, using rational
  interval arithmetic, not the original recursive pruning order.
  The excluded boxes concern necessary one-sided constraints;
  they are neither global spectral gaps nor proofs of density.

The projective interpolation theorem also gives an elementary standalone
compact-set criterion: a nonempty compact subset X of [0,1] has
increasing projectivities arbitrarily close to the identity that move
X off itself if and only if, for each epsilon=10^-m (m>=3), the following
finite witness exists. Choose finitely many internal gaps to divide X
into nonempty ordered chunks; assign distinct ordered complementary
gaps of X to those chunks. At the endpoints of each chunk and at the
three anchor points require a displacement of magnitude < epsilon;
at the lower/upper endpoint require the image to be above/below the
respective endpoint of its assigned complementary gap. Combine constraints
if a point is repeated. The resulting intervals must be nonempty and
pass the three finite interpolation tests. For the forward direction,
compactness and disjointness give strictly positive distance from X,
so only finitely many gaps are met; pull these gaps back to the chunks.
For the backward direction use the coefficient bound and monotonicity
of the interpolant. This equivalence does not assert the additional
equivalence to (H) proposed in the original draft.

Replay the independent Farey check with standard-library Python:

    python3 -BS theory/verified/2026-12-26-projective-returns/farey-independent.py | diff -u theory/verified/2026-12-26-projective-returns/farey-independent.json -

The broader density, pressure, window, synchronization and derivative
claims remain under review. The interval registry and Lean verification
scope are unchanged.
