# A pair of heights three positions apart

Use the notation and claims of [the run theorem](README.md).
For length 1 we need only consider $H\le\sqrt{41/2}$.
For longer runs and for a half-infinite run take $H\le4.5001$.
The constructions below lie within these caps.

Digits are at most 4 and every fractional arm belongs to
$J=[1/5,5/6]$ by two steps of the continued fraction. A 4 touching
a 1 or 2 would have height at least $4+1/5+1/(2+5/6)$, too large.
Thus both exterior fractions start with 3 and are at least $6/23$.
For length one each is less than $.267$ by the cap and this
last lower bound. Otherwise let $x$ be the larger exterior and
$y$ the other one. The inward fraction at the 4 touching $x$ is
$r=f^{n-1}(y)$, or $\tau$ in the half-infinite case. It is at
least $f(x)$, since the odd iterates of $x>\tau$ increase to
$\tau$, and the even iterates of $y$ exceed $\tau$. As $x+f(x)$
increases and $.266+f(.266)>.5001$, we have $x<.266$.

Consequently each exterior starts with **313**. After 3 a digit
at least 2 already gives too large a fraction. After `31` a 1
or 2 gives a fraction at least $\min F_{312}(J)>.267$, and a
4 is impossible beside 1. Use
$$
 g=F_{313},\qquad E=F_{1213},\qquad S(t)=t+1/2.
$$
The matrices of $g,E$ are respectively
$\left(\begin{smallmatrix}1&4\\4&15\end{smallmatrix}\right)$ and
$\left(\begin{smallmatrix}3&11\\4&15\end{smallmatrix}\right)$.
In particular $g=1-E$ as functions and
$$
 E=S f^2 S^{-1},\qquad E(z)=3/4-\frac1{16(15/4+z)}.
$$
Let $z_0=1/2+\tau$, $x_0=g(z_0)=1/2-\tau$. Write $x=g(z)$,
and read from its endpoint 4 outwards. With
$U=17/4+r,\ V=15/4+z$ the heights at that 4 and at the
**second 3** from it are exactly
$$
 h_0=U+\frac1{16V},\qquad h_3=V+\frac1{16U}.
 \tag{1}
$$
Indeed the inward fraction at the latter is $F_{134}(r)$.
The larger height is at least
$\phi(\max(U,V))$ where $\phi(s)=s+1/(16s)$ is strictly
increasing here. Equality requires $U=V$.
Also $h_3\le4.5$ is equivalent to $z\le E(S(r))$.

## Equality for a half-infinite run

Here $U=17/4+\tau$ and $\phi(U)=4.5$. Equality forces $z=z_0$,
the fixed point of $E$. This works. Other 4s have height at most
$4+2\max F_4(J)<4.48$. The 3 touching a 4 has height at most
$3+\max F_4(J)+5/6<4.08$. Each remaining 3 farther out has
`121` on both sides, with height at most $3+2(17/23)<4.48$.
Digits 1 and 2 have height below 4. This proves the claim,
including uniqueness up to the side of the transition and shift.

## Common lower bound for a finite run

Let $x_*$ be the unique positive fixed point of
$G=g S f^{n-1}$ and put $r_*=f^{n-1}(x_*)$. Thus $x_*$ is a
fraction with $x_*=g(1/2+r_*)$ and
$$
 T_n=4+x_*+r_*=\phi(17/4+r_*).
$$
For odd $n$, if $x\ge x_*$ use (1) at the **opposite** end with
inward fraction $f^{n-1}(x)\ge r_*$. For even $n$ and $x\ge x_*$
use
$$
  h_0=4+x+f^{n-1}(y)\ \ge\ 4+x+f^{n-1}(x)\ \ge\ T_n .
$$
The last function increases strictly, since the derivative of $f$
has magnitude less than one here. In either parity $x<x_*$
gives $V>17/4+r_*$ by strict decrease of $g$. Hence always
$H\ge T_n$ and equality requires both exteriors equal to $x_*$.

For the exact expression take
$B=\left(\begin{smallmatrix}1/2&1\\1&4\end{smallmatrix}\right)$.
We have $g S=B f$ and $G=B f^n$ in matrices.
The bottom left entry of $G$ is $d_n$, the trace is $9d_n/2$
and the determinant $(-1)^n$. Indeed in $f^n$ the bottom
right entry equals the top left plus four times the off-diagonal.
The transpose $f^n B$ fixes $f^n(x_*)>0$. Therefore the negative
fixed point of $G$ equals $-1/f^n(x_*)$, by the fixed point
quadratic. The separation of the roots is exactly $T_n$, so
$$
 T_n=\sqrt{(9/2)^2-4(-1)^n/d_n^2}.
$$

## Odd lengths attain the bound

For $n=2k+1$ the proposed spacer $313(1213)^k13$ is a
palindrome. Its matrix is $B f^n B$ since $S^{-1}F_{13}=B$.
Thus reading away from either end of the run gives a fixed
point of $(B f^n)^2$, namely $x_*$. At both ends (1) has equal
heights. The two positions called the second 3 coincide for
$k=0$. Every other 3 or 4 is covered by the same three bounds
as for the half-infinite run. This proves attainment and
uniqueness, and repetition gives the Lagrange construction too.
Finally $T_1=\sqrt{41/2}$ and $T_n\le T_3<4.5001$ for odd
$n\ge3$ as required.

For even lengths the two heights in (1) cannot be equal at
the minimum. The obstruction and the exact replacements are
given in [the even case](even.md).
