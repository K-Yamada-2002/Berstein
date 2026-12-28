# A restricted right endpoint and a necessary symbolic pattern

Here we work with the [marked model](README.md) and also give explicit
necessary conditions for the **unrestricted** ternary spectra. Put

$$
s=2-\sqrt3,\quad \rho=s^2,\quad x=\sqrt3-1,\quad
Y=F_{13},\quad y=Y(x)=\tfrac12+\tfrac{\sqrt3}6,\quad
\beta=3+x+y=\tfrac52+\tfrac{7\sqrt3}6.
$$

With $D(t)=(t-x)/(t+1+\sqrt3)$ one has
$D F_{12}=\rho D$. For $c=1/2-\sqrt3/6$ one also has
$(Y(t)-y)/(Y(t)-c)=sD(t)$. The matrix identities, the polynomial
signs and the estimates below use only $\mathbb Q(\sqrt3)$ and are
checked by [annuli.py](annuli.py). All terminating decimals are exact.

## Three families of entries

Join the following two prefixes by a central 3, both read outward.
The last column gives the offset **divided by** $\rho^n$ from
$\beta$ for which the indicated cell accepts all targets.

| Family | $n$ | First prefix | Second prefix | Row, band | Offset divided by $\rho^n$ |
|---|---|---|---|---|---|
| A | $\ge2$ | $(12)^n1$ | $13(12)^{n-1}11$ | 972, 1 to 16 | $[-.13,-.015]$ |
| B | $\ge2$ | $13(12)^{n-1}111$ | $(12)^n13$ | 142, 1 to 35 | $[-.04,-.008]$ |
| C | $\ge1$ | $(12)^n132$ | $13(12)^n11$ | 743, 1 to 35 | $[.031,.037]$ |

In all three cases the first prefix has odd length and the second
even. After `12` or `1312` the suffix state is `2`, preserved by `12`.
For $r=\rho^n$, the matrix
$K(r)=\operatorname{adj}(D)\operatorname{diag}(r,1)D$ represents
$F_{12}^n$ up to positive scale. Indeed this holds at $\rho$ by
direct computation, and $\det D>0$. Use $K(r/\rho)$ for the shorter
power. Both prefix matrices are affine in $r$. Pull the physical
equation $z+w=T-3$ into the indicated cell as for
[ordinary entries](README.md#ordinary-entries).

At each extreme offset $T=\beta-rd$, each of the six test forms
is a polynomial $c_0+c_1r+c_2r^2+c_3r^3$. Bilinearity in the two
matrices and affinity in $T$ give the degree bound. Compute the
coefficients from values at $0,1,-1,2$. In all 36 tests $c_0=0$ and

$$
c_1+\min(0,c_2)R+\min(0,c_3)R^2>0
$$

with $R=\rho^2$ for A and B, $R=\rho$ for C. This proves the six
strict inequalities for all allowed $n$. Affinity in $T$ fills each
interval. Apply [recurrence](cover.md) for the legal continuations.

### Controlling all competing heights

Write the two arms in the order $\xi,Y(\eta)$, reversing if necessary.
At distance at least 3 the length-five window is contained in one
legal arm. Among legal windows with central digit 3 the 75 tests
give the upper bound $1165/266<4.38$ using free tails in $J$.
Digits below 3 give heights below 4. The only other 3 to consider is
at distance two on the $Y$ side. Its height is $3+\eta+Y(\xi)$.
The mark dominates it exactly if $\xi\ge\eta$ since $Y$ is increasing
and strictly contracting. Cancel the increasing common power of
$F_{12}$ in the two arguments. The required comparisons of remaining
prefixes, from A through C, are

$$
\min F_{121}(J)>\max F_{11}(J),\quad
\min F_{1213}(J)>\max F_{111}(J),\quad
\min F_{132}(J)>\max F_{11}(J).
$$

These are all strict even with arbitrary remaining tails in $J$.
The same proof works for $\beta$ with $\xi=\eta=x$ and equality of
the two marked heights. The arms are then legal. The legal padding
and concatenation argument in the [ordinary proof](README.md#ordinary-entries)
applies to all three families and to this equality case as well.

For fixed $n$, A and B overlap. Since $.13\rho>.008$, consecutive
pairs also overlap. Since $\beta-.13\rho^2<4.5201182$, they continue
the ordinary interval all the way to $\beta$.

## Exclusions on the other side

Consider the closed windows

$$
W_k=\beta+2\sqrt3\,\rho^k[.0013,.0025],\quad k\ge1.
$$

Suppose a ternary maximum at a mark belongs to $W_k$, initially
without any forbidden words. These steps give a necessary pattern.

1. All ternary tails lie in $J'=[.2637,.7914]$, a strictly invariant
   interval. The mark is 3. Up to reflection one arm $\xi$ starts
   with `12` and the other has the form $Y(\eta)$. Indeed two `13`
   starts are too high, two starts at most `12` in value are too
   low, and even the largest `11` with the largest arbitrary arm
   is too low. Starting with 2 or 3 gives still smaller values.
   The competitor at distance two implies $\xi\ge\eta$. Thus $\xi>x$.
2. Write $\xi=F_{12}^nY(T)$ with $n\ge1$, by the first departure
   above $\overline{12}$. Set $r=\rho^n$ and
   $h=(\lambda_0-\beta)/(2\sqrt3)$.
   Put $U(z)=D(Y(z))$, $V(z)=-D(z)$,
   $[L,H]=U(J')$ and $[l,h_0]=[V(F_{11}(\max J')),V(\min J')]$.
   Inverting the two fractional coordinates gives

$$
\frac{h}{r}=\frac{U(T)}{1-rU(T)}
       +\frac{sD(\eta)}{6r(1-sD(\eta))}.
$$

   Since $\eta\le\xi$, this is at most
   $H/(1-\rho H)+sH/(6(1-\rho sH))<.0177$.
   As $.0177\rho<.0013$, one has $n\le k$, hence $h/r\le.0025$.
   If $\eta\ge x$ the first term alone exceeds this.
3. Thus $\eta=F_{12}^m(W)$, with $m\ge0$ and $W$ beginning with
   `11`, `2` or `3`. We have $l\le V(W)\le h_0$. If $m\ge n$ then
   $h/r\ge L-s h_0/6>.0025$. If $m\le n-2$, the magnitude of
   the negative second term is at least $l/(6s\rho(1+sl))$,
   larger than $H/(1-\rho H)$. Therefore $m=n-1$. Now

$$
\frac{h}{r}=f(U(T),r)-g(V(W),r),\qquad
f(u,r)=\frac{u}{1-ru},\qquad
g(v,r)=\frac{v}{6s(1+rv/s)}.
$$

4. The difference increases with $r$ and with the values of $T,W$.
   Its upper bound $f(H,\rho)-g(l,\rho)<.00031$ forces $n<k$.
   Write $q=F_{12}(\max J')$. The two inequalities

$$
f(U(q),\rho)<g(l,\rho),\qquad
f(H,\rho)<g(V(F_{11}(q)),\rho)
$$

   force $T=Y(z)$ and $W=F_{11}(Y(b))$ for some tails $z,b$. In
   particular the first arm begins with $(12)^n1313$.

The remaining checks in `forced()` sharpen this necessary pattern.
Put $p=F_2(\min J')$ and $j=F_{11}(\max J')$.
The inequality $f(H,\rho)<g(V(F_{11}Y(p)),\rho)$ forces $b$ to
start with 1. The competitor at the 3 immediately after $(12)^n1$
has height $3+T+F_{12}^nY(Y(\eta))$. Compare it to
$3+F_{12}^nY(T)+Y(\eta)$. By contraction, $T\le Y(\eta)<y$.
If $n\ge2$, the inequalities

$$
f(U(Y(p)),\rho^2)<g(l,\rho^2),\qquad
f(U(y),\rho^2)<g(V(F_{11}Y(j)),\rho^2)
$$

force $z$ to start with 1 and $b$ with `12` or `13`.

### Scope

Since $1\le n<k$, $W_1$ is disjoint even from $M_3$. Any finite
ternary supremum is realized as a maximum on a sequence by shifting
to approximating positions and taking a compactness limit. The same
applies to forward limsups by shifts tending to infinity. For every
$k$, the window $W_k$ is disjoint from the marked model even if the
only ban on either arm is `1313`. In contrast, for $k\ge2$ these
windows are below $4.520771$, and inside the previously proved
[unrestricted common component](../2026-11-23-right-of-452/README.md).

Finally $.037\rho<2\sqrt3\cdot.0013<2\sqrt3\cdot.0025<.031$.
Thus $W_k$ separates the C intervals for $k+1$ and $k$. As
$k\to\infty$ this proves both the exact restricted right endpoint
and infinitely many different components of the interior of the
marked model above it.
