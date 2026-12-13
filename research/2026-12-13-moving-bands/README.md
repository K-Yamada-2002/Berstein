# Moving endpoints and a certified distance on each band

Write $S=L_3\cap M_3$. With the [three-ban graph](../2026-12-12-period12/near/sieve.md)
one can bound the distance from **every target** in a neighborhood to $S$.
For either sign and every $0<t\le 10^{-3}$ the result is

$$
  \operatorname{dist}(q\pm t,S)\le \frac{t}{2B+1}.
  \tag{1}
$$

| $q$ | $B$ | Bound on the width of a disjoint open interval | [Previous bound](../2026-12-12-period12/near/README.md) |
|---|---:|---:|---:|
| $21/5$ | $10^9$ | $d/10^9$ | $d/10^5$ |
| $17/4$ | $10^8$ | $d/10^8$ | $d/10^4$ |
| $30/7$ | $10^8$ | $d/10^8$ | $d/10^4$ |

The open interval must lie in $[q-10^{-3},q+10^{-3}]$ and $d$ is
its distance from $q$. Each $q$ belongs to $S$. At the midpoint of
a disjoint interval of length $g$, (1) gives
$g/2\le(d+g/2)/(2B+1)$, hence $g\le d/B$ and $d>0$.
For example, a gap going to the right from $4.200001$ within this window
has width at most $10^{-15}$. The conclusions also hold for either
classical spectrum.

**Interior remains open.** A separate [zero-error test](obstruction.md)
rules out a closed family under the specified rules even with variable
knots around the ones used here. It imposes no lower bound on a gap.
The [earlier asymptotic results](https://github.com/K-Yamada-2002/Berstein/blob/4e8c3c8670bff0059f8535a73fd733d95318125e/research/2026-12-13-fiber-density/README.md)
and the explicit bounds above have different quantifiers.

## Reproduction

From the repository root on a little-endian machine with Python 3.10+,
Node.js 18+, `patch` and a C++17 compiler with 128-bit integers, run

```sh
here=research/2026-12-13-moving-bands
python3 -B "$here/verify.py" | diff -u "$here/verification.json" -
```

[Driver](verify.py) · [Recorded checks](verification.json) ·
[Parameters, trials and limits](experiments.md).
The table is regenerated in a temporary directory. Floating scores
can change the choice of a witness or a table hash on another host.
The fixed checker verifies the actual table used at the roots.
No change to the upstream checker, atlas or interval registry is required.

## 1. What a state asserts

Use the digits $1,2,3$ and avoid `131,32313,31323` separately on each
outward arm. As in the [V1 geometry](../2026-11-29-evening-palindrome/src/generate-selective.py),
let $F_u$ be the product in reading order of $f_j(x)=1/(j+x)$.
A side state $i$ remembers the longest suffix that is a proper prefix
of a forbidden word, parity $p_i$ and the last two digits. It has
a compact set of allowed tail values $K_i$ and a rational interval
of shapes. The [geometry audit](../2026-11-29-evening-palindrome/src/audit-input-unfolded.py)
checks these intervals, their forward invariance under all permitted
extensions, the extreme tails, the derivative factors and the equalities
used for constant tags. There are 26 states and 14,783 proposed pairs
of extensions before the state-specific restrictions.

A side is placed by a fractional linear map $A$ of orientation
$(-1)^{p_i}$ with positive denominator proportional to $1+rx$,
where $r$ is in the state's shape interval. Write $a_i$ for the tail
minimizing $A$ and $D_i=|A'(a_i)|$. The geometry uses

$$
 \frac{A(x)-A(a_i)}{D_i}
 =(-1)^{p_i}(x-a_i)\frac{1+ra_i}{1+rx}.
 \tag{2}
$$

For a second side $j$ with placement $C$, put $\lambda=D_j/D_i$.
Its bin is $[P^k,P^{k+1}]$ with $P=509/500$ and $-155\le k<155$.
Swapping the sides sends $k$ to $-1-k$ and preserves every assertion
below. Only the negative half is stored.

Write $A_-,A_+$ for the extrema of $A(K_i)$, and likewise for $C$.
At index $m=0,\ldots,64$ use the two **separate** fractions

$$
 f_i(m)=\frac{16m+(2p_i-1)\min(m,64-m)}{1024},
 \qquad
 T_m=A_-+f_i(m)(A_+-A_-)+C_-+f_j(m)(C_+-C_-).
$$

When the parities differ, the middle knot uses $15/32$ of one
width and $17/32$ of the other. Its fraction of the sum width
varies with the width ratio. Both lists are increasing.
A child always takes its own two fractions into the parent coordinates.

At level $h\ge0$ a bit $m$ certifies the following assertion, uniformly
over the placements in the box. Here $w_i=2+p_i$.

$$
 \forall z\in[T_m,T_{m+1}],\quad
 \operatorname{dist}(z,A(K_i)+C(K_j))
 \le \sqrt{2^{-h}w_i w_j D_i D_j}.
 \tag{3}
$$

The product of derivatives makes the tolerance symmetric and gives
a multiplicative update. The parity weights let a move through a
large odd-side derivative earn precision on returning to even parity.
Nothing requires the tail value realizing this distance to lie in the
same target atom.

## 2. A starting estimate for every target

For a compact set $E$ write $g(E)$ for the supremum of lengths of
its complementary intervals inside its hull. Each point of the hull
is within $g(E)/2$ of $E$. In units of $D_i$, the hull width is an
initial bound on $g(A(K_i))$. For six steps, replace that upper bound
by the maximum of the gaps between consecutive first-digit hulls
and the previous child bounds multiplied by their upper derivative
factors. The children are in digit order $3,2,1$ for even parity
and $1,2,3$ for odd parity, omitting forbidden children. Their hulls
have attainable endpoints. This proves each iterate by induction.

For compact sets $E,F$,

$$
 g(E+F)\le\max\{g(E)-\operatorname{diam}F,\ g(F)\}.
$$

Indeed a gap of length greater than $g(F)$ cannot intersect the hull
of any $e+F$, since its endpoints belong to $e+F$ and the internal
gaps are too small. The remaining gaps between these hulls have length
at most $g(E)-\operatorname{diam}F$. Apply this also with $E,F$
interchanged. [The starting levels](common.h) use the smaller upper
bound, taking upper bounds for gaps and lower bounds for widths.
In units of $D_i$, if the resulting bound is $G$ and the lower
ratio cut is $\lambda_-$, the entire cell is certified whenever

$$
  2^h G^2\le 4\lambda_- w_i w_j.
$$

## 3. Transport and induction on precision

For a permitted pair $(u,v)$ passing to $(i',j')$, let $x,y$ denote
the derivative factors at the child anchors. The child derivatives
are $D_i x,D_j y$ and the child ratio is $\lambda y/x$.
With the audited upper bounds choose the largest integer $b\ge1$
satisfying

$$
 2^b x_+ y_+ w_{i'}w_{j'}\le w_iw_j.
$$

Skip the move if there is no such integer. A child band at level
$\max(0,h-b)$ now has error bounded by the right side of (3).
Its attainable sum set is a subset of the parent sum set.
Thus a covering chain can use different levels for different moves.
Every dependency strictly decreases a positive $h$. The proof ends
at the starting estimates, with no infinite-chain assumption.

[Discovery](find.cpp) records a nested sequence of masks.
[The separate checker](check.cpp) tests nesting and verifies the
maximum recorded level of each bit above its starting estimate.
A certificate for a higher level implies all weaker ones.
In the induction at level $h$, a bit recorded to a maximum above $h$
can also be used at $h$ by weakening its *same chain* to level $h$,
decreasing every child requirement accordingly. This works because
the geometry of the knots is independent of $h$.

For each chain the checker verifies the full derivative enclosure
on the parent bin or each of its two log halves. Equal nonzero tags
preserve the ratio. Every required child bin must have all the bits
of the proposed run. For overlap, bounds on differences of two
projected tail values follow from (2) by taking the difference directly.
For two interpolated endpoints, couple their two coefficient pairs
in all possible ways. If the upper masses are $r,t$ in units of
$1/1024$, the low-low mass ranges from $\max(0,1024-r-t)$ to
$1024-\max(r,t)$. The other three masses follow from the marginals.
Each extreme gives a valid lower bound by summing the weighted
pairwise lower bounds. Use the larger one. Multiply the right-side
lower bound by the appropriate ratio extreme according to its sign.
All inequalities used for acceptance are integer inequalities.

## 4. Actual roots at all distances

Let $q=3+s$ and $X,Y$ be the fractional arm values, with prefixes
as follows. Write $Z=s-Y$.

| $q$ | root | $v$ | inserted left / right | $H=(a,b,c,e)$ | $J$ |
|---|---|---|---|---|---:|
| $21/5$ | `11/11` | `11` | `1112 / 2111` | $(-3,8,-5,13)$ | 170 |
| $17/4$ | `11/11` | `11` | `11112 / 12111` | $(-5,13,-8,21)$ | 442 |
| $30/7$ | `11/12` | `1` | `2112 / 2211` | $(-4,11,-7,19)$ | 362 |

Insert after `11` on the left and $v$ on the right. With $U=F_{11}$,
$V=F_v$, $R(x)=s-x$, and inserted words $u',v'$, the driver checks
$(V^{-1}RU)F_{u'}=F_{v'}(V^{-1}RU)$ projectively, and
$H=UF_{u'}U^{-1}$. Thus the insertion takes $(X,Z)$ to
$(H(X),H(Z))$. The words are binary and end in 2 on the left and
1 on the right, preserving legality. In the last row the right
insertion starts with 2 and preserves the prefix `12`.

For the bottom row $(c_n,e_n)$ of $H^n$, put $p_n=-c_n/e_n$.
As in the [matched insertion identity](../2026-12-12-period12/near/README.md#one-return-and-four-parameter-ranges),

$$
 H^n(X)-H^n(Z)=\frac{\det(H)^n}{e_n^2}
 \left(\frac X{1-p_n X}-\frac Z{1-p_n Z}\right),\qquad
 p_{n+1}=\frac{a p_n-c}{e-bp_n}.
$$

Here $p_0=0$ and $e_{n+1}/e_n=e-bp_n$. Enclose the first seven
parameters individually and all later ones in a single interval
around $p_7$. The two endpoint images are inside this last interval
and the update is monotone. All boxes lie in $[0,1/2]$.
The squared scale ratio is bounded below by $(e-b/2)^2>1$ and above
by $e^2=J-1$. In particular $q$ is realized by indefinitely repeating
the two blocks, by shrinking cylinders and the displayed identity.

For each parameter box [project.cpp](project.cpp) covers both signs
of the entire normalized distance range

$$
  \frac{1}{1000J}\le u\le\frac1{1000}.
$$

The side placements on actual finite prefixes are $X/(1-pX)$ and
$-Z/(1-pZ)$. For either prefix matrix $(a',b',c',d')$, the new
bottom row is $(c',d')-p(a',b')$ on the left and
$(c',d')-p(s(c',d')-(a',b'))$ on the right. The determinant still
has absolute value 1. If the bottom row is $(C',D')$, the shape
is $C'/D'$ and the absolute anchor derivative is $1/(C'a_i+D')^2$.
The driver checks the rational shape boxes were rounded outward
by less than one grid unit at each end. The root test stays one
unit inside both printed ends. A prefix with an uncertified shape
can be extended before consulting the table.

The root checker intersects all masks needed for the enclosed
ratio, takes a run and rounds its two projected endpoints inward.
At the current positive distance $u_0$ it requires that the run
cover $u_0$, advance the frontier and have error at most
$u_0/(2B+1)$. Specifically, it rounds $\sqrt{2^{-h}w_iw_j}$ up
and both positive anchor denominators down before cross multiplication.
The test then holds up to the new frontier. For a negative target
the two projected endpoints are reversed and negated.
The count of steps measures intervals of targets, not distinct
spectral points.

After division by $e_n^2$, consecutive distance ranges overlap
and tend to zero. This proves the relative error at every requested
distance, including when orientation alternates. The marked height
of the realizing word differs from $q$ by less than $0.0011$.

## 5. Competing positions and both spectra

The [two guard checks](../2026-12-04-finite-guard/README.md) use
radius 12, the three bans above and arbitrary ternary tails beyond
each window. The bound at every other position is $4.19761$ for
`11/11` and $4.2164$ for `11/12`, strictly below the marked values
used here. This gives membership in $M_3$.

Concatenate increasingly long centered blocks of the realizing word,
separated by runs of at least five 2s. The bans are reversal invariant,
none starts or ends in 2, and no ban can cross a whole separator.
All local limits far from marks are legal everywhere, hence obey
the unmarked bound. At any bounded offset from a mark, the limiting
height is that of the original word at that offset by cylinder
contraction. At the marks the heights converge to the central value,
giving precisely that limsup and membership in $L_3$. This proves (1).
