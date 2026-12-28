# Order of the dimension drop at an upper gap

Throughout, $S$ is the support of variation of the one-sided
dimension $d$. Write $f(r)\asymp_t h(r)$ if their ratio stays
between positive constants depending on $t$ as $r\downarrow0$.

**Left endpoints.** If $t\in S\cap(4.082,4.4)$ and $(t,t+g)$
misses $S$ for some $g>0$, then
$$
               d(t)-d(t-r)\asymp_t r^{2d(t)}.                 \tag{1}
$$
This holds on the entire stated range, without an ordered exit
assumption. In particular $d$ is constant on the immediate right
and has derivative zero at $t$.

**Right endpoints.** If $t\in[4.1,4.52]$ and $(t-g,t)$ misses
$S$, then for all small $r>0$
$$
              0\le d(t+r)-d(t)\ll_t r^{2d(t)-.06}.             \tag{2}
$$
On the split ranges one can replace $r^{-.06}$ by
$$
  \exp\!\left(\frac{\log^2(1+\log(1/r))}{\log 3}
              +O_t(1+\log(1+\log(1/r)))\right).
$$
In particular **$d'(t)=0$ at every endpoint of a gap of $S$
in the target**, even if the corresponding interval contains
Markov or Lagrange values. For (2), shrink $g$ if necessary and
take it fixed as a function of $t$. We can take $t<4.4$ by the
[upper inclusion](middle.md). The [grid-pressure estimate](../../theory/verified/grid-pressure.md)
gives
$$
 d(t+r)-d(t)\ll r^{2d(t+r)} N_r(D_t(r)).
$$
Use [the global form](middle.md) of the local bound, or the
[sharper one](README.md#theorem) on the split ranges, and
$d(t+r)\ge d(t)>11/20$. Continuity gives constancy up to the
endpoint on the missing side. This proves (2) and the derivative
claim subject to (1). The previous grid result already gave a
subpower factor for a right endpoint of an actual gap of $M$.

## Upper bound in (1) using only the principal component

Put $s=d(t)$ and choose the [frozen graph](corners.md#a-frozen-principal-component)
$P\subset X_t$ of dimension $s$. In
[the word estimate](../../theory/verified/grid-pressure.md#6-the-near-height-witness-cover-controls-the-pressure-difference)
use **only** length-$n$ words of $P$ in the larger shift, choosing
extensions within $P$. Their weight sum at $s$ is at least 1
by the [dimension criterion](../2026-12-28-components/support.md#1-dimension-facts).
Every site of height above $t-r$ belongs to the bounded number
of radius-$r$ balls given by (1) in [the graph proof](corners.md).
Each gives a bounded number of stopped pairs by disjointness,
at scale $r$. The smaller threshold uses the original language
of words with some extension obeying the bound $t-r$ **on the
word**. Its uniform estimate is unchanged.

Explicitly let $h=O(1+\log(1/r))$ bound both stop lengths.
If a high site occurs at least $h$ digits from each end, its
two stopped words and central digit cost $O_t(r^{2s})$ in
weight. Summing with the two remaining pieces costs
$O_t(nr^{2s})$. Otherwise the internal $n-2h$ letters obey
the smaller threshold. Their length-sum at $d(t-r)$ is bounded,
and the two exterior sums at $s$ are bounded too. Hence
$$
            1\le C_t n r^{2s}
                  + C_t 2^{(1-n+2h)(s-d(t-r))}.
$$
Taking $n=\lfloor(2C_t r^{2s})^{-1}\rfloor$ proves the upper
bound. This step requires no information about paths with an
end outside $P$.

## Avoiding one prescribed path

We give a direct bound to avoid a loss of $\log(1/r)$ in the
other direction. Label each edge by the central digit, and
assign a path $W$ of length $m$ weight $p(W)=Q(W)^{-2s}$
using its labels. Products of weights of two or three consecutive
pieces are comparable to the weight of the whole, with constants
independent of lengths, by the continuant inequalities.

The total weight of all paths in $P$ of length $n$ is between
1 and a fixed constant. The lower bound was just used. For the
upper bound use the uniform grid sum at $t$ and the bounded
multiplicity of a fixed label word in the overlap graph. For all
sufficiently large $n$, the weight sum between **any prescribed
vertices** is bounded below by a fixed positive number as well.
Indeed $P$ is strongly connected with a loop of length one at
the constant 2 vertex. Choose $b$ such that any pair of vertices
can be joined in $b$ steps through that vertex. Pad every path
of length $n-2b$ at both ends by such connectors. The resulting
paths are distinct and lose only a constant factor of weight.

Fix a prescribed path $W$ in $P$ of length $m$ and write
$p=p(W)$. In a block of length $3m$, with endpoints fixed,
choose paths with probability proportional to weight. Let $Z$
count copies of $W$ starting at offsets $m,m+1,\ldots,2m-1$.
For $m$ sufficiently large the weight bounds at the two ends
give
$$
                         \mathbb E Z\asymp_t mp .
$$
Two copies at distance $j$, $1\le j<m$, are either inconsistent
or prescribe one path of length $m+j$, of weight at most
$p\,2^{(1-j)s}$, using $Q_j^{-2}\le2^{1-j}$. Hence
$\mathbb E Z^2\ll_t mp$ by summing the geometric series.
Cauchy–Schwarz gives $\Pr(Z>0)\gg_t mp$. These estimates are
uniform in the endpoints and the prescribed path.

Weight all paths of length $n$ proportionally to their weights.
Conditional on the rest of the path and the block endpoints,
the law inside a block is comparable to the above law with
constants independent of $m,n$, by the two joins. Applying
the probability bound successively to disjoint blocks of length
$3m$ gives
$$
 \sum_{\substack{\text{length }n\text{ paths in }P\\
                   \text{avoiding }W}}p(\text{path})
       \le C_t (1-c_t mp)^{\lfloor n/(3m)\rfloor}.
$$
In particular the exponential rate at $s$ is at most
$-c_t p/3$. Since $Q_n^2\le16^n$, decreasing the exponent from
$s$ to $s-c_t p/(6\log16)$ leaves the rate negative. The
one-sided projection of paths in $P$ avoiding $W$ therefore has
dimension at most this smaller exponent.

## A path of the required weight

Take a maximizing bilateral path in $P$ with central height $t$.
Stop its two outward arms when their respective scales first
reach at most $r/4$. Both are in $(r/64,r/4]$. The path segment
$W$ labeled by these two words (left reversed) and their central
digit has $p(W)\asymp_t r^{2s}$, and its length goes to infinity.
Every occurrence forces a height above $t-r$, since the two
fractions change by at most $r/4$ each. Thus paths of $X_{t-r}$
avoid this segment. They belong to $Y$, and their positive ends
eventually stay in a single component. In $P$ the bound just
proved applies. In all other components the dimension is bounded
strictly below $s$ by a fixed amount. Countably many choices
of the initial segment preserve this upper bound on Hausdorff
dimension. We get $d(t-r)\le s-c'_t r^{2s}$, completing (1).

Neither this power law nor the zero derivative excludes a
plateau. For example (1) requires change on only the side of
the left endpoint exterior to a putative plateau. We do not
deduce a matching lower bound in (2).
