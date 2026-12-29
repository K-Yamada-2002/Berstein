# A profile for the surviving length at finite denominator

For $q=41/10,43/10$ put $\delta=\dim_H\Gamma_q$ for the full
marked fiber, and $E$ for its first projection. Write $K_{t,N}$
for the complement of the rational intervals in the
[circle criterion](../2026-12-29-rational-holes/README.md),
at denominators through $N$. Use Lebesgue length on a circle
of circumference one and define
$$
 S_N(t)=K_{t,N}\cap(t-K_{t,N}),\qquad
 A_N(\xi)=N^{2(1-\delta)}\,|S_N(q+N^{-2}\xi)|.
$$
Then there is a strictly positive even locally Lipschitz function
$A$ such that, with some $c>0$, for each $T<\infty$,
$$
             \sup_{|\xi|\le T}|A_N(\xi)-A(\xi)|=O_T(N^{-c}).
                                                                  \tag{1}
$$
Here $N$ tends to infinity. The proof uses the paired rational
charts and their [renewal estimate](../2026-12-28-tangent/renewal.md#2-the-residue-with-parity-prescribed),
including its [4.3 version](../2026-12-28-rational-variation/tangent.md).
The analytical estimates as well as the finite input checks
are necessary. Unlike the [limit of dimension increments](../2026-12-28-tangent/README.md),
the measure here is elementary length on the root circle and
the convergence is uniform on compact intervals. We use no
derivative of a dimension function.

## 1. Partition by exact pairs

Fix $T$, put $r=N^{-2}$, $t=q+r\xi$. By the
[finite-order localization](../2026-12-29-rational-holes/tube.md)
every survivor with $x+y=t-3$ is within $C_T r$ in both
coordinates of a common exact pair at $q$. The proof of that
localization works also just below 4.1. It uses only the
denominator-one bound and heights close to $q$, and both
charts use a strict excess at the excluded tests.

Use the [4.1 decorated paths](../2026-12-28-tangent/reduction.md#1-a-partition-counting-each-actual-pair-once)
or [4.3 decorated paths](../2026-12-28-rational-variation/fiber.md#2-synchronous-representation).
Include the full finite entrance paths, extended to the next
state reading left and decorated by all possible lookaheads.
The primitive graph reads one left digit per step with any
following right outputs, and has lookahead length 3 or 4.
Write $U,V$ for the emitted left and right words including the
entrance. For either word $W$ write
$$
 F_W(z)=\frac{a_W z+b_W}{c_W z+d_W},\quad
 \ell_W=d_W^{-2},\quad p_W=c_W/d_W,\quad
 \sigma_W=\det[W]=(-1)^{|W|}.
$$
Use $F_d(z)=1/(d+z)$, with the first digit outermost.
The two scales $\ell_U,\ell_V$ are uniformly comparable.

Stop a path the first time $\ell_U\le B r$ for sufficiently
large fixed $B=B(T)$. The stop condition is exactly
$$
         B p_U^2<h\le B,\qquad h=\ell_U/r,                     \tag{2}
$$
since deleting the last digit gives $\ell_U/p_U^2$.
The stopping band has $B/16\le h\le B$.
In a summand retain the rectangle
$$
              F_U F_{D_j}([0,1])\times F_V([0,1]),
$$
where $D_j$ is the left lookahead at the terminal vertex $j$.

Every surviving pair is included. For the exact neighbor use
its own stopping path. The exact point lies a distance
$\gg B r$ from both projected cylinder boundaries since the
continuations are ternary and the additional lookahead has
bounded length. Take $B$ large relative to $C_T$. Distinct
rectangles cannot count a pair twice, up to endpoints.
The active side and the next digit on that side determine
each step, the entrance rule is deterministic, (2) determines
the first stop, and the actual left digits through the final
lookahead fix every decoration. Endpoints of any of the two
coordinate intervals have length zero on the sum line.
There are $O_T(r^{-\delta})$ paths in the stopping band, also
for any fixed enlargement, by the pressure-zero bound on the
decorated graph. The one-digit contractions on full continued
fraction cylinders over two consecutive steps ensure bounded
nesting in a fixed band.

## 2. Scaled intervals on a single arm

For each vertex $j$ fix one infinite continuation. Write $z_j,w_j$
for its two fractions at this cut. The two coordinates
$x_*=F_U(z_j)$ and $y_*=F_V(w_j)$ satisfy $x_*+y_*=q-3$.
The residual map $M_j=F_V^{-1}(q-3-F_U)$, with the subtraction
applied to values, depends only on the vertex. In particular
$M_j(z_j)=w_j$. Thus $h_V=\ell_V/r$ and the signs are fixed by
$$
 h_V=h \frac{(1+p_V w_j)^2}{(1+p_U z_j)^2 |M_j'(z_j)|},
 \qquad
             \sigma_U\sigma_V=-\operatorname{sign}M_j'(z_j).
                                                               \tag{3}
$$
Work in the coordinate $s=\sigma_U (x-x_*)/r$ on the first
arm. On the second arm the corresponding coordinate is
$\sigma_U\sigma_V(\sigma_U\xi-s)$.

Consider one arm with $W=U$ or $V$, $p=p_W$,
$\sigma=\sigma_W$, $H=\ell_W/r$, center argument $z_0=z_j$
or $w_j$, and argument interval $I=F_{D_j}([0,1])$ or $[0,1]$.
In the corresponding oriented coordinate, the cylinder is the
interval with endpoints
$$
                  H\frac{z-z_0}{(1+pz)(1+pz_0)}
                          \quad(z\in\partial I).               \tag{4}
$$
Its length is $O_T(1)$.

Only denominators $m\in[\kappa N,N]$ need to be removed, for some
fixed small $\kappa>0$ depending on the band. Indeed at the
center of the chart all rational holes have a margin at least
$\epsilon/m^2$ for $q$ by the
[common guard](../2026-12-29-rational-holes/tube.md#where-the-large-denominators-occur).
Moving to $t$ changes either radius by $O_T(r/m^2)$, and all
points of the cylinder are within $O_T(r)$ of the center.

Write each relevant reduced fraction $l/m$ with positive
denominator as
$$
             \binom{l}{m}=[W]\binom{u}{v},\qquad
                     b=v+pu,\qquad m/N=b/\sqrt H .
$$
Then $u,v$ are relatively prime integers, allowing $v=0$.
Its oriented center has scaled coordinate
$$
              H\frac{u-vz_0}{b(1+p z_0)}.                     \tag{5}
$$
Only a fixed finite list is needed. Indeed $b$ is bounded above
and away from zero, and $|u-vz_0|$ is bounded whenever the hole
meets (4), by (5) and the $O_T(1)$ bound for the scaled radii.
This bounds both integers by inversion. One may enlarge the list
and keep holes missing the cylinder. Use only those with
$$
                        \kappa\le b/\sqrt H\le1.               \tag{6}
$$
Up to an $O_T(r)$ error in each scaled endpoint, remove the
interval with center (5) and **symmetric** radius
$$
                              \frac{H}{q b^2}.                 \tag{7}
$$
This uses $m^2\alpha_m(t),m^2\beta_m(t)=1/q+O_T(r)$ in the
indicated range. In particular the orientation of the root
does not enter this radius.

## 3. Uniform renewal with sharp cutoffs

Let $G_j(h,p_U,p_V,\sigma_U\xi)$ be the length in $s$ left by
the two interval calculations (3)–(7), including the two
cylinder tests, with value zero off (2). Then
$$
        A_N(\xi)=r^\delta\sum_{\rm paths}
                   G_j(h,p_U,p_V,\sigma_U\xi)+O_T(r).          \tag{8}
$$
A perturbation of any one endpoint by $e$ changes the length
of a finite Boolean combination of intervals by at most $|e|$.
Use this for both the error and the following observations.

On the fixed band the functions are uniformly bounded and
Lipschitz in the last argument. Away from changes of (2) and
(6), the endpoint expressions are uniformly Lipschitz in
$h,p_U,p_V$ for each fixed choice of active intervals. In
particular switching which overlaps contribute does not cause
a jump. The only exceptional surfaces have the form
$$
                    h=H_i(p_U,p_V)
$$
for finitely many smooth bounded functions with bounded derivatives
on the allowed compact set. Indeed for either arm $H=hL(p_U,p_V)$
with $L$ bounded above and away from zero by (3), and the two
thresholds in (6) are $h=b^2/L$ and $h=b^2/(\kappa^2 L)$
for $b>0$. Include the squared thresholds even for $b\le0$
when forming an exceptional strip. A change of the sign of $b$
near zero cannot create an active interval in this band.
All estimates apply on a slightly enlarged band with a fixed
finite list chosen in advance.

Compare $r$ and $r'$ with $1/2\le r'/r\le2$. Split each path
into the fixed entry, an arbitrary middle path $v$, and a
suffix $Z$ of $l=\lfloor c_1\log(1/r)\rfloor$ edges, common
length for the comparison, $c_1$ small and positive.
Use $Z$ also for its left word and $Z'$ for its right word.
There are at least $\lfloor l/3\rfloor-O(1)$ right digits,
by the bounds on successive outputs. All paths in the band
are long enough for this split, even with the enlarged band.
Write $P_*$ for the left entry and $z_*=F_Z(z_j)$.
Replace $p_U,p_V$ by $p_Z,p_{Z'}$ and $h$ by
$$
       \widetilde h=e^L |F_{P_*v}'(z_*)|,\qquad
                         L=\log(\ell_Z/r).
$$
The errors in both reverse ratios and in $\log h$ are
$O(r^\gamma)$ for some $\gamma>0$, uniformly in the path.
For the ratios use reversal. For $h$ the formula with
$F_Z(0)$ is exact, and the log derivative for any prefix
has derivative bounded by 2 in absolute value on $[0,1]$.
Also $L\ge0.9\log(1/r)$ by $\ell_Z\ge16^{-l}$ for small $c_1$.

For clarity take the path count from
[the parity-resolved formula (9)](../2026-12-28-tangent/renewal.md#2-the-residue-with-parity-prescribed)
or its [4.3 verification](../2026-12-28-rational-variation/tangent.md#1-renewal-hypotheses).
For each prescribed parity of the middle length, holding
the end vertices, entry and suffix fixed, it gives
$$
 r^\delta\sum_v f(\widetilde h)
   =\ell_Z^\delta
     \left(C_* \int f(h) h^{-\delta}\frac{dh}{h}
                +O(e^{-c_0 L}\|f\|_{\rm Lip})\right),           \tag{9}
$$
on any fixed compact test band in $(0,\infty)$. Here $C_*$
is bounded, may depend on the fixed data and $z_*$, and is
independent of parity and $r$. All implicit constants in this
argument can depend on $T$.

Choose $w=r^{c_2}$ with $0<c_2<\min(\gamma,0.9c_0/2)$.
After the suffix replacement, the exceptional strips of width
$O_T(w)$ about the finitely many threshold values have total
normalized counting weight
$$
               O_T\big(\ell_Z^\delta(w+e^{-c_0 L}/w)\big)
$$
for this suffix and parity, by Lipschitz majorants in (9).
Outside these strips the replacement costs $O_T(r^\gamma)$ per
term before weighting. Likewise one can apply (9) to the
replaced $G_j$ itself by suppressing the strips with a piecewise
linear cutoff, changing the residue integral by $O_T(w)$.
These estimates include equality at a threshold regardless
of its counting convention. They apply to paths triggered
by either the original or the replacement expression.

Summation costs a bounded factor since
$\sum_Z\ell_Z^\delta=O(1)$ over all length-$l$ suffix paths
by the pressure estimate. In the resulting integrals $r$
has disappeared. The two parities exchange under
$\xi\mapsto-\xi$, with identical coefficients. Thus for
some $c_3>0$, uniformly on $[-T,T]$,
$$
       |A_N(\xi)-A_{N'}(\xi)|+|A_N(\xi)-A_N(-\xi)|
                  =O_T(r^{c_3}),\qquad r'=(N')^{-2}.
$$
The argument works for real cutoffs $N$, with denominators
still integral. Telescoping over successive factors of two
in the scale and using the comparison inside each band gives
(1) and evenness. Uniform Lipschitz bounds for the main term
in (8) give the local Lipschitz property.

## 4. Strict positivity everywhere

Let $\epsilon>0$ be small enough that, for $N$ large, the
$4\epsilon r$ neighborhoods of **both individual arms** of
every exact $q$-pair avoid the order-$N$ holes at $t$.
This is the uniform guard from Section 2. It suffices to find
for each $e\in E$ two points $x_1,x_2\in E$ with
$$
     |x_i-e|\le C_T r,\qquad |x_1-x_2-r\xi|\le\epsilon r .
                                                               \tag{10}
$$
Indeed $x_1$ and $q-3-x_2$ both have the stated margin,
without requiring that their mixed pair have height $q$.
An interval of radius $\epsilon r$ around $x_1$ then survives
at $t$. For $|\xi|\le\epsilon$ use $x_1=x_2=e$.

For the remaining range choose a small fixed relative tolerance
$\tau>0$ with $10\tau T<\epsilon$ and $\tau<1/100$. At a fixed
vertex $j$ choose two distinct allowed left continuations
$z,z'$ with $\Delta=|z-z'|<\tau/4$, possible by positive
dimension and primitivity. For every word $W$ the difference
$|F_W(z)-F_W(z')|$ is $|F_W'(z)|\Delta$ within a multiplicative
factor $e^{\pm\tau}$ by the uniform log derivative estimate.

Follow the decorated path of $e$ until its emitted left word
$P$ first satisfies $\ell_P\le D r$, for a large constant $D$
to be fixed. Then $Dr/16\le\ell_P\le Dr$ for small $r$.
From its end state take a fixed path $A$ to a common vertex
$i$ with $\ell_A<\tau/4$. These paths depend only on the
finitely many end states. For all $w\in[0,1]$,
$|F_P'(F_A(w))|$ is within a factor $e^{\pm\tau}$ of
$B_P=|F_P'(F_A(0))|$, and $B_P\asymp Dr$.

For all sufficiently large real $L$, there is a path $v$
from $i$ to $j$ such that
$$
                e^{-\tau}<e^L|F_{Av}'(z)|<e^\tau .
$$
Apply the count (9) with a nonnegative bump on this interval
and with $A$ as its fixed prefix. The proof of that count
uses the prefix just in the smooth positive initial weight
$|F_A'|^s$ at the starting state. Its residue is strictly
positive by the primitive real eigenprojection. The estimate
is uniform over the finite list of $A$. Take
$L=\log(B_P\Delta/(r|\xi|))$, made sufficiently large by
one fixed choice of $D$. Then $F_{PAv}(z),F_{PAv}(z')$
differ by $r|\xi|$ within a multiplicative factor $e^{\pm3\tau}$.
Both are in $E$ within $Dr$ of $e$. Ordering them by the
desired sign proves (10).

Finally take a packing of $E$ at spacing $(2D+10)r$.
Regularity gives $\gg_T r^{-\delta}$ disjoint surviving intervals
of radius $\epsilon r$, proving the positive lower bound on the
whole compact range. This proves (1) including strict positivity.
It gives the additional uniform conclusion
$$
                     d_{\rm H}(S_N(t),E)\ll_T N^{-2}.
$$
No choice of $D$ independent of $T$ was made.
