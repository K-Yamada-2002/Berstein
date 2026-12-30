# Common interiors, accumulation of their components, and boundary dimension

Independent review of Owner PR #152, fixed commit `c12a2e2f9bdf10278f04c9ea1fc1db5cec7fbeb1`. The finite checks are unchanged except for the import of the already verified identical `four.py`. The analytical upper-range proof is reconstructed using previously reviewed prerequisites rather than importing the unreviewed surrounding packages.

Let b=4.31155236042604834051084… be the exact [Window lower reach](../2026-12-29-window/README.md) already independently verified. On the open interval (b,4.528) we establish, locally (without artificial endpoints from restriction),

```
S = L' = closure(int L) = closure(int M),
int S = int L = int M = U,
M' = M''.
```

Here d is the Hausdorff dimension of one-arm sublevel projections and S is its nonlocal-constancy support. The proof does not claim that every point of L is in the interior in this range. A second result holds independently of b: every maximum in (4.4,5) of a finite word padded by infinite strings of 2 on both sides is an interior point of L∩M, even when attained at two sites. If the word is ternary, it is interior in L₃∩M₃.

## Accumulation and boundary

Use the two **left** gap endpoints in [Erazo–Matheus–Moreira, arXiv:2611.27731v1, Theorems 1.1 and 1.2, pp. 3–4](https://arxiv.org/pdf/2611.27731v1). Denote them
- ν = 4.5212920725004… (their equation (4));
- ν_F = 4.527829538… (left endpoint of the Freiman gap).

**Correction:** ν_F is not c_F=4.527829566…, which is the start of Hall's ray and the right endpoint of the Freiman gap. The latter has a genuine open gap directly to its left, so the proposed accumulation statement there would be false.

For each a∈{ν,ν_F} and any ε>0, a positive-Hausdorff-dimension subset of (a−ε,a) consists of points in both spectral boundaries, with infinitely many distinct nondegenerate common interval components and genuine open Markov gaps accumulating from **both** sides. At ν_F the dimension is at least 0.0456. Indeed restrict to a sufficiently small left neighborhood in the open range proved above. The boundary of U is S\U, a subset of both spectral boundaries. The remaining L-boundary points outside S\U are isolated points of L (since L'=S), hence countable. Apply the cited exterior theorem, removing this countable exceptional set and the single endpoint a. Remove also all endpoints of components of R\S, R\M and U, a countable set. Every remaining point has both U and R\M arbitrarily close on either side: if one were absent from a one-sided interval, the boundary point would be an endpoint of one of those open components, since S=closure U and U=int M. Alternating interval points and gap points in successively smaller one-sided neighborhoods gives infinitely many distinct bounded U components whose closures remain local. Each such closure is a genuine nondegenerate interval component of both closed spectra: extending the component by a positive length would create new interior points, contradicting maximality of the U interval. Countable deletions preserve the positive Hausdorff dimension lower bounds.

Moreover the union of the two spectral boundaries intersected with [b,∞) has upper box dimension strictly smaller than 1. This is a scale-dependent counting proof, not just a packing or Hausdorff bound; see [boundary.md](boundary.md). The source's proposed E11 endpoint is not used or certified by this review. Neither 4.1 nor the CP35 hypothesis (H) is settled.

## Files and checks

- [Projection lemma](projection.md): exact radius about the two all-2 arms, with arbitrary nonzero signed coefficients and uniform radius proportional to the smaller coefficient; a separate sign-control version.
- [Padded maxima](density.md): the noncentral height guard and the two-peak secant argument.
- [Upper-range reconstruction](upper.md): finite graph interpolation, forced fan dimension bounds, density of padded maxima, ordered exits and local derived-set identities.
- [Upper box dimension](boundary.md): scale-success construction and counting argument.

All four small finite receipts were reproduced byte-for-byte from fixed owner sources, and the second projection-side implementation passed 1,792 signed vertices. The original projective cover has already been independently re-run; executable and input file hashes match the verified main version exactly (no need to replay the expensive cover). Reproduce these additional tests from repo root:

```sh
set -eo pipefail
p=research/2026-12-30-interiors
for c in projection sides wide ordered; do
  python3 -BS "$p/$c.py" | diff -u "$p/$c.json" -
done
python3 -BS "$p/inspect_sides.py"
```

No new interval endpoint, no global M'=M'', and no Lean claim.
