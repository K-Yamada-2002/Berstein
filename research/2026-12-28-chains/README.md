# Two classifications of rare patterns at a 3

28 December 2026 JST, base `9feb55834de3149765c775e112723f1a3902e466`,
pinned upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`.
All minima in this note impose **word conditions**. The separations
between them do not assert any gap of the unconditioned spectra.
The argument includes all positive integer digits.

For a bilateral word let $h_i=a_i+[0;a_{i-1},\ldots]+[0;a_{i+1},\ldots]$
and $H=\sup_i h_i$. Put $F_d(s)=1/(d+s)$, composing in word order
from outermost to innermost, and use
$$
 f=F_{113},\qquad g=F_{13313113},\qquad
 z=[0;\overline{113}],\qquad p=[0;\overline{13313113}],
$$
$$
 c=[0;113,\overline{231113}],\qquad
 e=[0;13,\overline{3132}].
$$

**First classification.** Suppose the word contains $131$.

* The minimum of $H$ is $\sqrt{17}=4.1231056256176605\ldots$,
  only for the periodic word with period $311$, up to translation.
* Excluding that orbit, the next minimum is
  $A_2=4.124982045210416282960109\ldots$.
  It has precisely two centers of $131$ and is unique up to shift.
* More generally, require a maximal chain of $n$ centers of $131$
  at spacing three, with both ends finite. Then the minimum for
  **each** $n\ge1$ is
  $$
                A_n=3+c+f^{n-1}(c).
  $$
  A one-ended infinite chain has minimum
  $A_\infty=3+c+z=4.12501090618933660764\ldots$.
  The even subsequence increases to this limit and the odd one
  decreases to it. [Proof and minimizing words](low.md).

**Second classification.** Suppose the word contains $1313$ or $3131$.

* The minimum is $5\sqrt{629}/29=4.32411593240843189\ldots$,
  only for the periodic word with period $31331311$, up to shift.
* Excluding that orbit, the next minimum is
  $B_1=4.324137906377829448659064\ldots$, again unique up to shift.
* In the [precise chain convention](high.md), there are two
  oppositely oriented centers per pair and successive pairs repeat
  every eight places. Requiring a maximal chain of $n$ pairs gives
  minimum
  $$
               B_n=3+e+f(g^{n-1}(e)).
  $$
  The values strictly increase to the one-ended minimum
  $B_\infty=3+e+f(p)=4.32413821251341072837\ldots$.

In each finite case $A_n,B_n$ are also the smallest limsup values
for one-sided words with infinitely many occurrences of the
specified **maximal** chain. The least limsup with unbounded
finite chain lengths is the corresponding one-ended minimum.
[Splicing and level sets](consequences.md) also give
$$
 S=L'\ \text{on}\quad (4.082,A_2]\ \cup\ (4.217,B_1],
$$
where $S$ is the support of variation of the one-sided sublevel
dimension, as in [the component theorem](../2026-12-28-components/).
The [restriction on Hall proofs](../2026-12-28-presentation/pairs.md)
applies up to $B_1$ by the same classification.

## Checks and scope

```sh
set -eo pipefail
c=research/2026-12-28-chains
python3 -BS "$c/verify.py" | diff -u "$c/results.txt" -
python3 -BS theory/verified/2026-12-27-pressure-support/check_independent.py
```

[The script](verify.py) uses integer square roots and fractions to
check the finite word comparisons, matrices, noncentral bounds
and decimal truncations. Its first five rows for the chain lengths
are illustrations, not a truncation in the proof of the formula.
We use $J=[.263,.792]$ throughout as a strict enclosure of all
ternary fractional tails. It is invariant with disjoint digit
images. For either upper threshold used in the proofs, a digit
5 or larger is impossible and even a 4 gives at least $4+2/5$
once digits are bounded by 4.

The ordinary inclusions on the right remain available. The
corresponding question at the low end is whether the levels of
the two restricted minima $\sqrt{17}$ and $A_2$ can also be
attained by words avoiding $131$ altogether. The principal
construction for $A_2$ above still uses the marked chain.
In particular, isolation under the condition $131$ does not
settle ordinary isolation at $\sqrt{17}$.
