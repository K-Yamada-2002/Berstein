# Equalities ordered by total digit count

Fix $q=41/10$ or $43/10$. Put $X=X_q$, $s=d(q)$ and $J=[1/4,4/5]$.
For a finite digit word $w$, let $F_w$ prepend its digits,
$Q_w$ be its continuant denominator and $\ell_w=Q_w^{-2}$.
Use the identity and scale one at the empty word. Then
$$
 \ell_{uv}\in[\ell_u\ell_v/4,\ell_u\ell_v],\qquad
 \ell_w/4\le |F_w'|\le\ell_w\quad\text{on }[0,1],
 \qquad 16^{-|w|}\le\ell_w\le 2^{1-|w|}.
$$
These follow from matrix multiplication, determinant of absolute
value one and the Fibonacci lower bound. In particular the scale
is unchanged on reversal. Single-digit images of $J$ have positive
separation and all infinite ternary tails lie in $J$.

## Inputs from the two equalities

Let $\Gamma$ consist of the two outward fractional arms at a
mark of height $q$ in $X$. The following are the exact properties
used from [4.1](../../theory/verified/sharp-pressure-410.md),
[4.3](../2026-12-28-rational-variation/fiber.md) and the
[common paired charts](../2026-12-29-tangencies/pasts.md).

* The mark is a 3, with $x+y=q-3$. Both projections are Ahlfors
  $\delta$-regular, $\delta<s$. If a word in $X$ has marked
  height in $[q-h,q]$, its arms are $O(h)$ from $\Gamma$ for
  all sufficiently small $h$. The mark must again be a 3.
* Starting with finitely many accepted pairs of prefixes, there
  is a common finite strongly connected graph. A vertex prescribes
  which stream emits the next digit. There is at most one outgoing
  edge with a given digit. Every infinite path following an
  entrance gives an element of $\Gamma$ and all elements arise.
  Both streams grow with bounded runs on either one.
  The [full mixing check](../2026-12-28-double-430/mixed.md)
  bounds all other positions strictly below $q$, uniformly even
  after combining the two arms from different witnesses.
* At every cut after an entrance the prefix pair $U,V$ has
  $\ell_U\asymp\ell_V$. Indeed $[V]m_i=\pm C[U]$ at state $i$
  with finitely many invertible residual matrices $m_i$. Here
  brackets denote the product of digit matrices, and $C$ has
  bottom row $(0,10)$. Take norms of bottom rows. This also
  proves comparability on **any** graph segment by prepending
  a fixed access path to its start and using the product bounds.

[orders.py](orders.py) checks the graph features used here.
In particular the graph branches, and from some vertex there
is an infinite continuation using only digits 1 and 2 on both
streams. This last test iteratively prunes vertices with no
remaining outgoing binary digit.

## The exponential rate

Use stream 1 for $U$ and stream 0 for $V$. For $k$ steps in
the common graph following a specified vertex $i$, define
$$
 B_k(i)=\sum_{i\to\cdots}\ell_U^s\ell_V^s,\qquad
 B_k=\max_i B_k(i).
$$
Here $U,V$ count **only the emitted digits**. Each path contributes
once. Strong connectivity and the product estimates imply
$B_k(i)\asymp B_k$ uniformly. To see this take an access bound $D$.
From $i$ use a path of at most $D$ steps to a vertex maximizing
$B_{k-D}$, then a path of length $k-D$ there, and extend to
length $k$ in any prescribed way. The two short pieces have
bounded cost and $B_k\le B_{k-D}B_D$ for $k\ge D$.
Consequently $cB_k B_j\le B_{k+j}\le B_k B_j$ for some $c>0$.
By taking powers and using submultiplicativity this gives
$$
        B_k\asymp \rho^k,\qquad \rho=\lim B_k^{1/k}>0 .
$$
The [polynomial tests](rates.md) give $\rho<1$ and the bounds
in the statement. No aperiodicity is required.

On $\Gamma$ now take prefixes with total length $k$ including
entrances. The sum of $\ell_U^s\ell_V^s$ over these prefix
pairs is also comparable to $\rho^k$ for large $k$. There are
finitely many entrances with lengths independent of $k$, one
suffices for the lower bound, and from each the coding is
deterministic given the two digit streams.

## A different choice of which side to read

The following elementary comparison will let us use an intrinsic
test on **every** bilateral word. Read the arm with smaller current
denominator, choosing the left one in a tie. This keeps their ratio
in $[1/4,4]$. Call this the balanced reading.
For $k=n-1$ let $\mathcal C_n$ be its prefix pairs on $\Gamma$.
The corresponding length-$n$ string is $U^{\rm rev}3V$, with a
specified mark. The mark fixes how to read the pair.

Along the same two infinite streams, any two rules with uniformly
comparable arm scales at total length $k$ give individual prefix
lengths differing by $O(1)$. Indeed if one arm grows by $a$ and
the other shortens by $a$, the first scale decreases by a factor
at most $2^{1-a}$ and the second increases by a factor at least
$2^{a-1}$. The scale ratios cannot both be bounded unless $a$
is bounded. Changing a bounded number of digits at the ends of
the arms in either direction costs bounded multiplicity and a
bounded factor in weight. Thus
$$
              \sum_{(U,V)\in\mathcal C_n}\ell_U^s\ell_V^s
                   \asymp\rho^n.                             \tag{1}
$$
Both arms contain at least $c_0 n$ digits for some $c_0>0$
and large $n$, by the scale bounds and comparability.

## All balanced windows crossing the level

Let $\mathcal W_n$ be balanced pairs of total length $n-1$
occurring at a 3 in $X$ for which
$$
             3+\max F_U(J)+\max F_V(J)\ge q .
$$
Then $\mathcal C_n\subset\mathcal W_n$ and (1) holds with
$\mathcal W_n$ as well. In fact with $h=\ell_U\asymp\ell_V$,
the actual value at the site is at least $q-O(h)$.
By proximity there is a point of $\Gamma$ at distance $O(h)$
in both coordinates. It agrees with each given arm through
all but $O(1)$ of its specified digits. Indeed at first
divergence the separation is at least a fixed multiple of the
scale of the common prefix. If the prefix falls short by $a$
digits this scale is at least $2^{a-1}$ times that of the given
arm. Reading the nearby exact pair for $n-1$ digits gives
a member of $\mathcal C_n$ at bounded editing cost. For example
one may first read it for $|U|,|V|$ digits, which still yields
comparable scales by the bounded changes, and then apply the
two-rule comparison. This proves the upper estimate and also
shows that each arm of a pair in $\mathcal W_n$ starts with
at least $c_1 n$ exact projection digits for some $c_1>0$.
The argument applies verbatim to the reflected reading rule.
