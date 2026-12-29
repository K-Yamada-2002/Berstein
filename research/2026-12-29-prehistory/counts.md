# How many long forbidden words are necessary?

Use the 29 conditions and the two roots in the [statement](README.md).
Consider finite lists of additional digit words of length at least
$D$, excluded on each outward arm after its root. The two arms are
otherwise independent. Require at least one pair of infinite arms.
We may also insist on keeping **all** binary arms (using 1,2).
The ceiling refers to every position except the original central 3.
It does not involve a claim of closure for the central sums.

For small $\epsilon>0$ write
$$
  T=\frac{4\log(1/\epsilon)}{\log\Lambda},\qquad
  \Lambda=19+6\sqrt{10}.
$$
We prove that, for large $D$, the minimum number of additional
words achieving a ceiling at most $b-\epsilon$ satisfies
$$
 m(D,\epsilon)\asymp
       \max\{1,\min(\rho^D/D,\rho^{D-T})\}.                      \tag{3}
$$
All constants are independent of $D,\epsilon$. In particular,
$\rho^{-T}=\epsilon^{4\log\rho/\log\Lambda}$.

## The path measure

With $G$ the reachable graph, [counts.py](counts.py) checks strong
connectivity, a loop, and the presence of all binary continuations
from both roots. Use the adjacency matrix $M$ counting edges.
Let $\rho$ be its Perron root and $v$ a strictly positive right
eigenvector. Give each edge $i\to j$ probability $v_j/(\rho v_i)$.
A path of length $t$ has probability between constant multiples
of $\rho^{-t}$, uniformly in its starting state. Each specified word
gives at most one path per starting state. The total number of
$t$-words from any state is therefore $O(\rho^t)$. For counting
blocks anywhere we can use the stationary chain, whose initial
law has all positive entries. In particular a legal digit word
of length $D$ has stationary probability at least $c\rho^{-D}$.

The minimum and maximum of the entry ratios of
$M^{120}\mathbf1$ to $M^{119}\mathbf1$ enclose $\rho$, by pairing
with the positive left eigenvector. The [numerical bounds](counts.json)
use integers and fractions. Reduce the logarithm arguments to
$[1,2]$ and bound the remaining tail of
$2\sum z^{2j+1}/(2j+1)$, $z=(x-1)/(x+1)$, by a geometric series.

## Extending a prescribed prefix

Let $m$ words of length at least $D$ be forbidden. For a lower
bound, shorten each to its first $D$ digits, which is a stronger
prohibition. Start from any legal prefix of length $t<D$.
There is a positive constant $c$ depending only on the graph
such that this prefix has an infinite avoiding extension whenever
$$
           m\le c\min(\rho^D/D,\rho^{D-t}).                      \tag{4}
$$

Let $F_j$ be the probability that the first $j$ additional digits
give no hit so far. For $0\le j<D$ a hit ending at additional
digit $u$ needs $u\ge D-t$ and prescribes $u$ new digits for
one of the $m$ words. Thus $F_j\ge1-Cm\rho^{t-D}\ge1/2$
by summing the geometric series. For $j\ge D$ a first hit at $j$
requires survival up to $j-D$ and then a prescribed word from
its terminal state. Hence
$$
        F_j\ge F_{j-1}-C m\rho^{-D}F_{j-D}.
$$
For $D\ge2$ induction gives $F_j\ge(1-1/D)F_{j-1}$ for $j\ge D$.
Indeed the ratio $F_{j-D}/F_{j-1}$ is at most
$2(1-1/D)^{1-D}\le2\exp(1)$ using the initial estimates for
indices below $D$. Choose $c$ small enough for both estimates.
Every finite length is possible, so compactness gives an infinite path.

## A witness above the proposed ceiling

Start after the second root at 32 with
$$
                     (P^*)^j A^*\,3\,B P^j .                    \tag{5}
$$
Here $*$ denotes reversal. This path is legal, with both repeated
parts loops, by the [finite check](counts.py). Its length is
$t=31+8j$. The displayed 3 is at a noncentral position. Regardless
of its continuations, the height there is at least
$b-C_0\Lambda^{-2j}$. Indeed the two continuations towards and
away from the center agree with the maximizing fractions through
$A P^j,B P^j$. The denominator formula for $P^j$ in the
[peak proof](proof.md) bounds both cylinder lengths as asserted.

Take the least $j\ge0$ with $C_0\Lambda^{-2j}<\epsilon$.
Then $t=T+O(1)$. If $t<D$, apply (4) to this prefix and
independently to the empty prefix at the other root. This proves
the lower bound up to constants. If $t\ge D$ the right side of
(3) is bounded. At least one deletion is necessary, since (5)
works with no deletions for arbitrary $j$. This completes the
lower bound without any assumption on the position of a deleted
word relative to the peak.

## Two upper bounds

**Concentrate at the peak.** From (2) of the [peak proof](proof.md),
choose $N=T-O(1)$ rounded down so the two indicated guards
decrease the ceiling by at least $\epsilon$. Both have length
$11+N$ and are literal bans for large $N$. If shorter than $D$,
enumerate their legal right extensions to total length $D$.
Every occurrence along an infinite arm has such an extension.
The two groups use at most $C\max(1,\rho^{D-T})$ words.
Every banned word contains a 3.

**Make every surviving arm binary.** This is related to classical
unavoidable sets and decycling in word graphs, for example
[Mykkeltveit's construction for de Bruijn graphs](https://www.sciencedirect.com/science/article/pii/0095895672900068).
We give the needed estimate for this graph directly.

Let $p=\lfloor D/4\rfloor$, $h=D-2p$. Mark a word of length $D$
if the $h$-block starting at offset $p$ is lexicographically
minimal among those starting at offsets $0,\ldots,2p$. Ties
are included. Every infinite word has infinitely many marked
windows. Consider the least $h$-word recurring infinitely often.
After all smaller blocks have disappeared, sufficiently late
occurrences can serve as the middle block.

There are $O(\rho^D/D)$ legal marked words. For a strict minimum,
two marked centers are more than $p$ apart when both minima are
strict. Stationarity gives probability at most $1/(p+1)$. For
a tie at separation $u$ with $1\le u\le p$, the union of the two
blocks has length $h+u$ and is determined by the first $u$ letters.
There are $O(\rho^u)$ such choices and each prescribed segment
has probability $O(\rho^{-h-u})$. Summing gives $O(p\rho^{-h})$,
and the lower bound on the stationary probability of a word now
gives the required count.

Forbid only the marked words containing a 3. Also forbid words
consisting of a 3 followed by $D-1$ binary digits.
The latter cost is at most $2^{D-1}=O(\rho^D/D)$ since $\rho>2$.
A surviving infinite arm has arbitrarily late all-binary marked
windows. Each forces all digits back to its root to be binary,
by the second prohibition. Conversely all binary arms survive.
Their noncentral heights are below 4 away from the fixed stems
and below 4.135 inside the stems. This gives the other upper
bound for small $\epsilon$, proving (3).

The two estimates address different uses of the extra words.
The second construction keeps no occurrences of 3 outside the
fixed part and does not furnish an interval by the existing table.
