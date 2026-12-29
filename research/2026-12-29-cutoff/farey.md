# One interval per Farey rectangle

Let $t$ range over any compact interval $I\subset(4,\infty)$.
Choose an integer $e$ and coordinates $0\le x,y\le1$ with
$t=e+x+y$. Interchanging the arms if necessary, the roots of
the [binary form](ties.md) have fractional coordinates $x,-y$.
The finite test at $Q$ is equivalent to requiring **both**
$x$ and $y$ to avoid
$$
     (p/q-\beta_q(t),p/q+\alpha_q(t)),
     \quad 0\le p/q\le1,\quad (p,q)=1,\quad 1\le q\le Q,
$$
where
$$
      \alpha_q(t)=\tfrac12(t-\sqrt{t^2-4/q^2}),\qquad
      \beta_q(t)=\tfrac12(\sqrt{t^2+4/q^2}-t).
$$
This is the [root version of the circle criterion](../2026-12-28-forms/criterion.md#2-rational-holes).
The two exterior translates of the unit interval add no
restrictions since both radii are $<1/q$. The endpoints
0 and 1 themselves are tested as denominator-one fractions.

Call the intervals between consecutive reduced fractions
of denominator $\le Q$ the Farey intervals at $Q$. Take
one for each arm, allowing further restriction to arbitrary
closed subintervals. Then the attainable heights in $I$ of
solutions in this rectangle form either the empty set or
**one closed interval**, possibly a singleton.

Indeed in a given interval $J=[c,d]$ with no tested fraction
in its interior, the allowed set at height $t$ is
$[L(t),U(t)]$, with the empty-set convention when $L>U$.
Here
$$
 L(t)=\max\{c,\max_{p/q\le c}(p/q+\alpha_q(t))\},\qquad
 U(t)=\min\{d,\min_{p/q\ge d}(p/q-\beta_q(t))\}.
$$
Both radii are decreasing in $t$, with derivatives in absolute
value at most $(2/\sqrt3-1)/2<.08$. This bound is inherited by
the endpoints as a Lipschitz constant. Hence $L$ is decreasing
and $U$ increasing, both weakly. With subscripts for the two
intervals, the conditions are exactly
$$
       L_i\le U_i\ (i=1,2),\qquad
                L_1+L_2\le t-e\le U_1+U_2 .
$$
The first two tests and the lower sum bound give closed final
segments of $I$. The upper sum bound gives a closed initial
segment, since $U_1+U_2$ has Lipschitz constant less than 1.
This proves the assertion. In particular if the same rectangle
works at two heights it works for every intermediate height
regardless of the number of active competitors.

There are two useful uniform scale bounds.

* A test solution must lie in a Farey interval of length
  $O_I(Q^{-2})$ on each side. Indeed its two endpoint
  denominators $q,s$ have $q+s>Q$ and its length is $1/(qs)$
  by the Farey neighbor identity. These facts follow by
  starting at $0/1,1/1$ and inserting mediants in increasing
  denominator order. Between determinant-one neighbors a
  strictly intermediate primitive pair is a positive integral
  combination of the endpoint pairs, of denominator at least
  their sum with equality only for the mediant. Avoiding
  the two endpoint holes requires $1/(qs)\gg_I1/q^2+1/s^2$,
  so both denominators are comparable to $Q$.
* In any square of side $C/Q^2$ only $O_C(1)$ rectangles
  occur by the lower spacing bound $1/Q^2$ on distinct
  reduced fractions. Thus the solution heights from **any**
  such square are a union of boundedly many closed intervals
  of length $O_C(Q^{-2})$.

See also [a finite sign and endpoint check](check.py).
These statements still have a finite cutoff. An interval
from one rectangle does not by itself continue to higher
orders.
