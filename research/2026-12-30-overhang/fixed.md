# The same past on both sides, at every prescribed depth

Keep **one fixed** projection $x+y$ of $C^2$ from [the charts](charts.md).
This uses the same realizable past $r_*$ and the same width on both
sides. Let $J\ge0$ be an integer and $D\ge2048(J+1)$ an integer.
There exists a target $z$ missing from $C+C$, with $.08<z/2<.085$,
for which at least
$$
                       \frac{D}{1024(J+1)}
$$
distinct pairs at exactly step $D$ pass [both tests](counts.md)
and survive $J$ more steps. The first-axis prefixes are all
distinct and the second-axis prefixes are all distinct. The
target can be chosen to converge to the $H$ of row 1 as $D$
increases.

This excludes a uniform sufficient criterion testing only these
counts with a threshold $o(D/(1+J))$. There is no assertion that
an additional recurrence condition could not work.

## 1. A nested sequence of actual gaps

As before, let $\epsilon=10^{-14}$. Set $h_{-1}=H_1-\epsilon$
and $W_{-1}=1$, where $H_i$ is the row $i$ sum. The starting
distance to $C+C$ is $\epsilon$ by isolation. Work from the
inside out with indices $j=0,\ldots,k$. Write $i_j$ for the
choice of row, and subscript its parameters by $i_j$. Let
$$
 \begin{aligned}
 m_0&=J+6,\qquad t_j=\tau^{m_j},\qquad q_j=\lambda_{i_j} t_j,\\
 h_j&=H_{i_j}+q_j h_{j-1}, \qquad W_j=q_j W_{j-1}.
 \end{aligned}
$$
For $j\ge1$ take $m_j$ to be the smallest nonnegative integer
for which
$$
                 t_j\le \epsilon\,2^{-j-8}W_{j-1},           \tag{16}
$$
allowing a final increase in $m_k$. The inequality also holds
for $j=0$. Thus $0<h_j<.18$, and all $m_j\ge1$.
The two coordinate words at layer $j$ are
$P_{i_j}B^{m_j},Q_{i_j}B^{m_j}$ in either order. Call the
two-coordinate maps $S_j$ with the order understood. For any
$z=(x,y)$ in the unit square, with $\Sigma z=x+y$,
$$
   \big|\Sigma S_j z-H_{i_j}-q_j\Sigma z\big|\le 2q_j t_j.    \tag{17}
$$
This follows immediately from $|g|,|d|<1/2$. For nested
products the total error in units of $W_k$ is bounded by
$$
                  \sum_{j=0}^k 2t_j/W_{j-1}\le\epsilon/64.    \tag{18}
$$

We claim $\operatorname{dist}(h_k,C+C)\ge\epsilon W_k/2$.
If a sum is closer, work backwards. At stage $j$ its distance
from $h_j$ is at most $(1/2+1/64)\epsilon W_j$ by (17) after
undoing the already forced layers. Thus it is within $10^{-12}$
of $H_{i_j}$, forcing one of the two orders. The excess over
that sum of minima is below $.19q_j$. Each remaining coordinate
before stripping $B^{m_j}$ is below $.19(3/2)t_j<t_j$ by the
two explicit maps. Thus those digits are also forced. Dividing
by $q_j$ costs at most the corresponding term in (18) in relative
units. Continuing contradicts the initial distance $\epsilon$.
Conversely an actual pair at $H_1$ lifted along any choices has
sum within $2\epsilon W_k$ by (18).

## 2. The splits

Choose any of the $2^k$ orders at layers $k$ down through 1,
then take the displayed order at layer 0. Up to and including
layer 0 the target is strictly inside the sum hull. Indeed
by (17) and (18) its offset from the sum of the two lower ends
in units of $W_k$ differs from $h_{-1}$ by at most $\epsilon/64$.
Each individual map at a layer has derivative between
$q_j\exp(-2t_j)$ and $q_j\exp(2t_j)$, so on composition the two
widths in the same units differ from one by less than
$10^{-12}$. The analogous statements ending at layer 1 use
$h_0$ and units $W_k/W_0$, with the height error bounded by
$\epsilon W_0/64$. In particular the residual height there
differs from $H_{i_0}$ by less than $10^{-12}$.

Set $n=\sum_{j=1}^k (|P_{i_j}|+4m_j)$, the number of digits
on either arm outside layer 0. The argument in
[the split calculation](counts.md#split-positions-near-a-completed-block)
uses only the near equality of the completed widths, the
large width ratio before the last two digits and the stated
error tolerance. Here the log derivative oscillation before
the final $B$ is bounded by
$4\sum_{j=1}^k t_j+4t_1/\tau<10^{-10}$.
The $90$-fold comparison before the last two digits therefore
still gives more than 80. Hence the tree reaches $(n-1,n-1)$
as in that calculation. With the prescribed next row, all pairs
at $2n+r$ pass the two tests. For $r=4,5,6,7$, a further $J$
splits cannot use up layer 0 on either side, since its length
is at least $8+4(J+6)$ and at most $r+1+J$ digits after $n$
are needed per side. All the ancestors of the indicated hulls
contain the target. Orders already chosen differ on both axes
before the end of the outside layers.

## 3. Hitting the requested integer

Take $k=\lfloor\log_2(D/(512(J+1)))\rfloor\ge2$.
Take $r\in\{4,5,6,7\}$ congruent to $D$ modulo 4 and choose
$i_0=3$ for $r=4$, $i_0=2$ otherwise. For $j=2,\ldots,k$
use row 1. At $j=1$ choose between rows 1 and 2 so
$2n+r\equiv D\bmod 8$. This is possible since the lengths
differ by two and all repetitions contribute multiples of eight.

Before padding, put $p_j=\log_\tau W_j$. Then $p_0\le J+9$.
By minimality in (16), using $\epsilon>\tau^5$ and $2^{-1}>\tau$,
$$
 m_j\le p_{j-1}+j+14,\qquad p_j\le2p_{j-1}+j+17 .
$$
Here $\lambda_i>\tau^3$. Summation gives $p_k\le (J+28)2^k$.
Consequently $2n+r\le16k+8p_k+7\le256(J+1)2^k\le D/2$.
Increase $m_k$ by $(D-2n-r)/8$. This preserves (16), achieves
the requested step, and makes $h_k\to H_1$ since $i_k=1$.
All $h_k/2$ are between .08 and .085 by the bounds on $H_1$
(or directly using $H_1<.164$). Finally
$2^k>D/(1024(J+1))$, as required.
