# Arbitrarily long delays after the first departure

Use the [notation and sign estimates](README.md) and put
$P_p(u)=u/(1+pu/s)$. Define

$$
 a=5/2-s,\quad g=\frac{5r}{(1+\varphi(2+\alpha))^2},\quad
 d(p)=P_p(-ra)+P_p(a),\quad p=(-r)^n.
$$

For each $n\ge16$ the point $Q_n=q_n(d(p))$ belongs to $L_3\cap M_3$.
Its **only** marked Markov realization, up to reversal, has central 3
and arms

$$
 1^n\,12\,1^\infty,\qquad 1^n\,21\,1^\infty.
$$

Moreover for every independent $m\ge16$ define

$$
 J_{n,m}=Q_n-(-r)^{n+m}g[0.10121,0.10127].
$$

Every marked Markov maximum in $J_{n,m}$ forces both prefixes
$1^n\,12\,1^m$ and $1^n\,21\,1^m$, up to reversal. A further
`131` must have its 3 at distance

$$
 n+m+4,\quad n+m+5,\quad\text{or}\quad n+m+7
$$

from the mark. Each option occurs alone in uncountably many
examples in both spectra. Thus even **after** skipping the initial
run of ones, a fixed upper bound on the distance to the last
exceptional `131` is insufficient. The points $Q_n$ themselves
need only the central `131`.

[Exact bounds](constants.py) · [Classification and witnesses](constants.json).
The proof uses no finite-precision projection.

## The first two letters

Write $f_i(z)=1/(i+z)$. A direct substitution gives

$$
 G(t)=T(f_2(T^{-1}(t)))=a-\frac{(g/r)t}{1+bt},
 \qquad b=\frac1s-\frac{\varphi}{1+\varphi(2+\alpha)}.
$$

We have $0<b<0.139$, $0.069<g<0.070$. In $T$ coordinates the
two prefixes `12` and `21` therefore act by

$$
 -rG(t)=-ra+\frac{gt}{1+bt},
 \qquad G(-rt)=a+\frac{gt}{1-rbt}.
$$

In particular their derivatives agree at 0. The two infinite
binary arms give exactly $Q_n$. Every other digit is at most 2,
so this is a maximum, and increasing blocks separated by 2s
give a Lagrange realization. Since $d(p)$ stays in
$[0.163118,0.163120]$, these are distinct points approaching
$q_*$ from alternating sides.

For either $Q_n$ or $J_{n,m}$ we may strip $n$ initial ones by
the [sign argument](README.md#sign-and-scale). In detail, put
$u=r^{16}$ and $\epsilon=2u(0.422)^2/(s-u\cdot0.422)$.
The normalized target differs from $(1-r)a$ by at most
$\epsilon+u\cdot0.070\cdot0.10127$. It belongs to $D$.
Replacing the two nonlinear terms by their linear versions
costs at most another $\epsilon$. Enclose all ternary digit
cylinders of length two by applying the digit maps to
$[5/19,19/24]$. Out of 45 unordered pairs, only `12 / 21`
can meet the resulting interval. This uses all ternary tails
before imposing any further height conditions.

## The new origin

After these two prefixes write $t_i=T(z_i)$ for the remaining
two tails. With $(A_i,b_i)=(-ra,b),(a,-rb)$ respectively, put
$U_i(t)=A_i+gt/(1+b_it)$. The exact change in normalized target
divided by $g$ is the sum of

$$
 \frac{P_p(U_i(t_i))-P_p(A_i)}g
 = t_i F_i(t_i),\qquad
 F_i(t)=\frac1{(1+b_i t)(1+pU_i(t)/s)(1+p A_i/s)}.
$$

Here $-r\cdot0.422\le t_i\le0.422$. Both $U_i(t_i)$ and
$A_i$ are $T$ coordinates of ternary words, of magnitude at
most $0.422$. The most negative possible product $b_i t_i$
is bounded below by $-0.139r\cdot0.422$. The rational checks give
$0.94<F_i<1.026$.

Let $k\le l$ count the next initial ones in the remaining tails.
For finite $k$, the sum has sign $(-1)^k$ and magnitude at least

$$
 r^k(0.191\cdot0.94-r\cdot0.422\cdot1.026)>0.014r^k.
$$

Indeed the other term has the same sign or pays at least one
additional factor of $r$. Zero forces $k=l=\infty$, proving
uniqueness at $Q_n$. The same proof at $p=0$ shows that
$(1-r)a=0.1631189606246\ldots$ in the fixed sum set $C$ has a
unique pair up to reversal. This is where a fine projection first
required unusually long stems.

## Forcing an exception at the second scale

For $J_{n,m}$ the sum is $(-r)^m d$ with
$d\in[0.10121,0.10127]$. The preceding lower bound rules out
$k<4$. For $k\ge4$ each nonzero term after removing its own
power of $-r$ lies in $(0.19,0.425)$, by using
$|t_i|\le0.422r^4$ in $F_i$. The same comparisons as in
[the one-scale proof](../2026-12-13-shared-shapes/departures.md#scale-and-sign)
give $k=m,\ l=m+1$ or $k=l=m+2$. Indeed parity fixes the sign,
$0.19-0.425r>0.10127r^2$ and $0.85r^4<0.10121$.
For $k=m$ only an opposing contribution at the next power
can suffice. For $k=m+2$ one needs equal counts since
$r^2(1+r)0.425<0.10121$.

Now $|t_i|\le 0.422r^{16}$. After division by $(-r)^m$
the cost of setting both factors $F_i$ to 1 is less than
$10^{-7}$. This fits inside the tolerance $2\cdot10^{-6}$
of the [departure classifier](../2026-12-13-shared-shapes/departures.py).
That classifier needs only twelve preceding ones, the linear
forms $T(x)-rT(y)$ or $r^2(T(x)+T(y))$ on the departure tails,
and the bound $4.23607$ at every 3. All hold here. Its 671-node
enumeration forces an additional `131` at offset 2, 3 or 5
after the inner $m$ ones, with the same three witnesses.
Add the outer $n+2$ digits to obtain the stated distances.

For clarity, append the following words to `12` and `21`,
each after $n$ initial ones. End each arm with any infinite
binary word.

| After `12` | After `21` | Distance |
|---|---|---|
| $1^m$ `21132111` | $1^{m+1}$ `3112211` | $n+m+4$ |
| $1^{m+2}$ `213231` | $1^{m+2}$ `311112` | $n+m+5$ |
| $1^m$ `2322211` | $1^{m+1}$ `2113112` | $n+m+7$ |

The classifier checks the tighter bounds
$(0.101212,0.101268)$ on the two linearized forms for these
examples and bounds every other 3 below 4.23606. The displayed
error therefore gives actual heights inside $J_{n,m}$. No
additional 3 occurs in the outer prefixes or binary tails.
Increasing centered blocks separated by twos give the same
limsup. Varying a single binary tail gives uncountably many
distinct values by injectivity. These examples leave the
inclusion of the whole interval open.
