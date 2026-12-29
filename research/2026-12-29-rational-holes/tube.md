# A two-sided localization at the scale of the order

Use $U_{t,N}$ from the [component theorem](README.md) on the circle,
$K_{t,N}=U_{t,N}^c$ and $N^{-2}=0$ for $N=\infty$.
Take $q=4.1,4.3$ and the full fiber $\Gamma_q$ and its first
projection $E$ from the [peak count](peaks.md). Use ordinary
representatives in $[0,1)$ for the two coordinates.

## Finite orders suffice for the outer estimate

Take $x,y\in K_{t,N}$ and put
$$
    r=|t-q|+\|x+y-t\|_{\mathbb R/\mathbb Z}+N^{-2}.
$$
For $r$ sufficiently small,
$$
              |3+x+y-q|+\operatorname{dist}((x,y),\Gamma_q)
                      \ll r .                                 \tag{6}
$$
This also applies to rational survivors and to endpoints.

Here are the details needed to pass from the infinite
[4.1](../../theory/verified/sharp-pressure-410.md) and
[4.3](../2026-12-28-rational-variation/fiber.md) arguments to (6).

* Write $t'=e+x+y$ for the lift closest to $t$. The tests at
  denominator one put $x,y$ between $0.21$ and $0.79$. Thus
  $e=3$. Indeed $4+x+y>4.42$ and $2+x+y<3.58$.
  In the two continued fractions, terminate rationals with
  last digit at least 2. Each complete denominator at termination
  must be greater than $N$.
* At any convergent $p/n$ of $x$, $n\le N$, let $u=|x-p/n|\le1$.
  We have $n^2 u(t\mp u)\ge1$ by avoidance, with the sign as
  in (1), since both quadratics in $u$ increase on this range.
  Replacing $t$ by $t'$ gives at least $1-O(r)$, because the
  relative change is $O(r)$. The cut identity therefore bounds the
  height at the next digit by $t'/(1-O(r))\le q+O(r)$.
  The same holds for $y$. The identity uses just a fractional
  linear transformation at the finite cut, so also allows a
  terminal digit. Hence every tested digit is at most 4 and,
  if the denominator before it is at most $N/5$, it is at most 3.
  In the latter case its successor is tested as well, and a 4
  has height at least $4+2/5$. At the inside end the adjacent
  digit is the central 3.
* Up to a fixed fraction $cN$ of the denominator, we may therefore
  use the very same tests of necessary bans as in the two outer
  graphs. To spell out the margin, allow any fixed number $B$
  of subsequent digits by taking $5^{B+1}c<1$. Use $B$ large
  enough for the longest forced local test, the finite hull
  prefix (48 digits for 4.1), and the number of states of
  the one-arm automata, plus a fixed buffer. The buffer can be
  chosen to put any remaining tail in the outer hull interval
  used for ternary digits. The full ternary set with extreme
  points $(\sqrt{21}-3)/6$ and $(\sqrt{21}-3)/2$ is in the
  interior of both $[0.2637,0.7914]$ and $[5/19,19/24]$.
  Uniform contraction for long ternary prefixes proves this
  buffer assertion. Thus a banned word in the needed part
  would force a fixed excess at a tested site. In a pruned
  one-arm automaton a continuation through more than the number
  of states ensures survival. This justifies the finite extremal
  hull tests too. Equivalently one may take the digit and
  ban tests up to a larger fixed fraction of $N$ and shrink
  $c$ afterwards to accommodate this buffer.
* Follow the equality graph until the first failed step or the
  first time the larger prefix denominator passes $cN$, whichever
  comes first. Before stopping use the outer graph prior to
  removal of dead states. At a failed step the remaining
  bilinear equality misses zero by at least a fixed amount on
  the tested hull rectangle. This is the minimum over finitely
  many failed equation tests on compact rectangles. A failure of
  a necessary language test was just excluded. If the prefix
  denominators after that step are $m,n$, the integer residual
  identity gives $1\ll mn |3+x+y-q|$, since the two linear
  factors are at most $2m,2n$ and removing any common integer
  factor can only decrease the residual. At a stop by size we
  have $\max(m,n)>cN$ instead.
* Backtrack to the last live vertex, losing only a bounded
  number of steps, since the dead graph is finite and acyclic.
  At a live vertex the two denominators are comparable by the
  determinant and derivative estimates in the two cited proofs.
  Both denominators there are thus $\gg r^{-1/2}$. For an infinite
  traversal use the exact infinite path itself. Otherwise
  continue arbitrarily along live edges. The resulting exact
  outer pair differs by $O(r)$ by the two common cylinders.
  For small $r$ the preserved prefixes include the fixed
  entrance tests. The finitely many rejected entrances force
  a noncentral height exceeding $q$ by a fixed positive amount
  even with free outer tails in the cited intervals. They are
  impossible at tested sites. Every live continuation of an
  accepted entrance is a genuine member of $\Gamma_q$ by the
  two guard proofs. This proves (6).

## Where the large denominators occur

Suppose that $U_{t,N}$ and $t-U_{t,N}$ cover the circle, and
take an irredundant finite cover by their components. For a
selected component of representative denominator $n$, consider
the endpoints of a neighboring opposite component. Both of
these are outside the full opposite color
and one lies inside the chosen component, since the two open
arcs cross and neither contains the other. An endpoint of
the chosen component is outside its own full color. Hence two
points of the two respective closed complements have distance
at most $0.499/n^2$. If an endpoint is on the reflected color,
apply the reflection to obtain the corresponding second arm.
Equation (6) shows that **the whole chosen component** lies
within $O(|t-q|+n^{-2})$ of $E$ once this quantity is small.

Take $h=|t-q|>0$ small. Fix a sufficiently small constant $c>0$.
For each peak with both neighbors of denominator at least
$c h^{-1/2}$, mark the representative of the peak component in
the original circle coordinate. Write $P$ for the resulting
finite set. Then, uniformly in the order and choice of cover,
$$
                 d_{\rm H}(P,E)\ll h,\qquad
                 N_h(P)\asymp h^{-\delta},                    \tag{7}
$$
where $N_h$ counts intervals of length $h$. Indeed the first
direction follows from (6) and the other from the local criterion
and the regularity of $E$ as in the [lower bound](peaks.md).
The covering number follows by applying regularity in both
directions. One may equally mark the two outer representatives
of each such triple. This is a sharp count at **resolution $h$**,
not an upper bound on the number of all peaks.

At order $N$ and $|t-q|\le K/N^2$, for any fixed $K$,
the set of surviving $x$ is contained in the $O_K(N^{-2})$
neighborhood of $E$. Its length is therefore
$O_K(N^{-2(1-\delta)})$. For sufficiently small $K$ the reverse
bound follows from the common guard margin. In fact the intervals
of radius $c_1/N^2$ around all points of $E$ survive for sufficiently
small fixed $c_1,K$. Each center of a removed interval of
denominator $n$ is separated from the arm by at least its
relevant radius plus $\epsilon/n^2$, with $\epsilon>0$ uniform:
within $1/(2n^2)$ use the cut identity and a uniform derivative
bound on $u(q\mp u)$, farther away use the radius bound.
This applies on both arms. The radius changes with $t$ by
$O(|t-q|/n^2)$. Regularity gives the lower bound.
