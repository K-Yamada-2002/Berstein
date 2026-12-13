# A zero-error obstruction with movable knots

**Result.** On the [same three-ban graph](README.md#1-what-a-state-asserts)
there is no nonempty closed family for the rules below.
The test uses all 14,783 proposed moves, including moves unused in
the positive-error proof. There is no precision index or gain test here.

## Allowed variation

Use the shape boxes printed in the audited graph, the derivative
enclosures and the original 310 log bins with reciprocal symmetry.
An adopted bit is required to work on its entire box. For each side
of each of the 65 knots, allow any fraction in

$$
 [f_i(m)-1/1024,\ f_i(m)+1/1024]\cap[0,1],
 \qquad f_i(m)=(16m+(2p_i-1)\min(m,64-m))/1024 .
$$

Choices may depend on the side states, bin, shapes and ratio. The
test even allows different choices at the same knot in adjacent
bands. Each band joins its prescribed consecutive indices. The
unperturbed distances between successive indices on either side
are at least $15/1024$, so the uncertainty intervals are disjoint.

Allow arbitrary subdivisions of the parent ratio for choosing chains.
At each parameter, different moves may serve different target points.
A move must still pass the [original derivative test](../2026-12-12-period12/near/sieve.md#why-a-finite-set-of-samples-suffices-for-an-obstruction).
For a point covered by this move, each required child bin must support
it in the projected child bands. **The supporting atom may differ
between bins.** This condition includes the old common-run rule.
It retains the requirement to justify a move across the entire
prescribed child ratio enclosure, including when the actual ratio
would be known more precisely at that parent parameter.

This does not address a representation that adopts only parts of a
ratio bin, tracks a joint constraint between shapes and ratio, avoids
the fixed derivative test, uses unrelated band endpoints or combines
different moves conditionally on the true child ratio. In particular,
it is not a gap in either spectrum.

## Why the extra mask is necessary

At a sampled parent parameter, take the mandatory range of child
bins as in the earlier sieve. For each move, the projected position
of each child knot lies in an interval $[l_m,u_m]$ obtained by applying
the two extreme fractions to each side of the extension. The order
of the knots is fixed. For the exact extremes $u_m<l_{m+1}$
since each side has positive width. The possible contribution of bit
$m$ lies inside $[l_m,u_{m+1}]$.

Between two knot ranges a point needs bit $m$ in **every** required
child bin. Inside the range of knot $m$ the supporting bit can be
either $m-1$ or $m$ in each bin. For bin masks $M_k$, the test uses

$$
  I=\bigwedge_k M_k,\qquad
  E=\bigwedge_k\left(M_k\mathbin{\mathrm{OR}}(M_k\ll1)\right).
$$

Project every consecutive run of $I$ with its outer endpoints, then
add the outer interval of every remaining bit of $E$. Discard the
bits of $E$ already supplied by runs of $I$. Index 64 needs bit 63
in all the masks and hence no extra storage. Only 64-bit operations
are needed. For example, if one child bin has only bit 20 and
another has only bit 21, their common mask is empty but the entire
uncertainty interval of knot 21 is still credited.

For the parent use the inner interval from $u_m$ to $l_{m+1}$.
It belongs to **every** allowed realization of the band.
The code rounds child intervals outward and parent test intervals
inward. It freely credits outer intervals of missing parent bits,
which can only help a row survive. All tests are necessary even if
different allowed functions are chosen at every step. Starting with
all bits, no deletion can remove a member of a closed family.
The procedure may change the tested parameter from sweep to sweep.

## Run

The [sieve patch](flex.patch) applies to the [original sieve](../2026-12-12-period12/near/sieve.cpp).
The sample phases in eighths are `0,8,4,2,6,1,7,3,5` and the lower two
bits of the zero-based sweep index select shape endpoints.

| Sweep | Stored bits still possible |
|---:|---:|
| 0 | 6,705,920 |
| 25 | 3,836,514 |
| 32 | 2,558,798 |
| 36 | 70,353 |
| 37 | 1,234 |
| 38 | 0 |

[All counts](verification.json) · [Reproduction](README.md#reproduction).
An earlier test with identical supporting indices across the child
bins retained only 272 bits at sweep 37. Omitting the edge mask in
the more flexible test would unjustifiably exclude some possibilities.
The earlier [double-grid exclusion](https://github.com/K-Yamada-2002/Berstein/blob/4e8c3c8670bff0059f8535a73fd733d95318125e/research/2026-12-13-double-grid/README.md)
uses 128 equal atoms and a different ratio grid. It does not by
itself cover this class of moving bands.
