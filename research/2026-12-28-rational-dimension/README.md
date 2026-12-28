# At rational heights the marked fiber has a single dimension

28 December 2026 UTC. Base `d033d083c72163eeab462edecc7afaa7b6a92c3f`.
This is a scoped analytical theorem audited from the owner draft. It uses the
[finite rational equation graph](../2026-12-25-general-rational-fiber/README.md).
There is no hypothesis of a finite presentation of the sublevel.

## Theorem

For a two-sided positive digit word let
$$
 x=[0;a_{-1},a_{-2},\ldots],\quad y=[0;a_1,a_2,\ldots],
 \quad h_0=a_0+x+y,\quad H=\sup_i h_i
$$
with $h_i$ given by shifting. Fix **any rational** $q$ and use
$$
 \begin{aligned}
 D_q(e)&=\{(x,y): |h_0-q|\le e,\ H\le q+e\},\\
 D_q&=D_q(0),\\
 D_q^*&=\{(x,y): h_0=q,\ \sup_{i\ne0}h_i<q\}.
 \end{aligned}
$$
One can restrict all digits to $\{1,\ldots,A\}$, or allow every
positive digit. In the latter version a fixed finite bound suffices
even for all $0\le e\le1$. Use the maximum norm, covering numbers
$N_r$ by balls of radius $r$, and dimension zero for an empty set.

Then
$$
 \boxed{\quad
 \dim_H D_q^*=\dim_H D_q=\dim_A D_q=:\delta .
 \quad}                                                        \tag{1}
$$
The same holds with either coordinate projection. All intermediate
dimensions including packing and both box dimensions agree. In
fact for every $\eta>0$ there is a constant $C$ such that for
every interval $I$ of length $2R$,
$$
 N_r\big(D_q(e)\cap(I\times\mathbb R)\big)
          \le C (R/r)^{\delta+\eta},
          \qquad 0\le e\le r\le R\le1.                           \tag{2}
$$
This applies in the other coordinate as well. In particular if
$D_q\ne\varnothing$,
$$
         N_r(D_q(r))=r^{-\delta+o(1)}.
$$
The number of boxes centered anywhere on either axis is controlled,
even if the short interval contains no exact fiber point.
No constant at exponent $\delta$ itself is claimed.

If $\delta>0$, for every $0<s<\delta$ there is a fixed entrance
and a finite list of pairs of nonempty words such that **all**
concatenations of those pairs after the entrance give heights
$h_0=q$ with a **common positive margin** at every other position.
Their projection on either arm has Hausdorff dimension greater
than $s$. Each list can be taken with constant left and constant
right lengths. In each coordinate all the words are distinct.
Consequently $\delta$ is the supremum of dimension lower bounds
from finite certificates and is lower semicomputable.

## Proof

1. [Project to exact pairs, preserving a scaled tolerance](coordinates.md).
   A prefix on which any earlier site is nearly tight allows very
   few next blocks.
2. [Use the entropy of the prefixes selected inside a small ball](entropy.md).
   We keep the conditional probabilities of these prefixes in the
   limiting process. Merely counting the language seen far from
   the entrance could lose the entrance condition.
3. [Find many words returning with a strict margin on both sides](returns.md).
   Only Birkhoff's theorem is needed from ergodic theory.
4. [Attach the original entrance and close the construction](closure.md).
   This includes a finite test for the lower bounds.
5. [Checks, scope and examples](checks.md).
6. [Independent analytical audit](audit.md).

## Why this matters for Berstein

The [rational equality automaton](../2026-12-25-general-rational-fiber/README.md)
answers a regular-language question. In (1) and (2) **all**
noncentral height inequalities are imposed, including at the
entrance and across an unbounded number of returns. The near sets
in (2) also allow some of those heights to exceed the center.
In particular the strictness hypothesis of the
[periodic-arm certificate](../2026-12-25-strict-rational-certificate/README.md)
can be obtained from positive upper box dimension alone.

This theorem leaves open whether the exact fiber at a given
rational is nonempty or has positive dimension. It does not
give an algorithm for deciding membership at all rationals.
A dimension of zero allows even a nonempty fiber with no strict
witness. No inclusion of a nondegenerate interval follows from (1).

## Full sublevel approximations

For the same arbitrary rational $q$, let $b(\epsilon)$ and
$v(\epsilon)$ minimize respectively the number of forbidden
words and the number of vertices in a digit graph needed to
approximate the **entire** height sublevel to tolerance $\epsilon$.
The [precise statement and proof](graphs.md) give
$$
      1+b(\epsilon)=\epsilon^{-\delta+o(1)},\qquad
      1+v(\epsilon)=\epsilon^{-\delta+o(1)} .
$$
This works from above, from below and with symmetric tolerances.
The upper bound uses the approximate pairs in (2). The lower
bound uses the common margin on the constructed strict families.
