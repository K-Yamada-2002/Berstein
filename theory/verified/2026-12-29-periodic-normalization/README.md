# Exponential normalization and finite marginal laws for height sublevels

Independent analytical reconstruction, 2026-12-29 UTC.
Source proposal: owner PR #152, pinned
[d033d083c72163eeab462edecc7afaa7b6a92c3f](https://github.com/K-Yamada-2002/Berstein/tree/d033d083c72163eeab462edecc7afaa7b6a92c3f/research/2026-12-28-periods).
The proposed result is reconstructed unconditionally below,
with the already verified binary pressure input (copied unchanged for replay).
No source theorem from the later fixed-ceiling, absolute-continuity,
or tangent proposals is assumed. The previous verified binary
threshold pressure check is the only computational input to the
analysis. These statements concern sublevel pressures and their
equilibrium laws, not interval inclusion.

## Result

Fix an integer $A\ge4$ and let $X_t$ denote the two-sided
continued-fraction sublevel of Perron heights at most $t$,
$A\le t\le A+1$ (only digits $1,\ldots,A$ can occur).
Write $d(t)$ for the arm projection dimension. For an origin-specified
period word $w$, let $H(w)$ denote its maximal Perron height
and $\lambda(w)$ the negative log of its fractional-map derivative
magnitude at its periodic fixed point. Let $P_t(s)$ be the
actual word pressure for the weight $\ell_v^s$.

The following hold uniformly in the cap $t$, with positive constants
depending on the fixed alphabet. If a fixed finite-window observable
is inserted, the constants may also depend on its length.

* Uniform word and scale masses at $s_0=d(t)>11/20$ for the larger
  minimum-test language (where compatibility of minima across sites
  is **not** required), a uniform positive mass of words safe under
  all exteriors, and Hölder control of $d$: (F) and its proof
  in the foundation, including cross-boundary compatibility of alphabets.
* The pressure admits a bounded holomorphic continuation to a fixed
  disk about $s_0$. For every sufficiently small complex perturbation,
  $$
   e^{-n P_t(s)}\sum_{|w|=n,\ H(w)\le t} e^{-s\lambda(w)}
                    =1+O(e^{-cn}).
  $$
  This includes every integer length and every specified origin,
  even repetitions. The same holds with a small fixed-window
  observable perturbation and its corresponding analytic pressure:
  (O3), (P2).
* The unnormalized minimum-test weight on all length-$n$ words,
  projected to their first and reversed last $m$ digits, differs
  in total variation by $O(e^{-c(n-2m)})$ from
  $a_t\kappa_t^{(m)}\otimes\kappa_t^{(m)}$, where $1\le a_t\le C$
  and $\kappa_t$ is a probability law on infinite one-sided words,
  with $\kappa_t([v])\le C\ell_v^{s_0}$: (O5).
* The origin-specified periodic weight at $s_0$, projected to
  any $m$ consecutive digits, converges in total variation at
  rate $O(e^{-c(n-m)})$ to an invariant probability $\omega_t$
  on $X_t$. It is the unique equilibrium at that potential,
  obeys the uniform cylinder upper bound
  $\omega_t([v])\le C\ell_v^{s_0}$, and is exponentially
  absolutely regular: the total variation dependence of any two
  finite separated digit strings is $O(e^{-cg})$, uniformly in
  their lengths and gap $g$. Taking half-line limits gives
  the same bound: (P5), (M3).
* The positive quantity
  $B(t)=-P_t'(d(t))=\int2\log(a_0+[0;a_1,\ldots])\,d\omega_t$
  is Hölder in $t$. Equilibrium laws and pressure germs stay the
  same across a dimension plateau. When $\Delta=d(b)-d(a)>0$,
  the finite $m$-letter laws at the two caps differ by
  $O(\Delta(m+\log(e/\Delta)))$ in total variation, and
  the two $B$ values differ by $O(\Delta\log(e/\Delta))$:
  (P6), (P7) and the ensuing pressure-germ argument.
* Let $\nu$ be the Stieltjes measure of $d$, and
  $$
    P_n^*=\frac1n \sum_{|w|=n,\ A<H(w)\le A+1}
                e^{-d(H(w))\lambda(w)}\delta_{H(w)} .
  $$
  Then $\sup_{(a,b]\subset(A,A+1]}|P_n^*((a,b])-(B\nu)((a,b])|
  \le Ce^{-cn}$. This is an interval discrepancy for an
  atomic approximating measure, **not** a total variation
  approximation of $B\nu$: (P8).

The proof supplies all three analytical ingredients of the subsequent
proposal's periodic-normalization hypothesis: all-length open end
laws, finite periodic convergence with analytic normalization, and
uniform mixing. The stronger short-interval comparison of the
site distribution and dimension variation, the positivity test
for the support, absolute continuity, and the common tangent law
need separate arguments. No new interval, no true spectrum gap,
and no Lean formalization follows from this package.

## Proof structure

1. [Foundation](foundation.md): uniform dimension-weight sums for
   minimum-test words, prefix-tree loss, four-choice safe concatenation,
   and a block-product concentration estimate for a long adjacent arm
   that may span several independently weighted blocks.
2. [Open operators](operators.md): bounded two-block chain powers,
   factorized determinant contraction at two steps, rank-one spectral
   separation, exact cut expansion, summability of the corrections
   by a disjoint-cover argument, simple pole, and arbitrary end laws.
3. [Circular normalization and mixing](circular.md): cyclic expansion
   error with actual periodic heights (not an assumed equivalence
   of open and periodic tests), trace/log-determinant multiplicities,
   removal of the block-length restriction, stationarity, uniqueness,
   dependence on cap and separated observations.

The reconstruction makes explicit three points particularly relevant
to validity at all lengths: in a failure-event estimate the tested
long arm is not necessarily an admissible single block, so it is
first cut into fragments with bounded product distortion; the
disjoint-cover argument never expands every failing indicator, only
the summably small scale interactions; and the ordinary block
length is kept **fixed**, with the coprime length $b+1$ used only
to identify residue-class limits. There is no unproved uniform
spectral gap for a sequence of infinite-state transfer operators.

## Finite test receipts and their scope

In a separate checkout of the pinned proposal, the two original
finite tests replayed byte-for-byte:

* Original cut signs and trace factor, SHA-256
  `35b859ad7ffb700063c58d73f73057b1a6199e418e44fa470e75c59501b61c5a`.
* Previous independent binary pressure signs, SHA-256
  `6dd908bce3c16923cf7e417cb1c0e7b61b7f1842db8ed62382cf696c7da49c19`.

The independently written [algebra control](check_independent_algebra.py)
instead uses a rational invariant ternary exterior hull,
an unrelated observable counting the pattern 21, normalized
block weights and counting measure. It also checks four exact rational comparisons in the unsplit-tree bound.
It exhausts 3,360 finite
words over ordinary and mixed block layouts; 432 words
pass all adjacent tests yet fail the full test. It verifies
48,729 linear cut-factor identities, all 3,360 linear
reconstructions, 94,068 cyclic cut identities and all
3,348 applicable cyclic reconstructions, 4 cyclic
log-determinant coefficients, 16 single-distinguished
and 18 double-distinguished-block identities (with
nonempty arc remainders isolated). The two latter tests
check the actual boundary-variable multiplicities and
singleton multiplier convention independently of the
original cut test.

These finite controls test algebra and counting, **not**
the infinite-length estimates. The latter are justified by
the pressure, determinant, concentration, disjoint-cover,
and complex-pole arguments in the companion files.

All three replays are self-contained in this directory; the
two original scripts are byte-for-byte copies from the named
source commit (the binary check was previously verified on main).

    set -e -o pipefail
    sha256sum -c SHA256SUMS
    python3 -BS source-check-cuts.py | diff -u replayed-cuts.json -
    python3 -BS source-check-binary-pressure.py | diff -u replayed-binary-pressure.json -
    python3 -BS check_independent_algebra.py | diff -u independent-algebra.json -

From the repository root, replay the existing binary check:

    python3 -BS theory/verified/check-binary-pressure.py | diff -u theory/verified/binary-pressure.json -

To reproduce the original source cut receipt from an independently
obtained checkout at the pinned source commit, use:

    python3 -BS research/2026-12-28-periods/check_cuts.py | diff -u research/2026-12-28-periods/cuts.json -

No code of the upstream project was modified; no proof depends
on a finite fit of a numerical convergence rate.
