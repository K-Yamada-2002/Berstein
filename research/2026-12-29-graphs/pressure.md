# Pressure of the two labelled graphs

Keep the [window notation](windows.md) and [presentation](graph.md).
We show that
$$
                 s-d(Y_-)\ll h,\qquad d(Y_+)-s\ll h .           \tag{2}
$$
All weights are at $s$. For a shift $Y$ let $Z_m(Y,s)$ be the sum
of the weights of its length-$m$ words, including $Z_0=1$.
We only count distinct labels. We use the [uniform estimates](../2026-12-29-loss/bounds.md)
on pieces safe at their own positions and on protected words.
The first gives a bound $C$ at every length for words admitting
some bilateral ternary extension with heights $\le q$ at the
positions inside the word. All occurrences in $X$ qualify.

## Local bounds independent of $L$

For each fixed $A>0$ one has
$$
             Z_j(Y_+,s)=O_A(1) \qquad (0\le j\le AL).          \tag{3}
$$
Indeed a high site (height $>q$) has a $D_u$ window as shown
in [the graph argument](graph.md#every-high-site-in-the-outer-graph).
Hence each arm starts with at least $e L/4-b$ digits of a
projection of $\Gamma$. For every $k$ the sum of weights of the
length-$k$ projected prefixes is at most
$C' 2^{-k(s-\delta)}$. The sum at $\delta$ is bounded because
each cylinder contains a projection point around which a ball of
radius comparable to its scale meets the projection only inside
that cylinder. Apply Ahlfors lower regularity in the disjoint
cylinders, as in the [inner estimate](../2026-12-29-loss/bounds.md#inner-approximation).

Choose a realizing path for each length-$j$ label. If there
is no high site in the label use the first uniform estimate.
Otherwise at the first high position at least one side within
the label has length $\ge(j-1)/2$. On that side keep $k$
digits with $k=\lfloor a j\rfloor$ for a small fixed $a=a(A)>0$.
For all large $j$ with $j\le AL$ this is within the exact
projected prefix. Separating these digits and the high 3
leaves a preceding word safe at all its own positions and an
unexamined suffix of length $<j$. Thus for $Z_j=Z_j(Y_+,s)$,
$$
            Z_j\le C+C'' j2^{-k(s-\delta)}\max_{i<j} Z_i .
$$
Choose a fixed threshold after which the multiplier is $<1/2$.
For shorter words use $3^j$. This proves (3).

## Cost of simultaneous occurrences

Consider a selected word $B\in\mathcal B_+$ together with a
**different** site of type $D_u$ at distance at most $40L$
from its center. This site cannot be inside $B$ except possibly
in its $b$ end positions. Indeed its height is at least $q-2u$,
contradicting the uniform noncentral guard there. Use the arm of
$D_u$ pointing away from the center of $B$. At most $b$ digits of
this arm can intersect $B$. Its possible strings have number
$O(u^{-\delta})$ and individual weight $O(u^s)$, also after
deleting the bounded overlap. Take the smallest interval
containing $B$, this arm and the extra 3. Sum the weights of its
possible labels with both distinguished positions and the
indicated choices of $B$ and of the $D_u$ word. Only the outward
arm must be present in this count, so no factor for completing
another half is required. Even counting each possible full
$D_u$ word separately gives the claimed estimate.

For any given offset and $B$, the intervening gap, if present,
has a specified length at most $40L$, hence weight sum $O(1)$
by (3) or by the uniform estimate for $X$. By the product bound,
the sum over these marked intervals in either $Y_+$ or $X$ is
$$
                O(L v^P u^{s-\delta})=o(h).                    \tag{4}
$$
Here $B$ need only occur as a string with its distinguished
position, regardless of its role in a particular path. All
these marked intervals have length at most $50L$. The sum for
a lone member of $D_r$ with its center is $O(h)$.

## Inner graph

It suffices to include all sequences of $X$ with the following
two properties.

* No $D_r$ occurs.
* For every $D_v$ center, no distinct $D_u$ center is within
  $40L$ of it.

In such a sequence choose **every** $D_v$ center. Each is also
a $D_u$ center. Continuing the test gives an inner listed word
because there is no $D_r$ and every window occurs in $X$.
The separation ensures the required lengths of ordinary intervals.
No rejected word occurs. A $D_u$ test ending in one of the two
added ends or the adjacent $24L$ digits of an ordinary interval
would have its center within $40L$ of a selected center.
It cannot be the selected center itself, since the whole test
lies in the enlarged interval. Rule 3 holds since any $D_v$ center
has been selected. This proves the claimed sufficiency.

In $X$, every violation of these two conditions supplies either
a $D_r$ window or an interval counted in (4). To get a lower
pressure bound, use the protected words of a single length
$N=\lfloor\lambda/h\rfloor+O(1)$ of total weight at least $c_0>0$.
Here $\lambda>0$ is small and fixed. These words remain strictly
below $q$ at their own positions for all ternary exteriors.
Discard those containing a possible witness interval entirely
within the word. Its two complementary pieces are labels in $X$
with bounded weight sums at the specified lengths. Thus this
costs $O(Nh)$ by summing the weights of witnesses and then
placing their initial site. No factor for the varying lengths
of the witnesses is needed. Make the cost less than $c_0/4$.

If a witness crosses a new join, a $D_r$ or $D_v$ center is within
$50L$ of an end of a word. One complete arm from that center stays
in that word. It supplies a projected prefix of length at least
$\lfloor cL/5\rfloor$ for large $L$. Remove all words with such
a prefix contained on either side of any potential center in
the first or last $50L$ positions. The prefix bound and the two
complementary pieces give cost $O(L 2^{-(s-\delta)cL/5})=o(1)$.
Any bilateral concatenation of the remaining protected words
lies in $X$ and meets both conditions. This also proves
nonemptiness of $Y_-$. By the fixed block length and lower
product bound the pressure at $s$ of $Y_-$ is at least
$N^{-1}\log(4^{-s}c_0/2)$.

## Outer graph

Take a length-$N$ word of $Y_+$, $N>120L$, with one realizing
path. Ignore the first and last $60L$ positions and look for the
first high site in the middle. If there is none, the middle
has total weight bounded by the uniform estimate and both ends
by (3). Otherwise its first high site has a $D_r$ witness or a
witness as in (4), using the high-site alternative of the graph.
The whole witness fits in the word. Any prefix before the
witness splits into at most $60L$ positions of the initial end,
of bounded weight sum by (3), and sites already known to be
safe. The second part also has bounded weight sum. For given
suffix length $i$ after the witness and given witness data, its
starting position is determined. Summing gives
$$
              Z_N\le C_1 + C_2 h\sum_{0\le i<N} Z_i .
$$
Increase $C_1$ to include $N\le120L$ by (3). Induction gives
$Z_N\le C_1(1+C_2h)^N$. The pressure at $s$ of $Y_+$ is at
most $\log(1+C_2h)$.

In both directions [the elementary pressure slope
bound](../2026-12-29-loss/bounds.md) now gives (2).
