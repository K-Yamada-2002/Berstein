# A bound below .06 in the remaining middle range

Let $J=[4.1,4.52]$. If $t\in J$ has a one-sided neighborhood
missing $S$, the exact centered fiber and its coordinate projections
have Assouad dimension **strictly below $3/50$**, with the
empty set allowed. The estimate holds also for the approximate
sets in the following form. With $\sigma=3/50$ there exist
$\sigma'<\sigma$ and $C(t,g)$ such that
$$
 N_r\big(D_t(\epsilon)\cap (I\times\mathbb R)\big)
       \le C(t,g)(R/r)^{\sigma'}
$$
whenever $|I|=2R$, $0\le\epsilon\le r<R\le1$. Reflection gives
the same conclusion on the other arm.

In the [verified split ranges](README.md) we already have a
stronger bound. The [connected interval](../2026-12-28-grouped/README.md)
and [$S=L'$ on the upper range](../2026-12-28-bands/README.md#results)
exclude a one-sided gap at any $t\in[4.311801590503168319,4.52]$,
including 4.52 because the inclusion extends to 4.52005.
It remains to prove the statement on $[4.127328,4.216371]$.
This part of the argument uses only the first ternary range of
the [earlier pressure check](../2026-12-28-components/refinement.md#the-parameters-tested).

## What is needed of a split

Retain the scales $R,r$ of the [two-cut lemma](splits.md), including
$10^6R^3\le r$, $32\epsilon\le r$. We can make $R_0$ smaller as a
function of $t,g$. Require that $t+\epsilon<4.4$ so that the bound
on $H$ forces ternary words. A digit at least 5 is impossible,
and with digits up to 4 a 4 has height at least $4+2/5$.
Require also that any two coordinates within $2R_0$ agree in
at least 13 digits.

For a finite, separated sample in one part of a dyadic group,
consider the prefix tree in its selected coordinate.
At a node with common prefix $P$, a **usable cut** will mean
a continuation after $P$ that is eventually all 2, such that

1. its new heights are all bounded by a common $c<t$ with
   the past of one of the witnesses through $P$, and
2. among the samples passing through this node there are
   two coordinate values weakly below the resulting coordinate
   and two weakly above.

With distinct separated coordinates, this ensures a comparison
point at distance at least $15r/16$ on each side. If we have a
usable cut in each of the two parts (for the indicated arms), the
entire height comparison of [the lemma](splits.md#every-retained-noncentral-height)
applies. The cuts are already eventually all 2. In particular, if
the lower side of $t$ is missing from $S$, the lower part in $x$
and upper part in $y$ cannot both have such cuts. Here and below
the parts are named in order of $x$. For a gap on the upper side
use the opposite assignment.

## Using a finite pressure test with discarded points

We spell out the needed consequences of
[prune.py](../2026-12-28-components/prune.py) and
[its recorded results](../2026-12-28-components/prune.json).
For each adjacent digit pair $f,f+1$ consider the verification
tree starting with thresholds $[4.115,4.2171]$. For each actual
past follow its subdivisions of past suffixes, and at every
threshold split select the child with
$$
                     a<t\le b.
$$
This is possible even on a threshold boundary since $4.115<t$.
There are finitely many possible leaves. Take $c<t$ to be at
least 4 and at least all these lower test endpoints $a$, and
impose $4R_0<t-c$. Also require $R_0<10^{-17}$. Every actual
witness satisfies the necessary tests since its height cap is
at most $b+10^{-17}$. Every sufficient bridge from that leaf
has all *new* heights at most $a$, and is eventually all 2.
This works for every past compatible with the suffix tested
there. No transitivity assumption on the sample is needed.
The necessary and sufficient outward rounding is proved
[in the previous check](../2026-12-28-components/refinement.md#forcing-and-stopping).

Suppose a coordinate tree of a sample part has no usable cut.
The following argument applies also to any subset of its points.

* At a split, drop singleton children and count their points
  separately. If only one child remains there is no restriction on
  its next digits. If both children 1 and 3 still occur, all 2s
  give a usable cut. Thus the only possible branching after this
  operation is an adjacent pair $f,f+1$.
* For the branch $f$, use the sufficient bridge beginning in $f$
  in the minimum search of the verification, if it provided one.
  All fractions beginning in $f+1$ are strictly smaller than the
  bridge before prefixing $P$. If two fractions from child $f$
  were at least the bridge, we would have a usable cut. Hence
  at most one point of that child must be discarded to put all
  the others **below** the bridge. The necessary minimum bounds
  them on the other side in prefix order. Therefore all its
  remaining words have the forced prefix in the calculation.
  The same reasoning with the maximum on $f+1$ discards at most
  one point from there. Reversing the order on prefixing $P$
  does not affect the two-sided count. If a test gave only the
  trivial one-digit bound it suffices to use that bound.
* Exactly the same rule holds at descendant splits in the finite
  look-ahead using the **same** leaf and the extended past of
  the calculation. The height cap, past enclosure and sufficient
  bound have not changed. Any early end of a singleton branch
  is charged as a discarded point.

For precision let $\ell(P)=Q_P^{-2}$. At a new step use the
verification leaf for the current past and initial surviving
split. The past suffix has length at most 11. Since $|P|\ge13$,
even before that suffix the previous-to-current denominator ratio
lies in $[1/4,4/5]$, by the continuant recurrence. The enclosing
ratio used in the pressure calculation is therefore valid.
The cost induction of the earlier proof now applies to the
**remaining points after the bounded discards at the nodes it
visits**. A single child is a permitted alternative in the
recursion. At every branching alternative use the forced
prefixes just proved. Stopping early covers the entire node,
including any points not yet discarded. A step advances from
1 to at most $10+24=34$ digits. If the tree starts the step
with a single surviving digit we simply advance one place.

Consequently from any such node there is a prefix-free list of
descendants covering all but at most $C_*$ of its points and
satisfying
$$
   \sum_{P'}\left(\frac{\ell(P')}{\ell(P)}\right)^\sigma\le\rho<1.
$$
One may take $C_*=6\sum_{j=0}^{34}3^j$. This bounds the
number discarded in **one** finite step, without any assumption
on the length of the remaining tree. For the two initial splits
the recorded upper bounds are $9999962915/10^{10}$ and
$9999505584/10^{10}$. The single digit bound is
$(5/4)^{-2\sigma}$. Take their maximum for $\rho$.
Every ratio in the sum is at least $16^{-34}$. The same
estimate thus holds for some fixed $\sigma_0<\sigma$ with
$\rho_0=16^{34(\sigma-\sigma_0)}\rho<1$.

For example, take $\sigma_0=.05999999$. Since $\log 16<3$,
$\exp(v)\le 1/(1-v)$ for $0\le v<1$, and $\rho$ is the first of
the three bounds, we have
$$
             \rho_0\le\frac{1999992583}{1999997960}<1.
$$
The rational comparisons are in [constants.py](constants.py).

## Counting the discarded points

Start each such search at the longest common prefix of the
sample part. For a nonsingleton part, (3) in the
[two-cut lemma](splits.md#prefix-estimates) gives $\ell(P)\le200R$.
Stop each branch once $\ell(P')<r/2$. A stopped cylinder contains
at most one point, and it has $\ell(P')\ge 16^{-34}r/2$ unless
already stopped at the root. Over all generations, including
the stopped nodes once, the sum of $\ell^{\sigma_0}$ is at most
$(200R)^{\sigma_0}/(1-\rho_0)$. Thus both the number of leaves and
the number of internal nodes are $O((R/r)^{\sigma_0})$. Charging
the discards at each internal node gives the same bound for the
whole part.

Divide each dyadic group as evenly as possible. At least one
of its two parts, in the coordinate assigned by the missing
side, has no usable cut. The argument includes trivial groups
by adjusting the constant. Hence in place of (1) of the
two-cut lemma we obtain a one-step bound
$$
            C(1+\log(R/r))(R/r)^{\sigma_0}.
$$
In the [scale iteration](README.md#proof) the powers telescope
and the additional logarithmic factors contribute
$\exp(O(1+\log^2(1+\log(R/r))))$. Absorb these in any exponent
$\sigma'$ strictly between $\sigma_0$ and $\sigma$.
This proves the assertion including the uniformity for approximate
pairs. It says nothing about existence of a one-sided gap.
