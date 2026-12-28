# Exponentially small corrections for an interval of blocks

Use [the block measures](matrix.md). For now allow prescribed
successive block lengths $l_i\ge b$ and write $v_i$ for the
block values. The integration measure is $\prod_i\mu_{l_i}$.
When working at $s=s_0=d(t)$, the lengths need no upper bound.
For a complex perturbation use $b\le l_i\le2b$ and write
$s=s_0+\zeta$. We allow in addition a real observable $f$
depending on $h\le b$ consecutive digits with $|f|\le1$, with
complex parameter $u$. Denote by $\Phi(w)$ its sum over all
occurrences of full length-$h$ windows contained in $w$.
By no perturbation we mean $\zeta=u=0$.

For a nonempty consecutive interval $I$ of blocks let $w_I$
be their concatenation. Define
$$
       W_I=1_{\mathcal V(t)}(w_I)\,
          \frac{\ell_{w_I}^{s}\exp(u\Phi(w_I))}
                       {\prod_{i\in I}\ell_{v_i}^{s_0}} .
$$
Write $a_i=W_{\{i\}}$. On a link between $v_i,v_{i+1}$ use
$$
 K_i=1_{\mathcal V(t)}(v_i v_{i+1})
 (1+\rho_{v_i}x_{v_{i+1}})^{-2s}
 \exp\!\big(u(\Phi(v_i v_{i+1})-\Phi(v_i)-\Phi(v_{i+1}))\big).
$$
In particular $W_{\{i,i+1\}}=a_i K_i a_{i+1}$. We may take
$b(|\zeta|+|u|)\le1$, so $|a_i|,|K_i|\le C$ in all cases.
Every occurrence of the observable lies within one block
or crosses just one link.

A set $S$ of internal cuts partitions $I$ into intervals $J$.
Put
$$
 F_I(S)=\prod_{j\in S}K_j\prod_{J}W_J,\qquad
 D_I=\sum_S(-1)^{|S|}F_I(S).                                    \tag{7}
$$
Then $D_{\{i\}}=a_i$, the two-block term is zero, and
$$
             W_I=\sum_S\prod_{j\in S}K_j\prod_{J} D_J.           \tag{8}
$$
Indeed each nonempty final cut set has alternating coefficient
zero, by summing over which of its cuts were taken first. We
prove for $k=|I|\ge3$, uniformly in the lengths as above,
$$
   \|D_I\|_{L^1(\prod\mu_{l_i})}+
   \|D_I\|_{L^2(\prod\mu_{l_i})}\le C e^{-c b k} .              \tag{9}
$$

## 1. What can couple several blocks?

For a consecutive interval $J=[i,j]$ of length at least 3,
call it a failure if $w_J$ fails the minimum test but both
words obtained by deleting one entire end block pass.
Use $A_J$ for its indicator. By factoriality and finite
descent every failing word of blocks has either a failing
link or such a failure inside it. Define also the number
$$
 L_J=s\left(\log\ell_{w_J}-\log\ell_{w_{[i+1,j]}}
                -\log\ell_{w_{[i,j-1]}}
                +\log\ell_{w_{[i+1,j-1]}}\right).
$$
From the continuant product identity,
$|L_J|\le C 2^{-b(|J|-2)}$: the two log differences involving
the first block see continuations agreeing throughout the
intervening blocks. With $B_J=e^{L_J}-1$ this gives the same
bound on $|B_J|$. Telescoping both ends of the intervals gives
$$
   F_I(S)=\left(\prod_i a_i\prod_{j\ {\rm internal}} K_j\right)
     \prod_{\substack{J\subset I,\ |J|\ge3\\
                       S\text{ avoids the interior links of }J}}
                   (1-A_J)(1+B_J).                             \tag{10}
$$
For a failed internal link the whole expression vanishes.
Otherwise the factors involving $A_J$ impose exactly the tests
inside each segment. The log scale terms at lengths one and
two are already in the prefactor.

## 2. Cost of one failure

For $k=|J|\ge3$,
$$
               \int A_J\,d\!\prod_{i\in J}\mu_{l_i}
                         \le C^k e^{-c_0 b(k-2)} .             \tag{11}
$$
We give details for arbitrary long end blocks. At a failing
site delete the opposite end block, retaining the site.
If $p$ digits separate the site and the removed block, the
minimum on the **full** word is in $(t,t+2^{1-p}]$, since
the shorter word passed. In the first block we can take
$p$ at least the total length $m$ of the interior blocks
plus the distance from the site to the inner edge of the
first block. Likewise in the last block. In an interior block
take the farther end, giving $p\ge(m-1)/2$.

For a fixed site use $p$ adjacent digits in that direction,
fixing the other contributions. An interval of length $2^{1-p}$
for this one contribution costs at most $C^k 2^{-Dp}$ in
product weight. Here the $p$ digits need not themselves pass
a joint word test. Split the end blocks at the required cuts,
using factoriality and submultiplicativity. Stop within the
$p$ digits at first scale $\le2^{1-p}$. The stopped intervals
have disjoint interiors and lengths comparable to $2^{1-p}$.
Only boundedly many can meet the indicated interval. For each
stop the product of its piece weights is at most $4^k$ times
its own weight, by the lower product inequality. The unexamined
pieces sum by (2) of [the matrix proof](matrix.md), at a cost
$C^k$. The minimum uses a terminal argument fixed by the other
digits and parity, so this estimate applies. Summing the
remaining fixed fragments costs at most another $C^k$.
Summing geometrically from the two ends and using
$m2^{-D(m-1)/2}$ for the interior proves (11), since
$m\ge b(k-2)$.

## 3. A cover of the internal links

For a fixed word expand only the factors $1+B_J$ in (10).
For each chosen family of $B$ terms, the alternating sum over
cuts in (7) vanishes unless its intervals together with the
actual failing intervals cover all internal links. Otherwise
toggling an uncovered cut pairs equal terms with opposite signs.
In absolute value the sum for that family costs at most $C^k$
times the product of its selected $|B_J|$. There is **no**
factor exponential in the number of failing intervals.

From every such cover choose disjoint intervals of total block
length at least $k/3$: repeatedly take one of maximum length
and remove everything meeting it. Each removed collection lies
in its triple enlargement, and the original intervals covered
all blocks. The number of possible disjoint lists with the two
types specified is at most $C^k$, for instance by marking
beginnings and ends. On the selected failure intervals require
$A_J=1$ and on the selected $B$ intervals keep $|B_J|$. All
other $B$ terms may now be summed unrestricted at cost
$$
        \prod_J(1+|B_J|)\le\exp(Ck2^{-b}).
$$
Integration on disjoint intervals factors. Use (11) or the
bound on $|B_J|$ there and (2) elsewhere. Since
$|J|-2\ge |J|/3$ on these intervals, the result is
$C^k e^{-c_2 b k}$. Take $b$ large and reduce the exponent.
Finally $|D_I|\le C^k$ directly by submultiplicativity in
(7), so we have also the $L^2$ bound with a smaller exponent.
This proves (9).

## 4. A circle of blocks

Take $k\ge3$ blocks in cyclic order. With $w$ their concatenation,
define the circular weight relative to the product measure by
$$
 W^\circ=1_{\{H(w)\le t\}} e^{-s\lambda(w)+u\Phi^\circ(w)}
                      \Big/\prod_i\ell_{v_i}^{s_0}
$$
using the cyclic observable. The following sum over nonempty
subsets of the $k$ links approximates it:
$$
 \begin{aligned}
 \widetilde W^\circ
   &=\sum_{S\ne\varnothing}(-1)^{|S|+1}
                   \prod_{j\in S}K_j\prod_{J}W_J\\
   &=\sum_{S\ne\varnothing}\prod_{j\in S}K_j\prod_{J}D_J,
 \qquad
 \int |W^\circ-\widetilde W^\circ|\,d\!\prod_i\mu_{l_i}
                         \le C e^{-c b k}.                    \tag{12}
 \end{aligned}
$$
With one cut the resulting segment is the full circle read
starting just after that cut, as a linear word. In the second
sum, expanding each $D_J$ gives coefficient
$\sum_{j=1}^m\binom mj(-1)^{m-j}=(-1)^{m+1}$ for a final
set of $m\ge1$ cuts.

For the estimate, define an uncut product by the right side of
(10) on the circle with all $k$ links and every oriented interval
of length 3 through $k$, allowing all $k$ starts. Its difference
from the first sum in (12) is the alternating sum including the
empty cut set. The same cancellation and disjoint selection as
in Section 3 applies to this circle. For any nonempty cuts, the
intervals avoiding them internally are precisely the subintervals
of the cut segments. The possible disjoint lists on the circle
still number at most $C^k$, and every interval uses each of its
blocks only once. Thus this difference has the stated bound.

The multiplicative error in replacing the uncut scale factors
by $e^{-s\lambda(w)}/\prod_i\ell_{v_i}^{s_0}$ is
$\exp(O(k2^{-b(k-1)}))$. Indeed the cyclic derivative is the
product of each block derivative evaluated on the infinite
periodic continuation after that block. The sum of the log
differences $L_J$ starting there, with the one- and two-block
terms, uses the same continuation truncated after the next
$k-1$ blocks. The observable is exact. Since the absolute
weights without tests are at most $C^k$, the integrated error
is acceptable.

Actual height at most $t$ implies all the interval tests. If
all tests pass but some actual site exceeds $t$, read the $k$
blocks in a window starting $\lfloor(k-1)/2\rfloor$ blocks
before its block. The minimum at that site is at most $t$,
and is within $C2^{-p}$ of $t$, where
$p=b\lfloor(k-1)/2\rfloor$ plus the smaller distance to the
ends of its own block. Use the same interval estimate as in
Section 2 on $p$ consecutive digits to one side. Summing over
the sites of one block costs at most a constant times the first
term of a geometric series, even for arbitrary block length.
This bounds the integrated cost by $C^k k2^{-Db\lfloor(k-1)/2\rfloor}$
and completes (12).
