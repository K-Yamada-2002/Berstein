# Boundary fibers for three forbidden factors

28 December 2026 UTC. Proposed computer-assisted theorem. Base
`0b173fbd5e2230812c1979d9b09335004c1eab74`, pinned upstream
`3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` unchanged.

Let $K_i,K_j$ be any two sets of continued-fraction tails on
$\{1,2,3\}$ avoiding `1313,3131,21312`, from the given suffix states.
Let $f$ be $C^1$ on $[.24,.82]^2$ with both partial derivatives
nonzero everywhere.

**Theorem.** For $K=K_i\times K_j$, each boundary level of $f(K)$
satisfies
$$
  \dim_A(f^{-1}(t)\cap K)\le .2199999 .
$$
The same is true at levels removable by arbitrarily small perturbations
of the function in supremum norm plus Lipschitz seminorm. For each
such $t$ and every ball $D$ of radius $R$,
$$
 N_r\{p\in K\cap D:|f(p)-t|\le r\}
                \le C(R/r)^{.2199999},\qquad 0<r\le R\le1 .
$$
There is a local version with a quantitative alternative, uniform
even for small $C^{1+\gamma}$ perturbations of the digit maps.
Here $C$ is independent of $t,r,R,D$. This is an Assouad dimension
bound, so it also bounds both box dimensions, packing and Hausdorff
dimension. The set of pairs over **all** the removable levels has
Assouad dimension at most $1.2199999$.

* [Finite simultaneous cut](finite.md). Instead of testing a
  separate inequality for each possible one-digit contact, carry
  the requirements for all live children as restrictions on the
  same parent equation. Use a bounded potential on pairs of
  states and signs. The two exact traversals give 366,347 cases,
  maximum 53 expansions and maximum terminal cost $.999990903961$.
* [Infinite iteration and the local alternative](tubes.md).
  On a sufficiently small rectangle, a counterexample would give
  a simultaneous tree of exact contacts avoiding the previous
  [strict cover](../2026-12-28-projective/cover.md). Use the
  strict cut to iterate without accumulating linearization errors.
* [Every marked word at 4.1 and 4.3](applications.md).
  One may fix any $N$ initial digits on each arm of any such
  equality word and vary the central height in both directions by
  $c Q_N^{-4}$, keeping the first $N$ competitors on either side
  below the sharp secondary bound of the equality family.
  The remote ceiling is $6\sqrt{1495}/53>4.37$. This does not
  prove interiority in the spectra.
* [Criterion for (H)](criterion.md). In a strongly connected
  digit graph with 1 and 2 self-loops, a uniform exponent drop
  below the arm dimension for tubes of **disjoint projective
  images** is equivalent to the common interval condition.
  A proof of this drop for the lower nine-word background remains
  open. The numerical bound above uses the three-word system.

## Replay

Run from the repository root in Python 3.12 with the standard library.

```sh
set -eo pipefail
r=research/2026-12-28-projective
d=research/2026-12-28-boundary-fibers
python3 -BS "$r/replay.py"
python3 -BS "$r/planes.py"
python3 -BS "$d/check.py" | diff -u "$d/result.json" -
python3 -BS "$d/audit.py"
python3 -BS "$d/height.py"
```

[Experiments and verification](experiments.md). The finite geometry
and recurrence use exact arithmetic. The proofs of the estimates
and the two applications are mathematical arguments with the stated
computational inputs.
