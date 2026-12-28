# One isolated eigenvalue at a fixed block length

Fix $A$, write $s_0=d(t)$, $D=11/20$ and use the
[word estimates](../2026-12-28-absolutely/words.md). In particular
$s_0>D$, $d$ is $D$-Hölder, $\mathcal V$ is factorial, and
$$
       \mu_l(v)=1_{\mathcal V_l(t)}(v)\ell_v^{s_0},\qquad
                  1\le\|\mu_l\|_1\le C .                       \tag{2}
$$
The lower bound holds already on actual words. The words safe
under all exteriors ($++$) have mass bounded below for all large
$l$. All constants are uniform in $t$.

Use blocks of $b$ digits, $b$ sufficiently large. On the finite
Hilbert space $L^2(\mu_b)$ use the kernel
$$
 K(U,V)=1_{\mathcal V_{2b}(t)}(UV)(1+\rho_U x_V)^{-2s_0},
 \quad x_V=F_V(0),\qquad \rho_U=x_{U^{\rm rev}} .
$$
All matrix products of kernels integrate the common variable
against its block measure. The operator of kernel 1 has uniformly
bounded norm. We prove that for every sufficiently large $b$
$$
  K=\theta \Pi+S,\qquad \Pi^2=\Pi,\quad
  \operatorname{rank}\Pi=1,\quad S\Pi=\Pi S=0,\quad
  \|\Pi\|\le C,\quad \|S^j\|\le C \rho^j\quad(0<\rho<1),         \tag{3}
$$
where $\theta>0$ tends to 1 as $b\to\infty$ uniformly, and the
constants are independent of $b,t$. This step adapts the
[determinant argument of PR 132](https://github.com/K-Yamada-2002/Berstein/blob/c44a2df4b09d279c50dedd4b72c3fb8ed66b6523/research/2026-12-25-revisable/periodic/blocks.md)
to arbitrary finite alphabets here and to the full-word minimum.

## 1. Finite power bounds

For $1\le j\le e^{c_0 b}$ with small fixed $c_0>0$,
$$
            \langle1,K^{j-1}1\rangle\asymp1,
       \qquad\sup_{U,V}K^j(U,V)\le C.                           \tag{4}
$$
Indeed the open product of $j$ successive block weights and links
on any allowed chain has ratio $\exp(O(j2^{-b}))$ to the
weight of the full word. This follows by the continuant product
identity, since reversing all preceding blocks gives an argument
within $2^{1-b}$ of the reversal of the last block alone.
Actual words give the lower bound. For the upper bound, between
the first and last blocks each site is tested in a pair of blocks
containing at least $\lfloor(b-1)/2\rfloor$ digits in each direction.
Thus at this site arbitrary exterior completions give height at
most $t+C2^{-b/2}$. In particular the interior word belongs to
$\mathcal V$ at the higher cap.

For the larger cap $t'=t+C2^{-b/2}$ one may use (2) and Hölder
continuity on the next alphabet when $t'>A+1$. Every word
passing the minimum test on the smaller alphabet still passes
on the larger one, and the two definitions of dimension agree at
$A+1$ since a digit $A+1$ is impossible there. Thus replacing
the exponent by $s_0$ costs at most
$\exp(Cjb 2^{-Db/2})$. Sum the two end blocks by (2).
Bounded $j$ is covered as well. Dropping the outermost two
kernel factors gives the supremum bound.

## 2. A two-step lower bound

Write $R(U)=\int K(U,X)d\mu_b(X)$,
$L(V)=\int K(X,V)d\mu_b(X)$. For each fixed $\delta>0$, for
large $b$,
$$
          R(U),L(V)\ge\delta \Longrightarrow
                            K^2(U,V)\ge c_\delta>0 .             \tag{5}
$$
Indeed among the continuations $X$ of $U$ with nonzero kernel
there must be a common prefix $P$ followed in two choices by
1 and by a digit $\ge3$, with $|P|\le k_\delta$. Otherwise the
no-split estimate of [Section 1](../2026-12-28-absolutely/words.md#1-branches-on-opposite-sides-of-2)
bounds the mass by $Ce^{-\lambda k_\delta}$ after summing the
remaining digits by (2). The same reasoning reading backwards
from $V$ gives a prefix $Q$. Take
$$
                   X=P\,2\,Z\,2\,Q^{\rm rev}
$$
with arbitrary $++$ word $Z$ of the required length. It satisfies
both link tests. At each site of $UP$ use the continuation giving
the larger outward contribution and the minimizing exterior
for that site in the original word. Replacing the branch by
any 2-leading tail strictly lowers that outward term, since the
ranges starting at 1 and a digit at least 3 are strictly on
opposite sides. The exterior on the left can be chosen separately
at each site. This proves the required minimum test there, even
with the entire new right side fixed. The reversed argument
gives the minimum test at each site of $Q^{\rm rev}V$, even
with the left side fixed. These assertions also give the tests
on $P$ in $XV$ and $Q^{\rm rev}$ in $UX$, by allowing the
missing block as part of the exterior. All other positions
pass by safety of $Z$ or their digit 2, and factoriality gives
$X\in\mathcal V_b$. Now the middle safe-word mass is bounded
below, the fixed attachments cost a bounded factor, and all
nonzero links are at least $1/4$. This proves (5).

## 3. A bound on the second singular value

Put $T=K^2$. For $2j\le e^{c_0 b}$,
$$
       \sup_{U_i,V_i}
       |\det (T^j(U_i,V_l))_{i,l=1,2}|\le C e^{-c_1 j}.          \tag{6}
$$
To see this integrate products of one-step $2$ by $2$ minors of
$T$ along a pair of paths, dividing by $2^{j-1}$. The formula
follows by expanding and interchanging the two intermediate
variables at each join. For a single step the absolute minor is
bounded by the sum of the two permutation products. If both row
sums $R$ at departure and both column sums $L$ at arrival are
at least $\delta$, one can multiply this bound by
$1-\alpha_\delta<1$, by (4) and (5).

If at least half the steps permit this improvement, expanding
the permutation sums and dropping restrictions bounds the result
by $C(1-\alpha_\delta)^{j/2}$. Each of the $2^j$ integrals is
bounded by (4) after relabeling the paths. In the remaining
case we can designate $\lfloor j/8\rfloor$ nonadjacent failing
steps, neither first nor last, and one failing variable at each.
There are at most $8^j$ choices. At a designated step
$$
       \iint_{R(U)<\delta} T(U,V)d\mu_b(U)d\mu_b(V)
                         \le C\delta ,
$$
and likewise at arrival for $L$. Integrate the intervening
free segments first, including the initial and final segments.
Each has at least one step and hence a uniformly bounded kernel
by (4). At the specified steps use the last integral bound on
one path and a bounded integral on the other. The result
including all choices is bounded by
$C_2^j\delta^{\lfloor j/8\rfloor}$ with $C_2$ independent of
$\delta$. Choose $\delta$ small and then $b$ sufficiently large.
This proves (6), absorbing bounded $j$ in the constant.

Let $l=2j$ be fixed, large and even. The exterior square of
$B=K^l$ has Hilbert–Schmidt norm $O(e^{-c_1j})$ by (6) and
bounded total mass. Its operator norm is the product of the
two largest singular values of $B$. The first singular value
is between two positive constants by (4), and $\|B^2\|$ also
has a fixed positive lower bound. Write
$B=\lambda u v^*+E$ using nonnegative unit top singular vectors
(possible by positivity), with $c\le\lambda\le C$ and
$\|E\|\ll e^{-c_1j}$. Squaring gives
$\lambda\langle v,u\rangle\ge c'>0$ for large $j$.

For clarity choose the even $l$ large enough that the perturbation
is small on two fixed disjoint circles, about 0 and the positive
eigenvalue $\lambda\langle v,u\rangle$, each of radius
$\min(1/4,c'/4)$. The resolvent of the rank-one operator is
bounded there uniformly by its explicit formula using the
projection $uv^*/\langle v,u\rangle$. Hence $B$ has one
simple positive eigenvalue in the latter circle, with uniformly
bounded projection, and the remaining powers are $O(4^{-k})$
at exponent $k$ by integration on the first circle. The same
resolvent comparison throughout the perturbation justifies the
ranks and excludes any other spectrum. Since $K$ commutes with
$B$ it preserves these subspaces. Its scalar on the leading
line is positive by nonnegativity and the finite matrix
Perron theorem. Using the bounded remaining powers $K^i$ for
$i<l$ proves (3), with $\rho<1$ independent of $b$. Finally
(4) for $j$ tending to infinity with $b$ gives
$\theta^j\asymp1$ by (3) and the lower bound on $\|K^j\|$.
Thus $\theta\to1$ uniformly, as required.
