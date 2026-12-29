# Growth in a window that increases with the denominator

Use $q=4.1,4.3$ and $S_N,A_N,A,\delta$ as in
[the compact-window limit](law.md). Let $s=d(q)$ be the
dimension of the fractional tails of the two-sided shift
with all heights at most $q$. Write
$$
                     \lambda=2s-1,\qquad \gamma=\lambda-\delta .
$$
We use $\gamma>0.005$ at [4.1](../2026-12-28-scales/README.md)
and $0.048303399118741<\gamma<0.048308519118742$ at
[4.3](../2026-12-28-rational-variation/README.md).

There is $\beta>0$ for which the following estimates hold with
uniform constants, for small $R=|t-q|>0$, $r=N^{-2}$ and
$1\le X=R/r\le R^{-\beta}$:
$$
 \begin{aligned}
             |S_N(t)|&\asymp r\,R^{-\delta} X^\lambda,\\
                 A_N(\pm X)&\asymp X^\gamma.                  \tag{25}
 \end{aligned}
$$
Consequently $A(u)\asymp (1+|u|)^\gamma$ on the whole real
line. In particular, despite the [strict local maximum](shift.md)
at 0, the limit tends to infinity on both sides.

The proof below also counts pairs of **infinite** arms for an
approximate sum and gives a consequence for omissions from $M$.
For $N$ fixed and $T$ bounded one should distinguish the order
$N$ survivor from an infinite simultaneous solution.

## 1. Counting paths in a narrow band

Take an accepted decorated entry as in the
[partition](law.md#1-partition-by-exact-pairs) and a prescribed
terminal vertex $j$ of the primitive graph. Write $U,V$ for
the emitted words including the entry. Fix an infinite
continuation at $j$ giving residual points $z_j,w_j$.
Recall that $F_U(z_j)+F_V(w_j)=q-3$. For arguments $z,w\in[0,1]$,
using $H=\ell_U/R$, (3)–(4) of the length proof give
$$
 \begin{aligned}
    (3+F_U(z)+F_V(w)-q)/R
      &=\sigma_U H\,\Psi_j(p_U,p_V,z,w),\\
    \Psi_j(p,p',z,w)
      &=\frac{z-z_j}{(1+p z)(1+p z_j)}
       -\frac{1}{M_j'(z_j)}
         \frac{(1+p'w_j)(w-w_j)}
                    {(1+p z_j)^2(1+p'w)}.                    \tag{26}
 \end{aligned}
$$
These functions are uniformly Lipschitz. For any fixed compact
scale band in $(0,\infty)$, any prescribed parity and arbitrary
fixed $z,w$, the number of paths in this band satisfying
$$
            |\sigma_U H\,\Psi_j(p_U,p_V,z,w)-\epsilon|
                                      \le C/X,\quad
            \epsilon=\operatorname{sign}(t-q)                 \tag{27}
$$
is $O(R^{-\delta}/X)$. The constant $C>0$ is fixed. If
$\sigma_U\Psi_j$ has the desired sign and absolute value
between two fixed positive constants for all the admissible
paths of that parity, then, taking the band sufficiently
large with positive room, the count is also
$\gg R^{-\delta}/X$ even for any fixed small $C>0$.
Use $X$ above a fixed threshold in both assertions.

To verify the count, split off a suffix $Z$ of
$l=\lfloor c_1\log(1/R)\rfloor$ edges as in
[the proof of (9)](law.md#3-uniform-renewal-with-sharp-cutoffs).
After replacement of the two reverse ratios by those of the
suffixes and the scale by $\widetilde H$, the errors on the
band are $O(R^{c_2})$ for a fixed $c_2>0$. Choose $\beta<c_2$.
If (27) is possible then the replaced coefficient is bounded
away from zero. With suffix and parity fixed the test thus
fits in an interval of length $O(1/X)$ in $\widetilde H$.
For the lower bound, the sign and size persist since every
suffix can be preceded by an arbitrarily long path of the
prescribed parity by primitivity. We may use a subinterval
of length $\gg1/X$ strictly inside the band and the test.
Apply (9) with upper and lower Lipschitz bumps of norm $O(X)$.
The normalized error is $O(R^{c_3}X)$ times $\ell_Z^\delta$
for some $c_3>0$ and is absorbed by taking $2\beta<c_3$.
The residue coefficient in (9) has positive upper and lower
bounds by positivity and continuity on the compact terminal
survivors for each of the finitely many initial data.
The sum of $\ell_Z^\delta$ over suffixes ending at $j$ is
bounded above and below by positive constants, by the Gibbs
estimate and positive mass of the terminal vertex. This proves
both bounds. Only fixed bands and fixed error multipliers are
used when choosing $\beta$.

## 2. Upper bound also for approximate pairs

For any fixed $D,C_0>0$ consider the first coordinates of
$$
    x,y\in K_{t,N'},\qquad
    \|x+y-t\|_{\mathbb R/\mathbb Z}\le D r,\qquad N'\ge C_0 N .
                                                               \tag{28}
$$
The infinite order is allowed. This set is coverable by
$O_{D,C_0}(R^{-\delta}X^\lambda)$ intervals of length $r$.
The exponent $\beta$ can be fixed independently of these
constants by the count above (the band affects only the
implicit constants). For bounded $X$ this follows from (6)
of [finite localization](../2026-12-29-rational-holes/tube.md)
and regularity. Suppose $X$ is large.

Again by (6), the coordinates lie within $O_{D,C_0}(R)$
of a common exact pair at $q$, with $e=3$ in the sum.
Use the rectangles at scale $R$ with a fixed sufficiently
large band parameter, so that $x=F_U(z), y=F_V(w)$ and
$\ell_U,\ell_V\asymp R$. In each suffix stop at the first
word of scale at most $C_1/X$, with $C_1$ a sufficiently
large constant. Up to that stop all digits are ternary, and
each stopping word belongs to the collection $\mathcal V$
of the [free minimum test](../2026-12-28-absolutely/words.md)
at ceiling $q+2R$.

Indeed the full denominators through the stops are
$O(N/\sqrt{C_1})$ since concatenation changes the product
of scales by a factor between $1/4$ and 1. Taking $C_1$
large gives room for at least four further ternary digits
at order $N'$ by the finite-order proof. Formally one may
start the stops on digits at most 4, with one-step scale loss
at most 25. Before each step above the threshold the next
digits are tested, so the stop exists before termination
and the ternary conclusion applies. Every site in the stop
has height $\le t+O_D(r)\le q+2R$ by the same cut identity.
The actual fractional arguments from outside the stopped
word are between the extreme tails on $1,\ldots,4$, since
at least two adjacent digits are ternary on each side.
Thus the free minimum at each site passes, even when the
actual finite witnesses are rational.

The [scale weight bound](../2026-12-28-absolutely/words.md)
for $\mathcal V$ gives $O(X^{d(q+2R)})=O(X^s)$ possible words
per side. The equality of orders uses Hölder continuity of
$d$ and $\log X=O(\log(1/R))$. Replace each suffix argument
by a fixed point of the corresponding full cylinder, at
cost $O_{D,C_0}(1/X)$. For each pair of words use (27),
giving at most $O(R^{-\delta}/X)$ paths. On each, the first
coordinate ranges over length $O_{D,C_0}(r)$. This proves
the assertion and the upper bound in (25).

## 3. Lower bound from independent continuations

For the bounded range $1\le X\le X_0$ the length estimate
follows from (1) and positivity on compact sets. Work above
a sufficiently large fixed $X_0$ below. Choose the terminal
vertex $j=o$ with the two returns $E,E'$ and $F,F'$ of
[4.1](../../theory/verified/short-window-410.md#2-high-frequency-transfer-and-a-uniform-short-logarithmic-counting-window)
or [4.3](../2026-12-28-rational-variation/increments.md#constructing-markers).
These letter strings contain only 1,2. The infinite repetitions
on the first arm give points $z_E\ne z_F$ and the second
arm gives $w_E,w_F$. At the end of any path to $o$,
matching the two choices gives exact equality. Thus
$$
     3+F_U(z_E)+F_V(w_F)-q=F_U(z_E)-F_U(z_F)
$$
has magnitude comparable to $\ell_U$ and its sign is fixed
by parity. Fix the required parity for the sign of $t-q$.
Retain a fixed large number $m$ of the repeats, using $E^m$
on the first arm and $(F')^m$ on the other. This preserves
the sign and uniform bounds in (27) for arbitrary following
tails since the terminal scales shrink uniformly.
Use the band for the lower count, enlarged if necessary.
All constants at this stage are independent of $X,R$.

At the end of **each** of the two repeated strings append
a member of the [safe family at scale](../../theory/verified/safe-scale-words.md)
$e_0/X$ and ceiling $q-2R$, with a small fixed $e_0>0$.
On either arm there are $\asymp X^{d(q-2R)}\asymp X^s$
choices. Choose $e_0$ small enough that the two final scales
including $U,V$ are below $r$ for every path in the chosen
band. They are also $\gg r$. At the end of each safe word
allow the whole interval $I=[0.4,0.6]$ as argument.
The resulting two full intervals have length comparable to $r$.

All sites from the first digits of the arms through the
safe words have height $\le q-2R$ for all sufficiently small
$R$ and all these arguments. In fact every 3 before the
repetitions has its full guarded window preserved, of radius
7 at 4.1 and 8 at 4.3, including the fixed near-center
tests. On the two sides the windows away from the center
are those of the corresponding exact periodic continuations.
Take $m$ large enough to supply the full windows. The
binary repetitions have heights below 4, and the appended
words are safe for arbitrary ternary exteriors. These bounds
apply also on $I$, since $I$ lies in the hull of the
ternary fractions, and each continued fraction dependence
on either exterior is monotone with fixed direction. This
uses the hull of the *two* independent argument ranges,
without claiming all points of $I$ have ternary expansions.

Use in (26) the two suffix arguments obtained by taking $1/2$
in $I$ on both arms. If (27) holds for a sufficiently small
fixed $C>0$, the line $3+x+y=t$ meets the product in a
segment whose first projection has length $\gg r$. Indeed
the chosen center arguments are a distance $\gg r$ from
each edge in full coordinates. Each such point passes the
test through order $N$ up to a null set. For irrational
coordinates, a violation would be at a convergent by Legendre.
The denominator of the prefix through the last safe word
already exceeds $N$ so the next digit of any tested convergent
has just been bounded. The cut identity gives the test,
and closedness includes the endpoints by continuity.

The count (27) on every pair of safe words now gives
$\gg X^{2s}R^{-\delta}/X$ segments. Multiplicity is bounded
even for boxes meeting a given interval of length $O(r)$
on the sum line. Their two completed words have scales
comparable to $r$ and both intersect prescribed arcs of length
$O(r)$, giving boundedly many words by bounded nesting and
cylinder separation. Each intermediate $U,V$ has scale
comparable to $R$, giving boundedly many prefix choices
inside these completed words. At these lengths the two words
fix the original path with bounded decoration choices. The
repeated strings have fixed lengths. This proves the lower
bound in (25). For each arbitrarily large fixed $X$ one
can let $N$ tend to infinity, proving the claimed global
estimate on $A$ with constants independent of $X$.

## 4. Approximation by infinite arms and conditional peak counts

In the same boxes choose the fixed tails of all 2s on both
sides. Their value $\sqrt2-1$ is in $I$. Each pair now gives
$z=3+x+y$ with $|z-t|\le C_2 r$, every other height at most
$q-2R$, and $z\in L_3\cap M_3$. For the Lagrange assertion
repeat the finite center with successively longer runs of 2s
between copies. The guards hold for arbitrary ternary exteriors,
and the central values converge to $z>q-2R$. Further
$x,y\in K_{t,\infty}$. For example any convergent near $x$
which could violate the $t$ test has
$n^2 u(z\mp u)\ge z/(q-2R)$, $u$ its absolute distance.
The substitution of $t$ for $z$ costs at most $C_2 r/2$
on this range by the bound $n^2 u<1/2$. This is less than
the excess over 1 by taking $X_0$ large, since $R=X r$.
The same applies to $y$. Hence we have
$$
             x\notin U_{t,\infty},\qquad
             x'=t-y\bmod1\notin t-U_{t,\infty},\qquad
             |x-x'|\le C_2 r                                  \tag{29}
$$
in circle coordinates. By bounded multiplicity we may keep
$\gg R^{-\delta} X^\lambda$ first coordinates spaced by
$4(C_2+1)r$. These need not give distinct **heights**.

Here is a consequence for a hypothetical omission $t\notin M$.
The component and digit bounds extend to a small left
neighborhood of 4.1. Indeed the finite table tests for the
initial 3 and all later 3s are strict and uniform, and the
bounds for digits 1 and 2 use $t>4+1/36$ at denominators
at least 3. The parent bound uses the upper end of the
range only. All other lower bounds on removed radii there
persist on decreasing $t$.
Take any irredundant finite cover by the two colors of
components, with either infinite order or a finite order $N'$
that gives a cover. Work with $1\le X\le R^{-\beta}$.
For some small constant $c>0$, take the positions $P_r$ of
the representatives of peaks whose two neighbors have
denominators at least $c/\sqrt r$. Then
$$
                       N_r(P_r)\asymp R^{-\delta} X^\lambda .
                                                               \tag{30}
$$
Here $N_r$ counts intervals of length $r$. This is a two-sided
estimate at **every** allowed scale, and the digit after the
smaller outer representative is 3 on each triple by the
[component theorem](../2026-12-29-rational-holes/README.md).

For the lower bound set $h=(C_2+1)r$ and cover the selected
$x$ of (29) by a regular grid of mesh comparable to $D h$,
for a large fixed $D$. When $X\ge D(C_2+1)$ the number of
occupied cells is at most
$$
                 C_3 R^{-\delta}(X/(D(C_2+1)))^\lambda .
$$
This is the upper bound (28) at the **coarser** scale $D h$
with error multiplier 1, so $C_3$ is independent of $D$.
Enlarge each cell by $h$ at either end. By the
[local criterion](../2026-12-29-rational-holes/peaks.md#a-local-criterion)
cells without a full peak triple in the enlargement account
for at most $O(1+\log D)$ selected points per cell.
Since $\lambda>0$, one fixed $D$ makes their total less
than half. Each remaining cell has $O(D)$ points, and the
enlargements have bounded overlap. The triples have all three
denominators $\gg_D r^{-1/2}$ and give the required packing.
For $X$ below the fixed thresholds use instead the
[local count at scale $R$](../2026-12-29-rational-holes/peaks.md#uniformly-in-the-position-on-a-rational-fiber),
decreasing $c$ once.

For the upper bound $N'\ge c/\sqrt r$ by this lower bound.
Every chosen peak component has length $O_c(r)$. Its endpoint
and an endpoint of a crossing neighbor give two complementary
positions a distance $O_c(r)$ apart, as in
[the argument for (7)](../2026-12-29-rational-holes/tube.md#where-the-large-denominators-occur).
Equation (28) at scale $r$ puts all peak positions in the
$O_c(r)$ neighborhood of a set with the asserted covering
number. This proves (30). In the growing range the upper
and lower estimates are uniform in the choice of cover.
The argument does not extend the power range to arbitrarily
large orders at a fixed $t\ne q$.
