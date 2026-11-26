# A ternary interval below √20 from elementary successor bands

## Claim and scope

We prove [4.47197, 4.47214] ⊂ L₃∩M₃.
The upper endpoint overlaps the earlier interval starting at √20.
The left endpoint is an inward rational bound, not a claimed
endpoint of the full component. The independent replay verified all 7,890,579 adopted rows
across 1,156 geometries. This is a computer-assisted
analytic proof, not a Lean formalization.

## Finite tail language and all-position control

The tails use 1, 2, 3 and avoid 313 and 12131213121. The
concrete roots have central 3, outward right prefix 12211, and
outward left prefix one of 13331, 13322, 13321, 133211. The
language condition applies to the arms; the whole fixed
marked core can be exceptional. The raw continued-fraction
branch-and-bound test bounds every noncentral height at
4.47197 for all four fixed roots. It separately checks a
legal background (including windows that straddle a 3)
and all near-core 3s. At far positions the radius-sixteen
window lies inside a legal arm. At near positions expand only
the legal continuations, including the actual opposite fixed
arm. Lower digits are bounded by 3.6. Independently, the
ternary bulk bound for these two bans is strictly below this
floor; see the verified [palindrome cap](../2026-11-26-palindrome-caps/).

## A closed cover with elementary types

Rebuild the 34-side DFA over the actual tail language, with
exact tail extrema, continuant shape bounds, derivative
normalizing anchors and alias tags, following the general descent
in [the pinned proof](../../upstream/Markov_interior/old/PROOF.md).
The new table uses the 32 elementary normalized interval types
[i/32,(i+1)/32]. It also allows 1,547 non-spine extension pairs
of lengths at least two, with total length at most seven, and
with denominator continuants within a factor 3/2. This is only
a search condition for offering extensions: correctness still
requires legality, uniform endpoint comparisons and appropriate
destination rows. Every offered move appends at least one digit.

For a chosen pair of legal extensions, the actual derivative
ratio belongs to at least one bin of the independently enclosed
child span. At each bin take the union of its adopted types and
then intersect these unions over the entire span. Each interval
obtained is a genuine donor at any actual child ratio: use some
adopted type of that bin containing the normalized value. A shared
endpoint poses no ambiguity, as bands are closed. It is not
necessary that a *single* type label work in all bins. The
checker tests connected covers of the entire parent type with
exact outward endpoint comparisons in the full parameter box.
Neither a candidate search success flag nor a heuristic cache
is a verification premise.

The semantic checker re-enumerates the reachable DFA, checks
every permitted move and exact envelope, and binds all endpoint
aliases and analytic derivative scaling. The independent
fixed-mask verifier uses the pinned C++ endpoint-transport and
spanning-forest argument, direct absolute bounds on each
mapped ratio, and linear intersection of per-bin elementary
coverage. It does not use the discovery algorithm's relative
offsets, witness cache, or point order. An alternative slower
checker uses integer interval sweeps for the same finite
condition. No row is pruned during verification.

## Physical roots, infinite descent, and Lagrange membership

Seven bands from the four concrete roots have certified inward
rational endpoints. The distinct Node check binds each root to
its actual parity, suffix state, continuant shape and derivative
ratio, tests the actual Boolean byte and proves strict
consecutive overlap. Their union contains [4.47197,4.47214].
The endpoint at 4.47214 is strictly above √20 and overlaps the
previous rational registry entry.

Choose a child interval containing a fixed target at every
step. The prefixes increase by at least one digit in total.
Derivative ratios remain in a fixed compact subset of (0,∞),
which forces the two continuant denominators to remain
comparable. Both arms therefore grow without bound. The cylinder
diameters tend to zero, and the limiting legal tails have the
target marked height. The all-position bound above makes it
the Markov height. The background bound is strictly below
the minimum target; longer and longer copies with tails
truncated and separated by 2s give the same Lagrange value.
Neither prohibited word starts or ends with 2 or contains
22, so no new forbidden word crosses a separator with at least
two 2s. The fixed exceptional core is reproduced, and away
from it copied comparisons use uniform continued-fraction
contraction. Together with full closure and the independent root checks, this
proves both inclusions. See [verification.json](verification.json).

## Reproduction

    bash research/2026-11-26-atomic-floor/verify.sh
    bash research/2026-11-26-atomic-floor/verify.sh --sweep

The latter uses slower direct interval sweeps instead of
elementary-mask intersections. Work stays in a temporary
directory. Regeneration and certificate identities are locked
by SHA-256. The unchanged upstream commit is
3d149dc34f94e67fee0bd2a9a51642a9ba8fd537.
