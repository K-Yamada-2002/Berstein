# Counting nearby rational matrices by their relative matrix

Keep the notation of [the density criterion](density.md).
Here is a stronger depth bound which does not require additional
spectral input. We give it separately since the underlying finite
test is unchanged. Write $h=m^{-\rho}$ and let $U_h(g)$ be the
number of pairs of stopped prefixes passing the interval test.
Both vertices are fixed at $i$. The prefix test in (5) is
$U_h>0$. Write $\mathbb P_m$ for the uniform law on
$\mathcal H_m\cap B_R$.

**Claim.** For fixed $0<R<1/8$ and $\epsilon>0$, some $e>0$
works for every fixed $0<\rho\le4/3+e$. In fact, except on a
set of $\mathbb P_m$-probability $O_R(m^{-\delta})$ one has
$$
       U_h=0\quad\text{or}\quad
       h^{-(2d-1)+\epsilon}\le U_h\le h^{-(2d-1)-\epsilon}.      \tag{8}
$$
Moreover (5) applies in this whole range, with a possibly different
positive power in its error. Exponents can depend on $\rho$.
Thus in testing (H) one can replace the test of at least one
prefix pair by the test of the two bounds in (8). This includes
resolutions strictly finer than $m^{-4/3}$, the inverse cube root
of the order of magnitude of the sample size up to $m^{o(1)}$.
Nothing in (8) asserts an exact infinite intersection for a given
matrix.

## An elementary second moment

Use maximum entry distance on compact subsets of $G$. Set $n=m^4$.
In any one fixed compact set $Q$ the number of ordered pairs from
$\mathcal H_m$ at distance at most $h\in(0,1]$ is
$$
                     \ll_Q n^{o(1)}(n^2h^3+n).                   \tag{9}
$$
To prove it write the matrices as $A/\sqrt n,B/\sqrt n$.
Let $q$ be the gcd of the entries of $(\operatorname{adj} A)B$.
Then $q\mid n$ by taking determinants, and
$$
      A^{-1}B=P/D,\qquad D=n/q,\qquad
      P\text{ integral primitive},\quad\det P=D^2 .
$$
The relative matrix is $O_Q(h)$ from identity. Write
$P=\left(\begin{smallmatrix}D+u&b\\c&D+t-u\end{smallmatrix}\right)$.
Then
$$
        |u|,|b|,|c|\ll D h,\qquad
              bc=D t+u(t-u),\qquad |t|\ll D h^2 .
$$
For the last bound use $\det(P-DI)=-Dt$. For given $u,t$ with
nonzero right side the divisor bound gives $n^{o(1)}$ choices of
$b,c$. For a fixed $t$ at most two $u$ give zero and cost
$O(1+D h)$ choices each. Thus there are at most
$$
           n^{o(1)}(1+D h)(1+D h^2)
$$
possibilities up to a constant. Throughout, the elementary bound on
the number of divisors of any positive integer $\le C n^2$ follows
by absorbing prime-power factors just as after the estimate for the
Hecke operator.

For each such $P$ both rows of $A$ lie in the lattice
$\{v\in\mathbb Z^2:vP\equiv0\bmod D\}$ since $A P=D B$.
This lattice has index $D$, by reduction of $P$ to
$\operatorname{diag}(1,D^2)$. The rows generate a sublattice
of relative index $q$. There are $\sum_{j\mid q}j\le q n^{o(1)}$
such sublattices, by triangular bases with positive diagonal
and reduced off-diagonal entry. For each sublattice the possible
$A$ differ by left multiplication in $\operatorname{SL}_2(\mathbb Z)
\cap QQ^{-1}$, a fixed finite set. And $B$ is determined.
Summing over $q\mid n$ gives (9), since $qD=n$ and $qD^2\le n^2$.
Taking $h=1$ in bounded boxes, or covering $Q$ by finitely many
sets of diameter at most 1, also gives $O(n^{1+o(1)})$ points.

Now let $E$ be a subset of the sample. If all sufficiently small
fixed multiples of $h$ as radii give a union of balls about $E$
of volume $\le v$ (one such fixed multiple suffices), then
$$
                 \mathbb P_m(E)\ll_R
             m^{o(1)}\, v^{1/2}(1+m^{-2}h^{-3/2}).               \tag{10}
$$
Indeed sum the indicators of these balls divided by $n h^3$.
The integral is comparable to $\#E/n$ and the squared $L^2$
norm is $O(m^{o(1)}(1+1/(n h^3)))$ by (9). Use Cauchy-Schwarz
on their union. By [the box count](density.md#counting-the-rational-matrices)
the sample size is $\gg_R L_m\ge c_R n$. This is the only use
of a lower bound on sample size here.

## The proportion with a positive count

For $\rho\le1/3$ use (5) directly. Otherwise set $r=m^{-1/3}$.
By the two inclusions around the contact set in the proof of (5),
any matrix accepted at $h$ is accepted at $r$ for all large $m$.
The sample accepted at $r$ but rejected at $h$, even after applying
a sufficiently small $c h$ enlargement, lies in $C_{O(r)}\setminus C$.
It has enlarged volume $O(r^{1-s})$ by (7), applied in a slightly
bigger box. By (10) its probability is
$$
       \ll_R m^{-(1-s)/6+o(1)}(1+m^{-2+3\rho/2}).
$$
This is a power saving for $\rho\le4/3+e$ whenever
$e<(1-s)/9$. This proves the extension of (5).

## Counting pairs at a typical parameter

We may decrease $\epsilon$ so $0<\epsilon<2d-1$.
There are $O(h^{-d})$ stopped prefixes on each side by
regularity and separation, including the bounded overshoot.
If a pair is counted at $g$, then for every $g'$ within $c h$
the corresponding two intervals are within $O(h)$ of meeting.
For each pair this last event has Haar volume $O(h)$, using the
translation coordinate in the proof of (7). Thus the enlargement
of the sample violating the upper bound has volume $O(h^\epsilon)$
by averaging.

For the lower bound, we specify a quantitative consequence of
[the local slice argument](../2026-12-28-chambers/local.md#restarting-on-an-arbitrary-interval).
In the same chart fix $A,D$. On a fixed bounded range of the
translation $u$, consider the level $u$ of
$$
                  (x,y)\longmapsto y-Ap_D(x)
$$
on $K^2$. Outside a set of $u$ of length $O(h^\xi)$ for some
$\xi>0$, every **nonempty** such level meets at least
$h^{-(2d-1)+\epsilon}$ stopped product cylinders. This bound is
uniform in the chart. Indeed use the local restart argument with
the two chosen loop dimensions and the slack giving exponent
$a>2d-1-\epsilon/2$ on the compact sets it keeps.
By the [uniform mass bound](../2026-12-28-slices/compact.md)
on each kept slice, in a restart interval of length $l$ there is
a probability on each such level with ball mass
$\le C(h/l)^a$ at radius $C_0h$ for $h\le l$. The constants
are uniform. The prefixes of the restart each have length scale
comparable to $l$ and rescale both coordinates bi-Lipschitzly
with those bounds. The loop and deletion estimates give uniform
constants before taking these prefixes, since the total remaining
mass is uniformly bounded below.

Stop restarting at lengths below $h^\lambda$ for a small fixed
$\lambda>0$. A level already kept meets $\gg (l/h)^a$ stopped
products, enough by choosing $(1-\lambda)a>2d-1-\epsilon$.
Intervals still active below that length have total length
$O(h^{\lambda(1-s_1)})$ using the finite sum of $s_1$ powers of
all restart intervals for some $s_1<1$. Intervals registered
as empty contain no level in their interiors. Countably many
endpoints have zero length. This proves the claimed consequence.
For integration the condition involving the stopped products
is Borel by compactness and finite counting.

Now enlarge the sample with $0<U_h<h^{-(2d-1)+\epsilon}$ by
$c h$ for small fixed $c$. The part outside $C$ has volume
$O(h^{1-s})$ as before. At every $g'$ in the other part, every
stopped product meeting the true level for $g'$ passes the hull
test at $g$, by the interior margin used in (5), applied to
that particular pair. So the last length estimate integrated
in $A,D$ bounds this part by $O(h^\xi)$.

Together the two exceptional sets have enlarged volume $O(h^\tau)$
with $\tau=\min(\epsilon,1-s,\xi)>0$. By (10) their probability
is
$$
             \ll_R m^{-\rho\tau/2+o(1)}(1+m^{-2+3\rho/2}).
$$
Taking also $e<\tau/4$ proves (8).
