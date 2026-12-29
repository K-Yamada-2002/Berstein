# How often the square denominators occur

## Return graphs

In (3) and (4) of [the fold](fold.md), respectively, write
$$
 m=(a c_B+b d_B)/n,\qquad |r-q|=\lambda/m^2,
 \qquad (a,b,n,\lambda)=
 \begin{cases}
   (1,3,10,1/105),\\
   (4,1,7,2/7).
 \end{cases}                                                   \tag{1}
$$
Here $a,b$ are coefficients of a fixed linear form. Use
$B=L W E$ as follows.

* At $41/10$ and $43/10$ fix any $z_0\in\Gamma_q$, the full
  marked fiber, and orient it as in the
  [guard argument](guards.md#returning-from-all-marks-at-41-and-43).
  Given $0<H_0\le1$ take the prefix $L$ in stream 1 up to
  scale $H_0$ followed by a bounded return to the specified
  vertex. Thus $\ell_L\asymp H_0$, and every extension of the
  prefixes on the two streams is within $O(H_0)$ of the original
  pair by [the prefix comparison](../2026-12-29-tangencies/pasts.md#a-prescribed-recurrent-vertex).
  Use even-length loops $W$ of the deterministic graph on that
  stream, lifting each to one paired path, and take $E$ to be
  the completion followed by 12 or 13 copies of `12221`.
  Choose the number for the sign of $r-q$ in (3).
  The dimension $\delta$ for this deterministic graph is
  $\dim_H\Gamma_q$, in particular greater than .244 or .316
  respectively. The two-argument renewal hypotheses were
  [checked there](../2026-12-29-tangencies/pasts.md#reading-one-stream).
* At $31/7$ use $L=B_0$ of [the larger family](guards.md#a-larger-family-at-317)
  and $H_0=1$ (all constants can depend on the fixed entrance).
  Project from state 201 onto the second stream. Read zero or
  more first-stream digits followed by a second-stream digit,
  starting with the singleton state and taking unions of all
  destinations. The [check](marks.py) gives maximum same-stream
  run 3 and a deterministic graph with 624 vertices, 1,280 edges,
  period one and one strongly connected component. Loops at
  the singleton end exactly there on lifting. Take $W$ of even
  length and append $E$ given by one further return of the
  required parity, `312113` or `322122113`. Here the sign is
  as in (4). The last two choices mean one more return of the
  original one-digit graph. Its dimension $\delta$ satisfies
  $\delta>64/125=.512$.

Here is the last dimension check. Use the [directed integer
pressure test](../2026-12-28-steep/graphs.md) on this deterministic
one-stream graph, all edges treated as first-stream digits, history
threshold 24 and power $128/125$. The 1,315 expanded vertices give
a positive strict subeigenvector in the direction $Mv>v$ after
removing the common integer weight scale. Thus the sums of
products of these lower weights grow exponentially. At each
step the continuant increment for a digit $k$ is $k+r$, with
$r$ the reversed past fraction. With incomplete initial history,
one may evaluate all the increments with the same arbitrary
infinite older past in $J$ instead of past 0. This changes
the final denominator by a bounded factor by the two-entry
continuant formula. The stored history contains a prefix of that
past, with the newest digits first, so the product of lower
weights is bounded above by a constant times $d_W^{-128/125}$.
Paths from the empty history at the initial singleton have
no multiplicity in their labels. The
[pressure characterization](../2026-12-29-diagonal/operator.md#graphs-and-measures)
therefore gives the strict bound. Passing to pairs of edges to
select even lengths preserves primitivity and the one-sided set,
in all three cases.

A second calculation on the 624 states uses
[polynomial inequalities](../2026-12-28-rational-variation/bounds.md)
on the full ternary hull. Apply the directed test to the
deterministic digit rows with degree 15 and 120 trial iterations.
The two positive residual bounds in the [output](verification.json)
give
$$
                      .5121916<\delta<.5121917 .
$$
Here each transition evaluates the next function at the current
digit map and multiplies by its absolute derivative to the
indicated dimension. Iteration reverses the order inside each
composed map, which preserves continuants by transposition.
Thus the strict polynomial inequalities in either direction
bound the same pressure. This interval is for the prefix graph
at state 201. For the unrestricted marked fiber at $31/7$ it
gives only a lower bound.

## Counting on small windows

Let $T>1$ be a real parameter with $G=T\sqrt{H_0}$ sufficiently
large. Each sign is treated separately. For any sufficiently
small fixed $\sigma>0$ there are at least
$$
                     c\,G^{2\delta-\sigma}                      \tag{2}
$$
distinct prefix-free words $W$ as above for which
$|m/T-1|\le G^{-\sigma}$. Constants are independent of $T,H_0$
and the original mark.

Put $z=F_E(a/b)$ and $e=a c_E+b d_E$. The last entry column
in the multiplication is now $[E] (a,b)^{\mathsf T}=e(z,1)^{\mathsf T}$.
Thus
$$
               m^{-2}=\frac{n^2}{e^2}|F_W'(z)|\,|F_L'(F_W z)|.
$$
The point $z$ belongs to an outgoing two-digit interval of
the singleton. This follows for the first two cases from the
completion check and $1/3\in J$. In the last case the two
suffixes of $E$ after the first two digits send 4 to $15/38$
and $129/349$, both in $J$.

Use the [renewal formula (2)](../2026-12-29-diagonal/operator.md#the-two-argument-operator)
on the diagonal at $z$ with starting and terminal state the
singleton. Take large time $2\log G$, and evaluate at
$x=F_W z$, $v=-\log|F_W'(z)|-2\log G$. The test is
$$
        \varphi\left(
          G^\sigma\left[v-\log\frac{n^2|F_L'(x)|}{e^2H_0}\right]
                  \right)
$$
for a nonnegative smooth bump supported in $[-1,1]$, one on
its middle half. The expression in square brackets equals
$2\log(m/T)$. Its offset is bounded in $C^1$ by distortion.
The main term is comparable to $G^{-\sigma}$ and the error
is $O(G^{-2\eta'+\sigma(N+1)})$. Use
$\sigma(N+2)<2\eta'$ and $\sigma<\delta$. Each renewal weight on
this support is comparable to $G^{-2\delta}$. This gives (2),
and all the resulting $\ell_W$ are comparable to $G^{-2}$.
In a nested pair in this band the difference in word lengths
is bounded by contraction, so selecting one length residue
class modulo a fixed large integer gives the prefix-free
claim at constant cost.

## Multiplicity

On fixing $m$, the number of selected words is at most
$$
                         C(1+T H_0)^\delta .                    \tag{3}
$$
In fact $F_B(a/b)$ is rational with denominator dividing $nm$.
The points are distinct by the disjoint intervals $F_W(J)$
and monotonicity of $F_L$. Thus they are separated by at least
$1/(nm)$, and before $F_L$ their separation is $\gg1/(T H_0)$.
The points $F_W z$ are within $O(G^{-2})$ of the graph set,
since one can infinitely continue each $W$. This error is
smaller than the separation by a factor $O(1/T)$. The Ahlfors
regular bound gives (3), including the case $T H_0<1$.

At $31/7$ there are $O(T^{1-\sigma})$ possible integers in the
window. Discard those with fewer than $c_0 T^{2\delta-1}$ words,
choosing $c_0>0$ small enough that at least half of (2) remain.
By (3) there are still $\gg T^{\delta-\sigma}$ different $m$.
For **each** retained $m$ one can simultaneously use
$\gg T^{2\delta-1}$ of its blocks in the fold. Indeed $B$ determines
its label $W$ and the selected lift. The $A$ words are distinct,
since $[A]$ and the fixed $H$ determine $[Z]$ and hence $[B]$
by the matrix equation. Continued-fraction digit maps with
distinct words have distinct matrices, by separation and strict
contraction on $J$. The two bottom-row norms are comparable by
the fixed matrix, so $\ell_A\asymp\ell_B\asymp T^{-2}$.
Another length residue class makes $A$ prefix-free at constant
cost and hence $P$ prefix-free as required in
[(5) of the fold](fold.md#using-a-common-difference).
Since $D=7m^2$, this gives
$$
       \dim_H K\ \ge\ \frac{(2\delta-1)\log T+O(1)}
                                 {4\log T+O(1)}\ >\ \frac3{500}
$$
for large $T$. The constants in this estimate are fixed for
the chosen $\sigma$.

## Conversion to the target height

Take $t=q\pm R$, $T=\sqrt{\lambda/R}$. For all the selected
$m$,
$$
          |r-t|\ll R G^{-\sigma},\qquad
          \frac{1}{n|r-q|}\le\operatorname{den}(r)
                    \le\frac{2}{|r-q|}\asymp R^{-1}.            \tag{4}
$$
At $31/7$ use the preceding heavy classes. At the other two
points, choose $H_0=1/T$ so all the folds are within
$O(\sqrt R)$ of any prescribed $z_0$, reversing the orientation
back when necessary. Here $G=\sqrt T$, multiplicity is bounded,
and the number of **different rational heights** is
$\gg T^{\delta-\sigma/2}$. For each one the two separators
already give $\dim_H K\gg1/\log(1/R)$ by (5) of the fold.
One may replace $H_0$ by $R^\theta$ for any fixed $0<\theta<1$,
using (2) divided by (3) for the count and (4) for the accuracy.

Consequently, for each fixed $\nu>0$, at all three base points
there are $\gg R^{-\delta/2+\nu}$ different heights within
$O(R^{1+\beta})$ of $t$ for some $\beta>0$, with the stated
dimension and denominator bounds. The positive exponents
from renewal are not evaluated numerically. The heights and
their families may depend on $z_0$ in the first two cases.
They accumulate at all three base points from both sides. This is
a discrete approximation statement, without an assertion that
the original real $t$ is achieved.
