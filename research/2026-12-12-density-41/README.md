# Power-rate Lebesgue density at Berstein's left endpoint

Let $q=41/10$, let $C$ be the continued-fraction set on digits 1 and 2
with integer part zero, and put $S=3+C+C$. Write $|E|$ for Lebesgue
measure. The result proposed for review is that **for some $\eta>0$**

$$
 |[q-r,q+r]\setminus S|=O(r^{1+\eta})\qquad(r\downarrow0).
 \tag{1}
$$

Since $S\subset L_3\cap M_3$, the same estimate holds for the missing
part of either spectrum. In particular, a gap with near edge at distance
$d$ from $q$ has width $O(d^{1+\eta})$ as $d\to0$. Indeed, a gap
reaching distance $2d$ would already violate (1) at $r=2d$ for small
$d$. No open gap can abut $q$.

This controls the **sum** of missing lengths even in the single-3
model. The [previous asymptotic bound](../2026-11-26-unbounded-return-scales/README.md)
controlled individual relative widths by an inverse power of a logarithm.
We give no numerical value of the exponent or cutoff. Retain the
[explicit finite-radius estimates](../2026-11-27-tight-4p1/README.md).
Arbitrarily thin gaps are compatible with (1). In particular, (1) does
not prove Berstein's conjecture or settle interior at $q$.

## 1. Spectral construction

Use the outward maps $F_w$ of the
[pinned proof](../../upstream/Markov_interior/old/PROOF.md), composing
$t\mapsto 1/(a+t)$ in reading order. The two binary maps preserve
$J=[1/3,3/4]$. A marked 3 between two arbitrary binary tails gives
height at least $3+2/3$. All other heights are at most $2+2(4/5)$,
using the invariant ternary interval $[1/4,4/5]$. This proves the
Markov assertion. Concatenate increasingly long centered blocks with
increasing runs of 2s. At the marked positions both continued fractions
converge to the desired ones by cylinder contraction. The other positions
satisfy the same upper bound in the limit, since truncation of the past
has uniformly vanishing error. This proves the Lagrange assertion too.

Set $D(t)=11/10-t$, $U=F_{12}$, $V=D\circ F_{21}$, $I=U(J)$.
Use the first two [paired returns](../2026-11-24-near-4p1/binary-exact-fiber.md).

| Name | $P$ | $Q$ |
|---|---|---|
| A | 12221 | 22112 |
| B | 1221122 | 2212211 |

Direct matrix multiplication gives $H_i=U F_{P_i} U^{-1}=V F_{Q_i} V^{-1}$.
Use the four increasing maps $H_i^2 H_j^2$ on $I$, with equal probabilities.
For **any** composition $h$ of these maps we have

$$
 q+h(X)-h(Z)\in S,\qquad
 X=F_{1212}(x)\ \text{or}\ F_{122}(x),\quad Z=D F_{2112}(z),\quad x,z\in C.
 \tag{2}
$$

Indeed $h(X)$ and $D h(Z)$ have matching inserted blocks followed
by independent binary tails. Both inputs are in $I$ and, on all of
$J^2$, the first choice has $X-Z>1/300$ and the second $Z-X>1/300$.
The free tails are essential here. Taking only differences of exact
witnesses would have [upper box dimension below one](../2026-11-24-near-4p1/capped-fiber.md).

## 2. Two analytic inputs

We give details of both estimates in [regularity.md](regularity.md).
Only the transfer-operator estimate is imported. In particular the
second estimate needs uniform constants under changes of coordinates.

* For the four maps above write $p_w$ for the product weights, $h_w$
  for the composition, and $\sigma_w(y)=-\log h_w'(y)$. For any smooth
  test $f$ supported in a fixed bounded interval and $t>0$,
  uniformly for $y\in I$,
  $$
  \sum_w p_w f(\sigma_w(y)-t)=
  \chi^{-1}\int f(u)\,du+O(e^{-\kappa t}\|f\|_{C^k}).
  \tag{3}
  $$
  The sum runs over all finite words, including the empty word, with
  $\chi,\kappa>0$ and some finite $k$. Thus weights in any fixed bounded
  window are uniformly bounded in total.
* There is a probability $\mu$ supported on $C$ and a $\beta>0$ such
  that for independent $x,z$ with law $\mu$, the law $\nu$ of
  $g(x)+j(z)$ satisfies, for a fixed smooth compactly supported
  nonnegative probability kernel $\phi$ and $\phi_a(v)=a^{-1}\phi(v/a)$,
  $$
  \|\nu-\nu*\phi_a\|_{\rm TV}\le C_0 a^\beta,\qquad 0<a<1 .
  \tag{4}
  $$
  The law has a density. Constants are uniform for maps on $J$ with
  bounded $C^2$ norms and derivatives bounded away from zero in absolute
  value. Both orientations are allowed.

## 3. A weighted family on each annulus

Fix a sign $\tau=\pm1$ and use the corresponding choice in (2), so
$\tau(X-Z)>1/300$. Take a power $b$ of the first of the four maps with
$\sup_I b'\asymp\sqrt r$. This is possible by stopping at the first
crossing, since derivatives are bounded below at one step and all
compositions have bounded distortion. Indeed the logarithmic derivative
of a composition has uniformly bounded derivative by summing a geometric
series. Put $\delta=\sqrt r$, $y=b(y_0)$ for a fixed $y_0\in I$, and

$$
 D_r=\tau(b(X)-b(Z))/\delta,\qquad t=\log(\delta/r).
$$

We have $0<c\le D_r\le C_1$ uniformly. For $u_w=\sigma_w(y)-t$ in any
fixed compact window, Taylor expansion gives

$$
 Y_w=\frac{\tau}{r}\big(h_w b(X)-h_w b(Z)\big)
       = \exp(-u_w)D_r+O(\delta).
 \tag{5}
$$

Indeed $h_w'(y)=(r/\delta)\exp(-u_w)$ and
$\sup|h_w''|\ll h_w'(y)$. The two summands defining $Y_w$, each
centered by subtracting its signed value at $y$ before division by
$r$, have uniformly bounded $C^2$ norms and absolute derivatives
uniformly bounded below as functions of $x,z$. This follows from
$b'\asymp\delta$, $|b''|\ll\delta$ and the fixed seed maps. Thus (4)
holds uniformly for these laws.

Take a nonnegative smooth compactly supported cutoff $\psi$ equal to
one on all $\log(D/v)$ for $D\in[c,C_1]$ and $1/2\le v\le3$.
Let $\rho_r=\sum_w p_w\psi(u_w)\operatorname{Law}(Y_w)$, a finite
positive measure of uniformly bounded mass by (3). By (2), it is
supported on $\{v:q+\tau r v\in S\}$. Its distance in total variation
from its smoothing at scale $a$ is $O(a^\beta)$ by (4).

On $1\le v\le2$, use (5) in the smoothed density at a cost
$O(\delta a^{-2})$ by the derivative bound on $\phi_a$. Conditional
on $x,z$, apply (3) with $f(u)=\psi(u)\phi_a(v-\exp(-u)D_r)$.
Its $C^k$ norm is $O(a^{-k-1})$ uniformly. We obtain

$$
 (\rho_r*\phi_a)(v)=
 \frac1\chi\int_0^\infty \phi_a(v-l)\frac{dl}{l}
 +O\big(\delta a^{-2}+e^{-\kappa t}a^{-k-1}\big).
$$

The substitution $l=\exp(-u)D_r$ removes the dependence on the seed
because $\psi=1$ throughout the integrand's support for small $a$.
Take $a=r^\theta$ with $0<\theta<\min(1/4,\kappa/(2k+2))$.
Both errors tend uniformly to zero, and the main term tends uniformly
to $1/(\chi v)$. The smoothed density is therefore at least $1/(4\chi)$
on the entire annulus for sufficiently small $r$.

The original measure gives zero mass to the missing part of this
annulus. By (4) the normalized missing length is $O(a^\beta)$.
Multiplication by $r$, followed by summation over $r/2,r/4,\ldots$
on both sides, proves (1) with $\eta=\theta\beta$.

## Status and replay

Recorded on 2026-12-12 using the following sources.

- Berstein `88870cc9570fb14eced40600f8026471eecb5768`.
- Pinned verify-freiman-constant `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`.
- Also consulted the verification guide of the separate read-only
  checkout at `c7d8da21356bae6b8ad4e0b545cea8fd48dbb5b0`. Its local
  manuscript and certificate tables are not premises.

From the Berstein root the following passed.

```sh
python3 -B research/2026-11-24-near-4p1/binary-exact-fiber-audit.py
python3 -B research/2026-11-26-relative-log-mesh/verify.py
python3 -B research/2026-12-12-density-41/verify.py
python3 scripts/check_upstream.py
python3 -m unittest discover -s tests -v
python3 scripts/render_intervals.py --check
```

The new replay checks the matrix identities, both sign seeds, binary
pressure, both systems' separation and derivative inequalities, and
the optional guard and cap seams by rational arithmetic. The renewal,
frequency and limiting arguments are mathematical proofs for review.
There is no Lean check, interval-table replay or new registry entry.

**Next question.** Does the [single uniform band](interval-criterion.md)
exist for any one accessible pair of guarded suffixes? The linked
reduction proves why that would give an actual neighborhood of 4.1.
Even then, connecting it to the component through 4.52 would remain.
