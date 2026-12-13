# Possible gaps close to 4.2, 4.25 and 30/7

Write $S=L_3\cap M_3$. Consider a nonempty open interval $G$ disjoint
from $S$ and contained in $[q-10^{-3},q+10^{-3}]$. Let $d$ be the
distance from $q$ to its nearer endpoint. Then $d>0$ and

| Center $q$ | Upper bound for $\lvert G\rvert$ | Verified pairs of finite words |
|---|---:|---:|
| $21/5$ | $d/100000$ | 8,635,000 |
| $17/4$ | $d/10000$ | 850,240 |
| $30/7$ | $d/10000$ | 850,240 |

Both sides are included. For example, a gap starting at $4.200001$
in the outward direction has length at most $10^{-11}$. The same
bounds apply to gaps in either individual spectrum.

The [two-return argument](returns.md) gives, independently of the
meshes, $\lvert G\rvert/d=O(\exp(-c\sqrt{\log(1/d)}))$ as $d\downarrow0$
for some $c>0$. It also reduces interior at all three points to a
[uniform interval test](returns.md#one-band-would-suffice).
**The test remains open.** Arbitrarily thin gaps are consistent with
all these estimates. No neighborhood here is entered in the atlas.
The [finite table obstruction](sieve.md) explains why subdividing
the ratio only during a parent check is insufficient on two specific
graphs.

## Matched insertions

Read both arms outward from a marked 3. Use $F_w$ for the product
of the maps $t\mapsto1/(a+t)$, in reading order, represented by
matrices $\left(\begin{smallmatrix}0&1\\1&a\end{smallmatrix}\right)$.
Write $q=3+s$, $D(t)=s-t$, $U=F_{11}$, $V=F_v$ and $T=V^{-1}DU$.

| $s$ | $v$ | $P_1$ | $Q_1$ | $P_2$ | $Q_2$ | First matrix $H_1$ in row order |
|---|---|---|---|---|---|---|
| $6/5$ | 11 | 1112 | 2111 | 1122 | 2211 | $( -3,8,-5,13 )$ |
| $5/4$ | 11 | 11112 | 12111 | 11122 | 12211 | $( -5,13,-8,21 )$ |
| $9/7$ | 1 | 2112 | 2211 | 2122 | 2221 | $( -4,11,-7,19 )$ |

Direct multiplication gives $T F_{P_i}=F_{Q_i}T$. Thus
$H_i=UF_{P_i}U^{-1}=(DV)F_{Q_i}(DV)^{-1}$.
For fractional arm values $X,Y$ put $Z=s-Y$. Inserting $P_i$ after
`11` on the left and $Q_i$ after $v$ on the right changes the
signed displacement from $X-Z$ to $H_i(X)-H_i(Z)$. Any product of
such insertions has the same property, with its blocks written in
the order of the matrix product. The identity applies to independent
tails. In particular each $q$ is realized by repeating one pair
forever. Start with terminal values $1/2$ and $T(1/2)$, positive
and finite in all three cases. The paired limits satisfy $D(X)=Y$
by the identity and cylinder contraction. All other centers then have digit 1 or 2 and
height at most 3.6.

### All binary witnesses at 4.2

For arms using only 1 and 2, let $J=[1/3,3/4]$, an invariant enclosure.
The two arms sum to $6/5$ exactly when they start with `11` and `11`
and continue by arbitrary concatenations of these ordered block pairs

```text
1112 / 2111     1122 / 2211     2111 / 1112     2211 / 1122
```

Indeed among two-digit words $a,b$, the intervals $DF_a(J)$
and $F_b(J)$ can intersect only for `11 / 11`. The new reflection
has matrix $T=(-3,4,4,3)$. Of the 256 pairs of length-four words,
exactly the displayed four have $T F_a(J)$ meeting $F_b(J)$.
For each, $T F_a=F_b T$ returns to the same test. These are exact
endpoint and integer identities in `pairings()` of [verify.py](verify.py).
Iteration proves necessity. For sufficiency one may start with any
$t\in J$, use $T(t)$ as the paired terminal value and pass to the
limit. $T$ is finite and positive on $J$, and the effect of terminal
values vanishes uniformly. This classifies the binary fiber of the
one-mark construction only.

### Permitted ternary witnesses

For the finite meshes the two arms may also use 3. Enforce the
following bans separately on the outward arms.

| Center | Initial prefixes | Bans | Upper bound away from the mark |
|---|---|---|---:|
| $21/5$ | `11 / 11` | `131,32313,31323` | 4.19761 |
| $17/4$ | `11 / 11` | `131` | 4.2164 |
| $30/7$ | `11 / 12` | `131` | 4.2164 |

All inserted blocks are binary. On the left the last digit inserted
is 2, so a new `131` cannot start there. On the right that digit is
1, the same as the last digit of $v$. Neither longer ban can start
in an inserted binary prefix. For the third row $Q_i$ begins with 2,
preserving `12`. [Both finite-window checks](../../2026-12-04-finite-guard/README.md)
verify the stated bounds using radius 12, with arbitrary ternary
continuations beyond each window. Both bounds are strictly below the
applicable $q-0.0011$.

Consequently each such marked height within 0.0011 of $q$ belongs to
$M_3$. It belongs to $L_3$ as well. Separate increasingly long central
blocks by runs of at least five 2s. The bans are reversal invariant,
none ends in 2, and none spans the separator. Positions at bounded
distance from the marks have limits in the original word. All other
local limits are unmarked and legal. The same finite bounds and
shrinking cylinders prove that the limsup is the marked height.

## One return and four parameter ranges

Write $H_1=(a,b,c,e)$ in row order and let $(c_n,e_n)$ be the bottom
row of $H_1^n$. Set $p_n=-c_n/e_n$. The determinant has absolute
value 1. The displacement after $n$ insertions is

$$
 \frac{\det(H_1)^n}{e_n^2}\,
 \frac{X-Z}{(1-p_n X)(1-p_n Z)},\qquad
 p_0=0,\quad p_{n+1}=\frac{a p_n-c}{e-bp_n},\quad
 \frac{e_{n+1}}{e_n}=e-bp_n .
$$

The verifier handles $p_0,p_1,p_2$ separately and checks the two
endpoints of $[p_3-4\cdot10^{-7},p_3+4\cdot10^{-7}]$ map back into
it. The fractional map is monotone there and has positive denominator.
All parameters lie in $[0,1/2]$ and the scale ratios obey
$1<(e_{n+1}/e_n)^2\le441<1000$, with a uniform lower bound above 1.

For each of the four ranges, on each sign, the verifier supplies
a strictly increasing list of absolute normalized distances

$$
 u=\frac{|X-Z|}{(1-pX)(1-pZ)} .
$$

The first is below $10^{-6}$ and the last above $10^{-3}$.
All are below 0.0011. Adjacent entries satisfy $u_{j+1}<(1+1/B)u_j$,
where $B$ is the divisor in the first table. These checks hold
simultaneously throughout the indicated range of $p$.
At every $n$, division by $e_n^2$ gives actual spectral points bracketing
every distance in $[10^{-6},10^{-3}]/e_n^2$. Both signs are checked
even when the determinant reverses them. These ranges overlap and
cover $(0,10^{-3}]$. Thus gaps cannot abut $q$. At the nearer endpoint
$d>0$, take consecutive bracketing values with the upper value strictly
larger than $d$. The far endpoint cannot exceed that upper value, which
is less than $(1+1/B)d$. This proves the table.

## Replay and trust boundary

From the repository root, using Python 3.10+, Node.js and C++17 with
128-bit integers, run

```sh
python3 -B research/2026-12-12-period12/near/verify.py
```

[Recorded output](https://github.com/K-Yamada-2002/Berstein/blob/4e8c3c8670bff0059f8535a73fd733d95318125e/research/2026-12-12-period12/near/receipt.json) · [Orchestration and identities](verify.py).
The floating-point [finder](https://github.com/K-Yamada-2002/Berstein/blob/4e8c3c8670bff0059f8535a73fd733d95318125e/research/2026-12-12-period12/near/find.cpp) only proposes pairs of digit
strings. Its step and relative tolerance are $(0.0000064,0.000001)$
at $21/5$ and $(0.000065,0.000012)$ at the other two points.
Each search is capped at 18,000 visits per target. It emits two
unsigned words per pair, with two bits per digit. The [checker](https://github.com/K-Yamada-2002/Berstein/blob/4e8c3c8670bff0059f8535a73fd733d95318125e/research/2026-12-12-period12/near/check.cpp)
reads these words directly and ignores the floating-point values.
It appends a constant infinite 2 tail, enclosed using 40 steps from
$[0,1]$, checks prefixes, bans and signs, then evaluates the fractions
with outward rounding on the $2^{-60}$ grid. Products use signed 128-bit
integers. Denominators for digit steps are at most four grid units
of size $2^{60}$, and each normalization factor is at least $1/2$.
The test of the relative step uses the upper endpoint of the next
enclosure and the lower endpoint of the previous enclosure. The
largest certified upper step at $21/5$ is $9596472\cdot 10^{-12}$.
The word stream is regenerated locally and never needs to be stored.
Counts are for this replay. They need not count distinct spectral
points across different parameter ranges.
