# A fixed sum set at the golden ratio

Let $q_*=2+\sqrt5$, $s=\sqrt5$, $\alpha=(s-1)/2$,
$\varphi=1+\alpha$, $r=\alpha^2=(3-s)/2$ and $S=L_3\cap M_3$.
For a one-sided digit string $w$, write $[w]=[0;w_1,w_2,\ldots]$.
Define

$$
 T(z)=\frac{s(\alpha-z)}{\varphi+z},\quad
 q_n(d)=q_*-(-r)^n d,\quad D=[0.025,0.172].
$$

The following three results have different quantifiers.

* **Uniform approximation.** For either sign and $0<t\le10^{-3}$,
  $\operatorname{dist}(q_*\pm t,S)\le t/(4\cdot10^9+1)$. A disjoint
  open interval inside this neighborhood has width at most its
  distance from $q_*$ divided by $2\cdot10^9$.
  [Computer-assisted proof](projection.md).
* **A fixed tangent.** A single compact sum set $C$ defined below
  controls the distance to the spectra with a quadratic remainder.
  For every $n\ge12$, $d\in D$ and $X=S,L_3,M_3,L,M$,
  $$
  \left|\operatorname{dist}(q_n(d),X)
       -r^n\operatorname{dist}(d,C)\right|\le 4r^{2n}. \tag{1}
  $$
  A hole of $C$ in $D$ gives actual gaps on **both** sides
  accumulating at $q_*$. The approximation theorem limits their
  size. It does not decide whether such a hole exists.
* **A second independent scale.** There is a sequence of distinct
  spectral points tending to $q_*$ with a unique marked realization
  up to reversal. Near each, one may fix the first departure from 1
  and still force a second `131` arbitrarily far beyond it.
  [Exact identities and forced positions](inner.md).

The argument for (1) below uses elementary estimates checked in
[constants.py](constants.py) and a coarse localization from the
uniform approximation. The two directional estimates preceding
(1) are independent of the projection computation.

## The language defining $C$

Take all one-sided words over $\{1,2,3\}$ and extend each to the
left by infinitely many ones. At **every 3**, count the consecutive
ones immediately on each side, stopping at the first 2 or 3.
A missing stop gives count $\infty$. Require the lesser count
to be even or infinite. Let $K$ be the set of their fractional
values and set

$$
 C=T(K)+T(K).
$$

Each violation has a finite witness. With the prescribed left
extension a finite prefix suffices even at the first 3. Thus $K$
and $C$ are compact. Prepending any number of ones preserves the
rule. In particular $-rC\subseteq C$ by the identity below.

## Sign and scale

Every ternary fractional tail belongs to $J=[5/19,19/24]$.
Put $h(z)=1/(1+z)$ and $P_p(u)=u/(1+pu/s)$. We use

$$
 T(h(z))=-rT(z),\qquad
 h^k(z)-\alpha=-(-r)^k P_{(-r)^k}(T(z)).
$$

If $z$ starts with 2 or 3, then $0.191<T(z)<0.422$.
For $D_k(z)=P_{(-r)^k}(T(z))$ we have

| $k$ | Bounds for $D_k$ | Lower bound on $D_k-r D_l$ for $l\ge k$ |
|---|---|---|
| all | $(0.176,0.455)$ | $0.176-r\cdot0.455>0$ |
| $k\ge4$ | $(0.19,0.425)$ | $0.027$ |

These follow by substituting the endpoints of $J$ as in the
[earlier sign test](../2026-12-13-shared-shapes/departures.md).
Order the two counts at a 3 as $k\le l$. For finite $k$ the sign
of its height minus $q_*$ is $(-1)^{k+1}$, and its magnitude
is at least $r^k$ times the last column. Indeed the other
contribution has the same sign when the counts have the same
parity, and otherwise has at most $r$ times its unscaled size.
An infinite count contributes zero. In particular the parity
rule is equivalent to every such height being at most $q_*$.

Take $E=[0.024,0.173]$ and $n\ge12$. Any Markov value in
$q_n(E)$ is attained by some ternary word at a marked 3.
Digits at least 5 are impossible and a 4 on an alphabet bounded
by 4 would give height at least $4+2/5$. A digit at most 2 on
the ternary alphabet gives at most $2+2\max J$. If the supremum
was only approached, take a convergent subsequence of shifts
along positions tending to it. The same compactness argument
for a Lagrange limsup uses an eventually bounded alphabet and
gives a Markov realization, since every fixed shift has limiting
height at most the limsup.

The lesser count $k$ at the mark has parity $n$. For $k<4$ the
lower bound $r^3(0.176-r\cdot0.455)$ exceeds $0.174r^{12}$.
For $4\le k\le n-2$, $0.027r^{n-2}>0.174r^n$. Thus $k\ge n$.
In fact $k=n$ or $n+2$ since $0.85r^4<0.024$.

## Truncating long runs with controlled error

Let $b$ be the largest even integer strictly below $n$, hence
$n-2\le b\le n-1$. On each one-sided word keep the initial run of
ones intact. After its first non-1 digit replace each run of at
least $b$ ones by exactly $b$ ones. If there is a terminal infinite
run after a non-1, replace it by $b$ ones followed by infinitely
many twos. Leave an all-ones word unchanged.

Denote the original and changed values by $z,\widehat z$.
At the first change the words still share $b$ ones following
a non-1. Both tails starting at this run are within
$0.455r^b$ of $\alpha$, by stripping all their initial ones.
On $J$ the preceding non-1 map has derivative of magnitude
at most $(2+\min J)^{-2}$ and every earlier digit map is
1-Lipschitz. Also $|T'|\le5/(\varphi+\min J)^2$. For two arms,

$$
 \sum_i |T(z_i)-T(\widehat z_i)|
 \le \frac{2\cdot 5\cdot0.91\,r^b}
 {(\varphi+\min J)^2(2+\min J)^2}<3.6 r^n.
$$

For any two ternary tails $|T(z_i)|<0.422$. Removing the two
nonlinear denominators costs at most

$$
 \sum_i |P_{(-r)^n}(T(z_i))-T(z_i)|
 \le \frac{2(0.422)^2 r^n}{s-0.422r^n}<0.17r^n.
$$

### From a maximum to $C$

Suppose $q_n(d)\in M$, $d\in E$. Strip $n$ initial ones at
each side of a marked maximum. Call the remaining values $z_i$.
Their two $P_{(-r)^n}(T(z_i))$ sum to $d$. At a noncentral 3
an odd minimum below $b$ is impossible. It would be at most
$n-2$, and the preceding lower bounds put its height above
$q_*+0.174r^n$.

Apply the truncation. At the first non-1 of each arm the original
incoming count was at least $n$, and in the definition of $K$
it is infinite. Thus a minimum below $b$ stays the same,
and if both counts were at least $b$ the new minimum is $b$.
The same alternatives hold at all later 3s. The changed arms
belong to $K$. Hence

$$
 d\in E,\ q_n(d)\in M
 \quad\Longrightarrow\quad \operatorname{dist}(d,C)\le4r^n. \tag{2}
$$

### From $C$ to realizable heights

Take $d\in E\cap C$ and truncate a pair realizing it. Prepend
$n$ ones to each arm and put 3 at the mark. Every noncentral 3
has even minimum at most $b$. The marked height differs from
$q_n(d)$ by at most $4r^{2n}$. Since $4r^n<0.001$, for odd $n$
it is above $q_*$, and for even $n$ it is above
$q_*-0.174r^n$. In the even case $b=n-2$, so every other 3 is
below the latter threshold. This proves maximality in both cases.

To obtain a Lagrange word, cut both arms at increasingly distant
non-1 digits, changing those final digits to 2, and join successive
blocks by longer and longer strings of twos. A changed digit
remains a stop for runs of ones. All other 3s in the block retain
their two counts. On an all-ones arm simply put a 2 after an
increasing number of ones. This last operation can affect the
marked height, which converges to the required value. The
uniform bounds on all unmarked positions persist in the joins.
We have proved

$$
 d\in E\cap C
 \quad\Longrightarrow\quad \operatorname{dist}(q_n(d),S)\le4r^{2n}. \tag{3}
$$

## Localization and consequences

The [projection](projection.md) at $p=0$ puts every $d\in D$
within $1/(64\cdot10^9)$ of $C$. Thus a closest point is in $E$.
Apply (3) to it for the upper bound in (1). For the lower bound
use (2) on every Markov value inside $q_n(E)$. Values outside
this window are at least $0.001r^n$ away from $q_n(d)$.
Together with $S\subseteq X\subseteq M$ this proves (1).

In particular the following conditions are equivalent.

1. $D\subseteq C$.
2. $0$ is interior to $C$.
3. $\operatorname{dist}(q_*\pm t,M)=o(t)$ for both signs as $t\downarrow0$.
4. $\operatorname{dist}(q_*\pm t,S)=O(t^2)$ for both signs.

Indeed $0.172r^2>0.025$, so multiplying $D$ by successive powers
of $-r$ covers a punctured neighborhood. Conversely if $r^{2j}d$
belongs to $C$ with $d\in D$, a realizing pair has at least $2j$
initial ones on each side. The sign argument for the linear sum
uses $0.191-r\cdot0.422>0.172r^2$. Stripping those ones preserves
$K$ and gives $d\in C$. This proves the equivalence of 1 and 2.
Equation (1) gives 1 implies 4 with constant $4/(0.025)^2$,
and 4 implies 3. If $\delta=\operatorname{dist}(d,C)>0$ for
some $d\in D$, (1) gives an open gap about each $q_n(d)$ of
radius $r^n(\delta-4r^n)$ whenever positive and $n\ge12$,
contradicting 3. Such gaps would disprove Berstein's inclusion.
Even condition 4 alone would leave smaller gaps possible.

[Replay commands, scope and open questions](experiments.md).
