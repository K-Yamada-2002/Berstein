# Counting exceptional heights with bounded digits

Use [(1)–(7)](arithmetic.md). For a dyadic $R\downarrow0$ call
$t\in J$ selected at exponent $v>0$ if for an actual pair in
$F_t$ the first stopping prefix on one arm has $D\le R^v$.
Write $Z_v$ for the limsup over these scales. The same
bounds below allow any fixed factor in $D\le C R^v$.

For $T_0\in J$ put $s_0=d(T_0)$. We claim
$$
 \dim_H(Z_v\cap[4.1,T_0])
     \le \frac{2s_0(1-v)}{1+v}\qquad (0<v\le1/2).                \tag{8}
$$
For $v>1/2$ the set is empty by (2).

## The second matrix is a genuine prefix

Write $x=B\xi,\ y=Gx$ for the first and second arm, using
projective action. Then $y=H L^{-1}\xi$. The four-digit
alphabet keeps $x,y,\xi$ in a compact subinterval of $(0,1)$.
For small $D$ this holds also for $L^{-1}\xi$. Likewise
$c/d$ is in such an interval, by reading $P$ backwards, so
$0<e'<f$ and $e'/f$ is bounded away from 0 and 1. As
$|y-b'/f|\le f^{-2}$ we have $0<b'<f$ for $R$ small.

There are two positive finite continued fractions for $e'/f$,
of opposite length parity. Reverse the one of the parity giving
determinant $\det H$. Its matrix has bottom row $(e',f)$, by
transposition and coprimality, and top right entry in $[0,f)$
since $f$ is large. This entry is unique there by the determinant
equation modulo $f$, and that equation fixes the remaining entry.
It is therefore $H$ itself. The represented word is a prefix of
$y$ since $L^{-1}\xi\in(0,1)$ is irrational. In particular both
reversed words occur in $X_{T_0}$ by reflection.

The upper right entry of $L$ now gives
$$
         |t-j-b/d-b'/f|\le D/(df)\ll R^{1+v}.                   \tag{9}
$$

## Separation of two possible second rows

Write $\delta=R^v$. The uniform bound on
[comparable-scale words](../2026-12-28-absolutely/words.md#2-uniform-pressure-for-the-larger-family)
gives at most $O(R^{-s_0})$ choices for $P$. For this fixed
$P,j$ all possibilities $(e',f)$ lie in a box of side $O(\delta N)$
about $(c,d)$ and $e'/f$ is within $O(\delta)$ of $c/d$.

Two distinct such fractions have separation
$$
                         \gg 1/(\delta N^2).                    \tag{10}
$$
Indeed, for another $(e'',f')$ put $h=f'-f$. If $h=0$ the
separation is at least $1/f$. Otherwise $0<|h|\ll\delta N<f$.
A finite fraction $p/q$ with digits at most 4 satisfies
$\|hp/q\|_{\mathbb Z}\ge c_*/|h|$ for $0<|h|<q$ with an
absolute $c_*>0$. To see this, take the preceding convergent
denominator $q_i\le |h|<q_{i+1}$ and use best approximation,
$|q_i p/q-p_i|\ge1/(q_i+q_{i+1})$ and $q_{i+1}\le6q_i$.
The possible final digit 5 after canonicalization is included.
Therefore
$$
 \left|\frac{e'}f-\frac{e''}{f'}\right|
     =\frac1{f'}\left|h\frac{e'}f-(e''-e')\right|
     \gg \frac{1}{N|h|}.
$$
The same fraction cannot give another $H$ by the uniqueness
just proved.

For clarity, the one-arm projection of $X_{T_0}$ needs at most
$C(\delta/\rho)^{s_0}$ balls of radius $\rho\le\delta$ inside
any interval of length $C'\delta$. Stop first at $\delta$ and
then at relative scale $\rho/\delta$, as in
[(24)](../2026-12-30-lattices/spectrum.md#upper-estimates).
The reversed fractions $e'/f$ are within $O(N^{-2})$ of this
projection, by extending the reversed words. At
$\rho=1/(\delta N^2)\le\delta$, (10) thus gives at most
$C(\delta N)^{2s_0}$ second rows per first word. This is where
the restriction to an actual bounded-digit contact is used.

In total (9) gives at most $O(R^{-2s_0(1-v)})$ intervals
of length $O(R^{1+v})$. Geometric summation of each Hausdorff
cost above (8) proves the claim.

## Consequences for exact fibers

If $t\notin Z_v$, then simultaneously for all $0<\theta<1$,
$$
        \dim_A^\theta F_t\le d(t)-\eta(1-v/\kappa)_+.             \tag{11}
$$
Use (1) on the boundedly many first prefixes meeting the ball
that actually support a pair. Dyadic outer radii suffice by
rounding up and changing $r$ by a bounded factor for fixed
$\theta$. This also proves the assertion on either projection.
In particular for $2/3\le\theta<1$,
$$
  \dim_H\{t\in[4.1,T_0]\cap M:
                   \dim_A^\theta F_t=d(t)\}
       \le 2d(T_0)(2\theta-1).                                 \tag{12}
$$
Indeed use all $0<v<\kappa$ in (8) and let $v$ increase to
$\kappa$. Compare (7), which also forces irrationality exponent
at least $1/(2\theta-1)$ for every such $t$.

Except for a Lebesgue null set of heights, with $s=d(t)$,
$$
      \dim_A^\theta F_t\le
           s-\eta\left(1-\frac{2s-1}{(2s+1)\kappa}\right)_+
                  \qquad(0<\theta<1).                          \tag{13}
$$
Use the countable union in (8) over rational $v,T_0$ with
$v>(2s_0-1)/(2s_0+1)$ and then use continuity of $d$ from
[(17)](../2026-12-30-lattices/variation.md). We have
$1/2<s\le1$, and can take $T_0\downarrow t$ within $J$,
including the endpoint $4.52$. Thus a strict loss holds for
$\theta<(2s+1)/(4s)$. This complements the **attainment**
for all sufficiently large $\theta<1$ outside a set of
dimension less than one in
[(22)](../2026-12-30-lattices/spectrum.md).
None of these upper bounds requires that $F_t$ be nonempty.
