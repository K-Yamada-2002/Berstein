# Two-word projective fibers and extremely small stable radii

Independent reconstruction of the chart, exact fiber, nonsquare
determinant, and **unconditional upper-radius** parts of the owner
submission [50106df](https://github.com/K-Yamada-2002/Berstein/tree/50106dfb898e3ea4895f8a86abd7b3ad1f26f594/research/2026-12-30-overhang).
These statements use the original three tail languages (cp35, nine, low)
only. No assertion is made here about the submitted lower-radius
estimates, the polynomial-lookahead candidate counts, or switched
futures. In particular no nondegenerate stable interval is proved at
4.1, the transfer hypothesis (H) remains open, and the spectrum
interval registry is unchanged.

## 1. Exact chart

The digit maps are $F_i(x)=1/(i+x)$, composed in word order.
For each of the three [literal ban sets](bans.json), start at the
context `3` in the forbidden-prefix graph. Let $K$ be the compact
set of all continued-fraction tails from that context. Put
$$
 B=3133,\quad m_*=[0;\overline{3133}],\quad
 M_*=[0;\overline{1333}],\quad r_*=[0;\overline{3313}],
 \quad Z(x)=\frac{(x-m_*)(1+r_*M_*)}{(M_*-m_*)(1+r_*x)}.
$$
Then $C=Z(K)$ has hull $[0,1]$. On this coordinate $f_B=ZF_BZ^{-1}$
is multiplication by $\tau=(2807-53\sqrt{2805})/2\in(1/3000,1/2500)$.
The minimum cylinder starts with $B$, returns to the initial context,
and is disjoint in hull from any other cylinder differing before
completion. Thus $C\cap[0,\tau^m]=\tau^m C$.

For all three languages each of the following words returns to the
initial context. In each row write
$f_P(x)=a+\lambda x/(1+gx)$,
$f_Q(x)=b+\lambda x/(1+dx)$, and $H=a+b$.

| $P$ | $Q$ | $e$ |
| --- | --- | ---: |
| 321333 | 331233 | 1 |
| 32121333 | 33121233 | 16 |
| 33312333 | 33213333 | 1 |

The exact matrix calculation gives
$$
 .07<a<b<.1,\quad .16<H<.17,\quad b-a>.001,
 \quad 10^{-8}<\lambda<10^{-5},\quad -.01<g<d<0,
 \quad -.01<\lambda+ag<0,
 \quad ag=bd,\quad (g-d)(a-b)=e\lambda .
$$
Moreover the only possible prefix pairs for
$(x,y)\in C^2$ with $|x+y-H|\le10^{-12}$ are $(P,Q)$ and $(Q,P)$.
This is an exclusion of all other prefix pairs, not an approximate
root search. At either allowed pair the minimum sum is $H$, attained
only at its two left endpoints and hence followed immediately on
the left by a gap of this projected sum.

## 2. Exact nontrivial fiber in realizable pasts

Fix $m\ge6$, $t=\tau^m$, $\rho=\lambda t$, $L=\log(1/\rho)$,
$A=1-(\lambda+ag)t$, $V=(g+d)t$. Define
$$
 U(x)=a+\frac{\rho x}{1+gtx},\quad
 W(x)=b+\frac{\rho x}{1+dtx},\quad E(x,y)=A(x+y)+Vxy-H .
$$
The maps $U,W$ are $f_{PB^m},f_{QB^m}$ and map $C$ into $C$.
Exact symbolic expansion gives
$$
 E(Ux,Wy)=\frac{\rho E(x,y)}{(1+gtx)(1+dty)}. \tag{1}
$$
Both partial derivatives of $E$ exceed $1/2$ on the unit square.
Let $\epsilon=10^{-14}$. If
$-\epsilon\le E(x,y)\le\min(\epsilon,\rho/10)$, then
$|x+y-H|\le\epsilon+3t<10^{-12}$, so the initial words are
one of the two isolated pairs. In the first orientation
$x=f_P(x_0),y=f_Q(y_0)$ with $x_0,y_0\in C$.
Since $E(a,b)=-\rho H$ and all coordinate increments are
nonnegative, $E\ge-\rho H$, and
$$
 \lambda(x_0+y_0)\le2\rho(H+1/10)<\rho.
$$
Thus both $x_0,y_0<t$, and the leftmost cylinder property implies
they lie in $tC$. The second orientation is symmetric.

This proves exactly that the entire fiber $E=0$ on $C^2$ has
two inverse branches and admits unique addresses over
$T_0=(U,W),T_1=(W,U)$. Every address gives a fiber point because
the maps contract and (1) implies its residual tends to zero.
Distinct branches have disjoint first-coordinate intervals
and gaps bounded below by a positive constant for large $m$.
Each first-coordinate derivative lies between $\rho$ and
$\rho\exp(O(\rho))$. Covers by the $2^n$ cylinder pairs give
an upper bound on dimension; the uniform binary measure gives
the lower bound by separation after $n$ steps. Equivalently the
second coordinate is the decreasing projectivity
$$J(x)=(H-Ax)/(A+Vx),$$
with derivative bounded and bounded away from zero on $[0,1]$.
Consequently
$$\dim_H\{(x,y)\in C^2:E(x,y)=0\}
   = \frac{\log2}{L+O(\rho)}.$$

The two returning words also give genuine periodic pasts:
take their reverse continued-fraction values $r_1,r_2$ at the
end of descent to context `3`. The common reversed suffix
$B^m$ read backwards implies $r_i=r_*+O(t)$ by projective
contraction. Each $p_{r_i}\circ Z^{-1}$, where $p_r(z)=z/(1+rz)$,
is a positive affine transform of $p_s,p_{s'}$ with
$s,s'=O(t)$. The pole of each is the repelling fixed point of
the corresponding return map: transposing a digit matrix
reverses its word, and if $r_i$ is the positive fixed point
of the transpose then $-1/r_i$ is the other fixed point of
the original matrix. Equation (1) implies the conjugacy
$JU=WJ$, so the repelling points correspond. In homogeneous
coordinates this gives $V=A(s+s')+Hss'$, also when a pole is
at infinity. Hence (1) is the fiber of an actual past sum:
$$
 E(x,y)=(1+sx)(1+s'y)(\Phi_m(x,y)-H),\qquad
 \Phi_m=(A+Hs)p_s(x)+(A+Hs')p_{s'}(y).
$$
For all sufficiently large $m$, each summand is increasing
with derivative $1+O(t)$ uniformly on its unit interval.

There is an exact obstruction to transferring this fiber
to one marked Perron height by arbitrary *finite* digit prefixes.
The raw return matrices $X,Y$ of $PB^m,QB^m$ have determinant
one and equal trace $T\ge400$: equality at powers 0 and 1
extends by the recurrence with block trace 53. Also
$\operatorname{tr}(XY^{-1})=2+e$. Their return matrices in
normalized coordinates are
$\rho^{-1/2}\left(\begin{smallmatrix}\rho+agt&a\\gt&1\end{smallmatrix}\right)$
and the analogous one with $b,d$. Thus the raw projectivity
corresponding to $J$ has integer matrix $X+Y-T\operatorname{Id}$,
whose square is $(T^2-4-e)\operatorname{Id}$.
Its absolute determinant is a nonsquare, since
$(T-1)^2<T^2-4-e<T^2$. If it agreed with an equation
$3+F_u(x)+F_v(y)=q$ at even three distinct contacts,
composition with the two rational unimodular digit maps
would identify a rational projectivity with the reflection
$z\mapsto q-3-z$. Then $q$ is rational and the absolute
determinant square class is trivial, a contradiction.

## 3. Unconditional upper bound on the possible interval radius

Let $I_m$ be the largest radius of a real interval centered at
$H$ contained in $\Phi_m(C^2)$, allowing radius zero. This
radius is not the same as stability under all three projective
parameters. We establish
$$
 \log(1/I_m)\ge \frac{L^2-O(L)}{e\rho}
 \qquad (m\to\infty),
$$
using $+\infty$ at radius zero. The bound does not assert
that any positive $I_m$ exists.

Under a string $\sigma$ of $n$ branches, (1) gives
$E(T_\sigma z)=D_\sigma(z)E(z)$ with $D_\sigma$ the product
of the positive residual factors. Set
$$
 B_0=(1+gta)(1+dtb),\qquad B_1=(1+gtb)(1+dta).
$$
Then $B_0-B_1=e\rho$. Between two successive branches the
denominator is $B_0+O(\rho^2)$ or $B_1+O(\rho^2)$ because the
remaining suffix is within $O(\rho)$ of the next pair of
endpoints, and $t=\rho/\lambda$ with $\lambda$ fixed.
The final denominator is $1+O(\rho)$. With
$p=\rho/B_0$, $q=\rho/B_1$, some fixed $K>0$ therefore gives
$$
 \exp(-K\rho)p_-^n\le D_\sigma(z)\le\exp(K\rho)q_+^n,
 \quad p_-=p\exp(-K\rho^2),\quad q_+=q\exp(K\rho^2).
$$
Here $\log(1/p_-)=L+O(\rho)$ and
$\log(q_+/p_-)=e\rho+O(\rho^2)$.

If a positive $d_0$ satisfies
$$
 \rho H\exp(K\rho)q_+^n< d_0 <
 \epsilon\exp(-K\rho)p_-^n,
$$
then $-d_0$ is absent from $E(C^2)$. Otherwise through each
of the first $n$ forced inverse branches the residual is
negative with modulus less than $\epsilon$; the inverse
branch can be taken by Section 2. At depth $n$, its modulus
exceeds $\rho H$, contradicting that same argument.
This also covers $n=0$.

For sufficiently large constant $C_0$, choose
$n=\lfloor(L-C_0)/(e\rho)\rfloor$. The ratio of the right
and left ends of the missing-value interval above is then
at least 100, by the two logarithmic estimates. With $d_n$
one eighth of the upper end, all $d_0\in[d_n/2,2d_n]$
are absent. The multiplicative factor relating $E$ to
$\Phi_m-H$ lies between $1/2$ and 2 for large $m$, so
$H-d_n$ is absent from $\Phi_m(C^2)$. Taking logarithms of
$I_m\le d_n$ gives the displayed estimate. This is a gap in
the indicated **projection**, not a gap in $M$ or $L$.

## Reproduction

The independently reconstructed literal prefix graphs have
128, 20 and 10 reachable live states from context 3. The
rational-matrix checker selects extrema by alternating order
on the live graph; it encloses normalized hulls via rational
corner evaluations and recursively discards all 559
strictly separated pairs over the nine cases. Maximum depth
is 16; all retained pairs have one of the two required
prefixes. All comparisons are rational, with no floating
point tolerance. The separate symbolic matrix checker uses
SymPy 1.14 and checks the covariance by exact polynomial
coefficient comparison, along with trace and determinant
identities. Original owner receipts were also regenerated
byte-identically, with 72 whole-word comparisons passing;
those comparisons are not a proof of the unreviewed lower-radius
or candidate-count assertions.

From this directory:

```sh
set -eo pipefail
python3 -BS isolations.py | cmp - isolations.json
python3 -B mirrors_independent.py | cmp - mirrors_independent.json
```
The first needs only the standard library; the second
requires SymPy. No mutable upstream data or interval
certificate is needed.
