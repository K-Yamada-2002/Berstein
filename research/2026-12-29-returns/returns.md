# A transposed pair and a uniform return estimate

Let $\mathcal G$ be a primitive digit graph for a finite list
of forbidden words. The alphabet is contained in $\{1,2,3\}$ and
contains $1,2$. We use the suffix automaton with states that can
occur on infinite paths in both directions. Assume the list is closed
under reversal and each forbidden word contains a $3$. Include
the empty list with one vertex if desired. Let $o$ be the state
at the end of a sufficiently long run of twos. As usual
$K_i\subset J=[1/4,4/5]$ is the set of fractional tails from $i$,
$F_d(z)=1/(d+z)$, $F_A$ denotes application of the digit maps of
$A$ in reading order (first digit outermost), $c_A,d_A$ are the
bottom entries of its matrix, and $\ell_A=d_A^{-2}$.
Write $d=\dim_H K_i$. All paths are read in the fixed graph.

Set $U=1112$, $V=2111$. For the four graphs in
[the finite check](reversals.json), $U22$ and $V22$
are loops at $o$. More generally let $k\ge 2$ be such that
$U2^k$ and $V2^k$ are loops there. This holds for all sufficiently
large $k$. Every path $C$ ending at $o$ has $C^*$ legal from $o$,
where the star means reversal. Indeed extend the path infinitely to
the left, append all twos to the right and reverse. At the new cut
the state is $o$. A path prescribed by a two-sided digit string
on this automaton is recovered by taking longest suffixes from
a bounded past.

## An exact quadratic contact

For a word $W$ let $r=c_W/d_W=[0;W^*]$, where the empty word gives
$r=0$. Write $m=c_W+2d_W=d_{W2}$. We have the rational identity
$$
 F_{WU}(z)-F_{WV}(z)
   = \frac{(-1)^{|W|}}{m^2}
     \left(1-\frac14\left(\frac1{2+z}-\frac1{2+r}\right)^2\right)^{-1}.
 \tag{1}
$$
In fact $[U]=(2,5\,;3,8)$ in row order and $[V]=[U]^{\mathsf T}$.
After factoring $(-1)^{|W|}\ell_W$ from the difference, the numerator
is $4(2+z)^2$ and the denominator
$4(2+r)^2(2+z)^2-(z-r)^2$.
The absolute difference is minimized at $r$, its derivative there
is zero, and the individual derivatives are comparable in absolute
value to $\ell_W$. At $|z-r|\le\rho\le1$ in $[0,1]$, the change
from the signed minimum is $O(\ell_W\rho^2)$.

This uses the same transposition as the
[constant differences](../2026-12-29-transpose/multipliers.md).
Here the argument $z$ is allowed to vary and the quadratic
error is useful for getting back close to the identity.

## The short window needed below

Take $\tau=F_{2^k}(1/2)$ and put $b_0=\ell_{2^{k+1}}$.
For $L:i\to o$ of even length let $W=L2^k$. Then
$$
                    1/m^2=b_0 |F'_L(\tau)|.                 \tag{2}
$$
For the matrix chart
$$
 g(z)=\frac{(1+\alpha)z+\beta}{1+\gamma z},\qquad
 R=\|g-1\|=\max(|\alpha|,|\beta|,|\gamma|)>0 ,
$$
write $g(z)-z=R a(z)$. For small $R$ the functions $a$ have
uniformly bounded smooth norms of every fixed order on $[0,1]$.
At one of three fixed distinct points of $K_i$ we have
$|a|\ge c_0>0$ uniformly, by interpolation of
$(\beta+\alpha z-\gamma z^2)/R$. Thus we may choose from a fixed
finite list of neighborhoods on which $a$ has constant sign and
$|a|\ge c_0/2$. In each use a fixed nonnegative smooth cutoff with
support inside and positive integral for the $d$-conformal measure.
All constants can be made uniform over the finite set of vertices.

For some $\sigma_0>0$, for every $0<\sigma<\sigma_0$ and
all sufficiently small $R$, there are at least
$c R^{-d+\sigma}$ such words $W$, prefix-free, satisfying
$$
 \ell_W\asymp R,\qquad |a(F_L(\tau))|\ge c_0/2,\qquad
 \left|m^{-2}-R|a(F_L(\tau))|\right|\le C R^{1+\sigma}.
 \tag{3}
$$
We take $\sigma_0<\min(1,d)$. To prove this, group successive
edges into pairs. The paired graph is primitive, with distinct
two-digit labels at each vertex. The point $\tau$ lies in the
interval for the outgoing edge $22$ at $o$. In
[the renewal estimate (2)](../2026-12-29-diagonal/operator.md#the-two-argument-operator)
use equal arguments $\tau$, time $\log(1/R)$ and test
$$
       \phi(z)\,\psi\left(
          \frac{v-\log(b_0/|a(z)|)}{R^\sigma}\right) ,
$$
where $\phi$ is the chosen cutoff and $\psi$ is smooth, nonnegative,
supported in $[-1,1]$ with positive integral. Use the constant zero
outside the neighborhood. The main term is comparable to $R^\sigma$.
The error is $O(R^{\eta'-(N+1)\sigma})$. Take
$(N+2)\sigma_0<\eta'$. The support and (2) give (3),
and each weight $|F_L'(\tau)|^d$ is $O(R^d)$.
The words $W$ have uniformly bounded nesting multiplicity
by the two-sided bound on $\ell_W$ and exponential contraction.
Keep the minimal ones under the prefix order. A word has only
a bounded number of possible extensions in this range.
This proves the estimate. Only this use of renewal restricts
how small the exponent must be, apart from the displayed
elementary restrictions on $\sigma$.

## Return in projective coordinates

Fix such a $\sigma$ and put $b=\sigma/2$. For every $g$ with
$0<R<R_*$ and every vertex $i$ there exist at least
$c R^{-d+2b}$ pairs $(X,Y)$ of paths from $i$ to $o$ satisfying
$$
 \begin{aligned}
     \ell_X,\ell_Y&\asymp R^{1+b},\\
    h&=F_Y^{-1}gF_X,\qquad
                      \|h-1\|\asymp R^b .                    \tag{4}
 \end{aligned}
$$
The cylinders for different pairs on **either single side**
are separated by $\gg R$. The distortion constants in these
bounds are independent of $R$, the vertex and the member $g$.

To prove (4), take the family (3). Put $\rho=R^b$.
Select a suffix $C$ of $W$ by adding digits to its left until
$\ell_C\le\rho$ for the first time. This is possible because
$\ell_W\ll R$. Thus $\ell_C\asymp\rho$ and $C$ ends in $2^k$
when $R$ is sufficiently small. Read $C^*$ from $o$ and append
a connector of bounded length to $o$. Call the resulting word
$A$. Both $UA$ and $VA$ are legal from $o$ and end there.
Indeed $C^*$ begins with $2^k$, after which the state is the
same in all three paths. Also
$$
   F_A(J)\subset [r-C_1\rho,r+C_1\rho],\qquad
                 |F_A(J)|\asymp\rho .                        \tag{5}
$$
This follows from $r=F_{W^*}(0)$, $d_{C^*}=d_C$ and bounded
distortion on $[0,1]$.

Order $U,V$ as $P,Q$ so that
$F_{WQ}(r)-F_{WP}(r)$ has the sign of $a(F_L(\tau))$.
Let $X=WPA,\ Y=WQA$. For $z\in F_A(J)$, (1) and (3) give
$$
 \begin{aligned}
 e(z)&=gF_{WP}(z)-F_{WQ}(z),\\
 |e(z)|&\ll R^2+R^{1+\sigma}+R\rho^2\ll R\rho^2 .
 \end{aligned}                                               \tag{6}
$$
The first term comes from varying $a$ by $O(\ell_L)$.
Since $|F'_Y|\asymp R\rho$ on a fixed enlargement of $J$,
the inverse defining $h$ is finite throughout $J$ and
$\sup_J|h(z)-z|\ll\rho$. Three distinct points in $J$
give the same bound on the projective coefficients. Explicitly,
the equations in $\beta,\alpha,\gamma$ have rows
$(1,z,-z h(z))$ and right hand sides $h(z)-z$. Their limiting
matrix is nonsingular. Equivalently one can first use homogeneous
coordinates to obtain the chart, which is unique for these values.

For a lower bound, $e''$ has constant sign and absolute value
$\gg R$ on $F_A(J)$ for small $R$. In (1) the second derivative
of the final factor at $r$ is $1/(2(2+r)^4)$, uniformly positive,
and its third derivative is bounded on $[0,1]$.
The term $R a(F_{WP}(z))$ contributes only $O(R^2)$ to $e''$.
The second difference on the endpoints and midpoint in (5)
therefore gives $\sup_{F_A(J)}|e|\gg R\rho^2$.
The upper bound on $|F_Y'|$ implies $\|h-1\|\gg\rho$.
The scale of $X,Y$ follows from (3),(5) and bounded distortion.
Distinct $W$ already split at different digits after a common
prefix of scale $\gg R$. The gap between digit intervals on $J$
is positive. This proves the separation and (4).

## Repetition

Define the minimum distance of the two compact sets by
$\Delta_i(g)=\min_{x,y\in K_i}|g(x)-y|$. Put
$$
 D(R)=\max_i\sup_{\|g-1\|\le R}\Delta_i(g),\qquad
 \lambda=\frac{1+b}{1-b},\qquad
                  \mu=\frac{d-2b}{1-b}.
$$
Applied to $x,y\in K_o$ with minimum distance for $h$, (4)
gives
$$
 D(R)\le C R^{1+b}D(CR^b),\qquad
 D(R)\le C R^\lambda(1+|\log R|)^C .                          \tag{7}
$$
For the first inequality use $F_X(x),F_Y(y)\in K_i$,
$gF_X=F_Y h$ and the uniform derivative bound on the enlargement.
Smaller radii are allowed by monotonicity on the right and the
identity has distance zero. For the second inequality divide by
$R^\lambda$ and iterate to the first radius above a small fixed
threshold. Each step costs a bounded factor and there are
$O(1+\log|\log R|)$ steps.

One can keep many disjoint pairs of cylinders in this argument.
For a **given** $g$ with $0<R=\|g-1\|$ sufficiently small
let $H_R=1+|\log R|$. There are at least
$$
                         c R^{-\mu} H_R^{-C}                  \tag{8}
$$
pairs of paths $S,T$ from $i$ to $o$, prefix-free on each side.
All products $F_S(K_o)\times F_T(K_o)$ satisfy
$$
       \sup_{x,y\in K_o}|gF_S(x)-F_T(y)|\ll R^\lambda H_R^C,
       \qquad
 c R^\lambda H_R^{-C}\le\ell_S,\ell_T\le C R^\lambda H_R^C .
                                                               \tag{9}
$$
Different products are separated on either arm by at least
$c R^\lambda H_R^{-C}$.

Indeed form a tree using all pairs in (4), taking a subfamily
if necessary. Along a path write $R_j$ for the radii of successive
projectivities. The two-sided bound in (4) gives
$$
        |\log(1/R_j)-b^j\log(1/R)|\le C_0/(1-b)
$$
as long as the preceding steps are defined. Use a common stopping
depth $n$, the first index with $b^n\log(1/R)\le B$, for a fixed
$B$ large compared to $C_0/(1-b)$ and $\log(1/R_*)$.
Then $R_n$ is bounded below by a positive constant and all
$R_j$ including $R_n$ can be kept small by taking $bB$ large.
We have
$$
 \sum_{j<n}\log(1/R_j)=\frac{\log(1/R)}{1-b}+O(n+1),\qquad
 n=O(1+\log H_R).
$$
Multiplying the branching lower bounds gives (8). For instance
choose each branch uniformly at the current node. The mass of
each final path is at most $C R^\mu H_R^C$.
The scale product bounds give (9) using
$\ell_P\ell_Q/4\le\ell_{PQ}\le\ell_P\ell_Q$.
The conjugation by the concatenated words gives a projectivity
of radius $R_n$, so the derivative estimate on the last composite
gives the asserted error throughout the product. Separation again
follows from the first distinct digit.

The conclusions are uniform estimates on near contacts. The new
radii in (4) are **larger** than $R$ when $R$ is small.
An infinite iteration at a prescribed $g$ does not follow.
