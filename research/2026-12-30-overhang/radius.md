# Size of the stable neighborhood

Keep [the notation of the exact fiber](mirrors.md). In the
three-dimensional space of bilinear equations use the chart
$$
 E(x,y)+u+vx+wxy=0,\qquad \|(u,v,w)\|_\infty<1/10 .
$$
The coefficient of $y$ is fixed. Write $R_m$ for the supremum
of ball radii at the origin, capped at $1/10$, for which every
equation in the open ball has a solution on $C^2$. Also let
$I_m$ be the radius of the largest interval centered at $H$
in $\Phi_m(C^2)$, allowing zero. These are different quantities.
We always have $R_m\le c I_m$ with an absolute constant for
large $m$. Indeed a shift of the height by $z$ changes $E$ by
$-z(1+sx)(1+s'y)$, and restoring the coefficient of $y$ to $A$
costs only $O(|z|)$.

**Result.** For each of the three rows, with $e=1,16,1$ respectively,
$$
  \liminf_{m\to\infty}\frac{e\rho}{L^2}\log\frac1{I_m}\ge1 .   \tag{3}
$$
Use $+\infty$ at radius zero. Under the common interval condition
(H) of the graph, both radii satisfy
$$
               \log(1/J_m)=\frac{L^2+O(L)}{e\rho},
                  \qquad J_m\in\{R_m,I_m\}.                   \tag{4}
$$
Conversely a positive $R_m$ for even one sufficiently large $m$
implies (H). In fact an open ball of bilinear equations around
$E$ gives an open set of heights, past shapes and coefficients
around the [realized parameters](mirrors.md#a-sum-in-actual-past-coordinates)
by continuity, clearing denominators and rescaling the $y$
coefficient. In particular, if (H) fails then $R_m=0$ for all
large $m$. This last conclusion is about projective perturbations.
It makes no assertion that $I_m=0$.

For the switched futures $C_N$ of [the charts](charts.md), (4)
holds **unconditionally for every fixed $N\ge24$**, using only
a previously verified Hazel interval in the lower bound on the
radii. The constant in $O(L)$ is then allowed to depend on $N$.
The proof also shows why the limits $N\to\infty$ and $m\to\infty$
cannot simply be interchanged in an argument for (H).

## 1. Range of scales

Write $T_\sigma=T_{\sigma_1}\circ\cdots\circ T_{\sigma_n}$
for an ordered string of products. The identity
$$
              E(T_\sigma z)=D_\sigma(z) E(z)                 \tag{5}
$$
uses the positive product of the factors in (1), with the
coordinates evaluated at the appropriate suffixes. Define
$$
 B_0=(1+gta)(1+dtb),\qquad B_1=(1+gtb)(1+dta).
$$
Then $B_0-B_1=e\rho$ exactly. Consecutive equal bits have
denominator $B_0+O(\rho^2)$ and different bits have denominator
$B_1+O(\rho^2)$. Indeed the next pair lies within $O(\rho)$ of
$(a,b)$ or $(b,a)$, and $t=\rho/\lambda$ with $\lambda$ fixed.
The last factor has denominator $1+O(\rho)$.

Set $p=\rho/B_0$, $q=\rho/B_1$. Thus
$$
  \log(1/p),\log(1/q)=L+O(\rho),\qquad
                 \log(q/p)=e\rho+O(\rho^2).
$$
There is a fixed $K>0$ so that, with
$p_-=p\exp(-K\rho^2)$ and $q_+=q\exp(K\rho^2)$, all strings
and all $z$ in the unit square satisfy
$$
 e^{-K\rho} p_-^n\le D_\sigma(z)\le e^{K\rho}q_+^n .         \tag{6}
$$
Here and below the exponential function has its usual base,
whereas the coefficient $e$ in $e\rho$ is the entry of the table.

Two useful bounds do not grow with $n$.

* The oscillation of $\log D_\sigma$ over the square is $O(\rho)$.
  In fact the logarithm of each denominator has Lipschitz constant
  $O(\rho)$ and the Lipschitz constant of each suffix of length
  $k$ is at most $(2\rho)^k$.
* Flipping any one bit changes $\log D_\sigma(z)$ by $O(\rho)$.
  The changed factor costs $O(\rho)$, later factors do not change
  and the preceding ones have a geometric bound as above.

## 2. Actual gaps

Take $\epsilon=10^{-14}$. For every $n\ge0$ the following open
interval of **positive** $d$, if nonempty, gives missing values
$-d$ of $E$:
$$
  \rho H\exp(K\rho)q_+^n < d
        < \epsilon\exp(-K\rho)p_-^n .                         \tag{7}
$$
Indeed at each length $j\le n$ already forced, the remaining
equation has negative value $-d/D_{\sigma|j}$ with modulus below
$\epsilon$ by (6). [The fiber argument](mirrors.md)
then forces the next product. At length $n$ the modulus exceeds
$\rho H$, a contradiction. The same argument works with the
undivided original $d$ replaced by any number in (7), even if it
depends on the candidate point.

For every integer
$$
                 0\le n\le (L-C_0)/(e\rho)                    \tag{8}
$$
and all large $m$, a sufficiently large fixed $C_0$ ensures the
right endpoint of (7) is at least 100 times the left. The log
of their ratio is
$L+\log(\epsilon/H)-2K\rho-n(e\rho+O(\rho^2))$.
Put
$$
             d_n=\tfrac18\epsilon\exp(-K\rho)p_-^n .
$$
All heights $H-d$ with $d_n/2\le d\le2d_n$ are missing from
$\Phi_m(C^2)$ since the factor multiplying the shifted height in
(2) is between $1/2$ and 2. Taking the greatest integer in (8)
gives
$$
             \log(1/I_m)\ge (L^2-O(L))/(e\rho).
$$
This proves (3) without any common interval assumption.

## 3. How to place a stable equation on each side

For this and the next section suppose there are two projectively
stable equations
$$
              x+y=H+h_+,\qquad x+y=H-h_-                    \tag{9}
$$
on $C^2$, with $h_\pm>0$. Stability here means contact for a
neighborhood of all bilinear coefficients. In a neighborhood of
$x+y=z$, this is equivalent to stability in the sum coordinates.
Indeed for $a'x+b'y+c'xy-z'=0$ near that equation, take
$p_r(x)$ and $p_0(y)$, with $r=c'/b'$, and solve
$(a'+rz')p_r(x)+b'y=z'$. The fixed $Z$ is itself affine in the
past coordinate with shape $r_*$, so these small changes are
also small in the original coordinates.

To get (9) from (H), use the
[transfer lemma](../2026-12-21-transfer/README.md) with the
verified strong connectivity and loops. On the left use the
equal cylinders $B,B$ and on the right use $2^{20},2^{20}$.
In the former the whole sum is below $H$, in the latter it is
above $H$. For the latter assertion each first digit 2 gives
raw value at least $1/(2+4/5)$, and
$2Z(5/14)>.17$. A cylinder expression is a sum of two past
maps up to translations and nonzero factors. Appending fixed
words sends their shapes and coefficients continuously to new
ones and both partial derivatives remain nonzero. Thus the
common interval supplied at the two terminal states gives a
stable equation in each cylinder pair. More explicitly, (H)
transfers to any two initial states, any two actual or prescribed
shapes in $[0,1]$ and either relative sign and nonzero scale.
Append long runs on the 1- and 2-loops and two fixed terminal
segments of the pasts witnessing (H). These segments fix the
shapes to the desired tolerance. The two run lengths of fixed
parities tune the relative scale by density of the rotation
of logarithms of the units $(1+\sqrt5)/2$ and $1+\sqrt2$.
They have no common nontrivial power by their distinct quadratic
fields and conjugates of magnitude below one. Fix the resulting
words and then shrink the parameter neighborhood and interior
interval. This is the same two-run argument as in the linked proof.

For $C_N$ we can instead use $B2^N,B2^N$ and $2^N,2^N$,
ending at the Hazel all-2 state. The corresponding (H) there
follows from the [verified table](../2026-12-20-width/README.md)
and the [all-2 row](../2026-12-21-transfer/README.md).
In both cases the two shapes agree and tend to $\sqrt2-1$.
One need not estimate the size of the shape neighborhood for any
particular $N$. Simply append more twos on both arms if needed.
This proves (9) for each such $C_N$ independently of the original
graph's (H).

## 4. Lower bound on the radius

Consider $E+G$ where $G=u+vx+wxy$ has norm
$\delta=\max(|u|,|v|,|w|)>0$. We prove stability throughout
$$
            \delta\le\exp\bigl(-(L^2+C_1 L)/(e\rho)\bigr)      \tag{10}
$$
for $C_1$ sufficiently large and $m$ large. All constants in
this section may depend on (9).

First choose among the three true contacts whose addresses begin
$00,01,10$, fixing the remaining digits to zero. At two of them
the first coordinates are separated by at least $c\rho$, and
the third is at distance at least $c$ from both for a fixed
$c>0$. Some one of the three evaluations of $G$ has modulus at
least $c'\rho\delta$. In fact on $y=J(x)$, multiplication by
$A+Vx$ turns $G$ into the quadratic
$$
          Au+(Vu+Av+Hw)x+(Vv-Aw)x^2 .
$$
The coefficient map has a bounded inverse for large $m$.
Lagrange interpolation in these three nodes costs $O(1/\rho)$,
which proves the claim. Denote the selected value by $g_0$.
Keep its first two bits fixed. Everywhere in this product
$G=g_0(1+O(\rho))$ since the diameter is $O(\rho^2)$ and
the Lipschitz bound is $O(\delta)$.

At a further word $\sigma$ including these two bits, after
substitution and multiplication by the positive common
denominator divided by $\rho^{|\sigma|}$, the equation becomes
$$
            E(z)+\frac{G(T_\sigma z)}{D_\sigma(z)}=0.          \tag{11}
$$
It is still bilinear. This also follows by applying (1) one step
at a time, since multiplication by both denominators clears
any bilinear form. If $g_0>0$ choose $h=h_-$, otherwise choose
$h=h_+$. It suffices to find a string satisfying
$$
           \log D_\sigma(0,0)=\log(|g_0|/h)+O(\rho).         \tag{12}
$$
Then (11) differs from the corresponding equation in (9)
by $O(\rho)$ uniformly, by the oscillation estimate. Uniform
control gives coefficient control by evaluation at the four
corners. Thus it has a solution and so does the original equation.

To verify (12), let
$$
                n_0=\lceil (L+C_2)/(e\rho)\rceil
$$
with a fixed $C_2>1$. At length $n\ge n_0$, start with a
continuation repeating the second bit and end with an alternating
continuation. Flip one bit at a time between them. The endpoint
values of $-\log D_\sigma(0,0)$ are
$$
      n\log(1/p)+O(\rho+n\rho^2),\qquad
      n\log(1/q)+O(\rho+n\rho^2)
$$
respectively. These estimates include the fixed initial bits.
The interval between these two actual values is traversed to
within $O(\rho)$ by the single flips. Its upper endpoint at length
$n$ exceeds the lower endpoint at length $n+1$, since the
difference is at least $n(e\rho-O(\rho^2))-L-O(\rho)$.
The other overlap inequality is immediate by the same estimates.
Hence the covered half-line starts no later than
$(L^2+O(L))/(e\rho)$, even when the requested length is extremely
large. In (10) take $C_1$ sufficiently large. Since
$|g_0|\le3\delta$, the desired logarithm belongs to this range.
This proves (12), then (10) and finally (4). In particular it is
the difference in the **two** contraction rates, even when very
small, that determines the leading constant.

## 5. Uniformity under the switches

For each fixed $m$, the stable radii for $C_N$ decrease to the
one for $C$. Indeed for every bilinear equation having contacts
on all $C_N^2$, compactness and nesting give a contact on $C^2$.
Apply this to every point of each open ball smaller than the
limiting radius. Thus uniform positivity in $N$ at one sufficiently
large $m$ is already equivalent to (H) for the original graph
in the following sense. There exists such an $m$ with uniform
positivity if and only if (H) holds. The estimate in section 4
for a fixed switch time supplies no uniform bound in $N$.
