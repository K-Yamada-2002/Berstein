# Symmetric subsets at 1278 rational heights

**Computer-assisted theorem, 2026-12-13.** Let $q$ be any rational
number in $[4.1,4.52]$ with reduced denominator at most 100.
There is a Cantor set $K_q$ such that

$$
 \dim_H K_q > \frac1{50},\qquad
 q+(K_q-K_q)\ \subseteq\ S=L_3\cap M_3 .
$$

In fact the pairs of outward arm values realizing $q$ at a strict
central 3 contain the set $(x,q-3-x)$ for $x\in K_q$. Thus $q$ has continuum many
realizations indexed by the choices of $x$. There are arbitrarily small nonzero steps
$h$ for which $q-h,q,q+h$ all lie in $S$.

Moreover, for every sufficiently small $d>0$ and either sign,

$$
 \operatorname{dist}(q\pm d,S)
  \le C d\exp(-c\sqrt{\log(1/d)}).
$$

Consequently no gap of either classical spectrum can abut $q$.
Any gap on one side with near edge at distance $d$ sufficiently
small has length at most $C' d\exp(-c'\sqrt{\log(1/d)})$.
The positive constants can be taken uniform over the finite list.
We do not give a numerical cutoff. These conclusions permit arbitrarily
small gaps and do not establish a neighborhood of $q$.

[Exact certificates](pairs.txt) · [Python verifier](verify.py) ·
[Independent audit](audit.mjs) · [Output](verification.json) ·
[Discovery log](experiments.md)

## Reproduce

From the root with Python 3.10+ and Node.js 18+ run

```sh
here=research/2026-12-13-rational-returns
python3 -B "$here/verify.py" | diff -u "$here/verification.json" -
node "$here/audit.mjs"
```

Both checks completed. The second prints `1278 checked, maximum denominator product 997275511881597`.
The verifiers construct the requested set of rationals independently
and require one row per point. They use exact integer and fraction
arithmetic. The finite assertions supply the hypotheses of the
arguments below. No Lean formalization is claimed.

## The matched sets

Write $f_i(x)=1/(i+x)$, $F_w=f_{w_1}\circ\cdots\circ f_{w_k}$, and
also use $F_w$ for its integral matrix. The one-digit matrices are
$\left(\begin{smallmatrix}0&1\\1&i\end{smallmatrix}\right)$.
A certificate row gives $q$, a language, two initial words $u,v$
and two pairs of return words $(p_0,r_0),(p_1,r_1)$, all read
outwards. For example

```text
21/5 F 112 1111 1112 1211 2112 2211
43/10 S 112132 121111111 11321132 1222111111 22112 22211
113/25 X 121312 131112 32312331111212 232222322312 1123312331111212 32112222322312
```

Set $U=F_u$, $V=F_v$, $D(x)=q-3-x$ and $T=V^{-1}DU$.
The first verifier checks, as projective identities,

$$
 T F_{p_i}=F_{r_i} T,\qquad i=0,1.
$$

The second pulls back the bilinear equation $x+y=q-3$
to the initial tail coordinates. With $q=a/n$ it uses

$$
 H=U^{\mathsf T}
 \begin{pmatrix}0&n\\ n&3n-a\end{pmatrix}V,\qquad
 F_{p_i}^{\mathsf T} H F_{r_i}=\pm H .
$$

For a sequence of choices $\omega\in\{0,1\}^{\mathbb N}$, let
$X(\omega),Y(\omega)$ be the two arm values obtained by following
the same choices. Then $X(\omega)+Y(\omega)=q-3$.
Indeed, repeating one return pair forever gives corresponding
attracting fixed points. The conjugacy sends the dominant eigenline
to the dominant eigenline, since the two matrices are similar up to
sign. Their squares have strictly positive entries. Prepending any
finite list of matched blocks preserves the relation. Eventually
constant itineraries are dense, and cylinder diameters tend uniformly
to zero, so the relation holds everywhere. This argument avoids
evaluating a fractional map at a possible pole.

All tails lie in $J=[5/19,19/24]$, obtained by iterating the
reciprocal bounds from $[1/4,4/5]$. The digit maps preserve $J$,
contract there and have pairwise disjoint images. The two left
return words start with different digits. Restrict the itineraries
to start with six choices of 0 and call the resulting set of left
values $K_q$. The prefix $up_0^6$ has cylinder width below $1/1000$.
For any two such choices take the **left** arm of the first and
the **right** arm of the second. Their central height is precisely

$$
 3+X(\omega)+Y(\omega')=q+X(\omega)-X(\omega').
$$

## Every other position and the Lagrange limsup

Use the following rules separately on each arm. The marked 3 is
exempt. Each return restores the longest suffix that is a proper
prefix of a ban. The Node audit also checks all concatenations of
four return words after each stem, sufficient since bans have length
at most four.

| Language | Count | Initial condition on each arm | Forbidden words | Noncentral ceiling |
|---|---:|---|---|---:|
| F | 1090 | starts with `11`, `12`, `133`, `21`, `22` or `23` | `131 2132 2312 2313 3132` | 4.099 |
| S | 142 | first digit 1 or 2 | `131` | 4.234 |
| X | 46 | first digit 1 or 2, exceptional initial words | `131` after the initial words | $q-1/1000$ |

The ceiling is at most $q-1/1000$ on each applicable row.
Digits 1 and 2 have height at most $18/5$. In F, for a competing 3
at distance at least three use its two digits on each side with
arbitrary exterior in $J$. For a 3 at distance two the inward
digits are the first digit and the marked 3. Enumerating all four
initial digits of the arm covers this case. Both maxima are bounded
by $139957/34155$. In S a 3 at distance at least two sees its two
neighbors in one arm. The bound is $4369/1032$ using `131`.

For X, allow `131` wholly inside the initial words. The same S
suffix rule applies from the end of each initial word, including
occurrences crossing into the first return. In particular a terminal
`13` cannot be followed by 1. Check every exceptional 3 directly
in the word $\mathrm{rev}(u)3v$, allowing all exterior tails in $J$.
Across the 46 rows there are 48 such sites. The smallest difference
between $q$ and their upper bounds is $1156071/613674920>1/1000$.
All remaining noncentral 3s satisfy the S bound. For X only the last
two digits of each stem are used in checking the return rule.
This proves the strict marked maximum for every mixed pair.

Cut growing centered blocks on both arms. Pad each outward suffix
as in [the checked pad lists](verification.json), reverse the incoming
pad and arm, and use growing runs of at least four 2s to separate
blocks. All 121 and 9 suffix joins pass for F and S respectively. X uses
S at every sufficiently distant cut.
Longer separators preserve legality since a ban has length at most
four and contains a 3. At bounded offsets from marks every local
limit is a shift of the original word. Far from all marks each
local limit is unmarked and legal, since all exceptions in X stay
at a bounded distance from a mark. Thus the limsup of the heights
is the central height, proving membership in $L_3$ in addition to
$M_3$. This works separately for each mixed pair.

## Uniform lower bound for the dimension

If $(c_i,d_i)$ is the bottom row of $F_{p_i}$, its absolute
derivative on $J$ is at least $m_i=(c_i+d_i)^{-2}$. Both checks give

$$
 (c_0+d_0)(c_1+d_1)\le997275511881597<2^{50}.
$$

Hence $m_0^{1/50}+m_1^{1/50}>1$ by the arithmetic-geometric mean
inequality, and the same strict inequality holds at some $s>1/50$.
Use probabilities proportional to $m_i^s$ for the independent
choices. Stop each word $w$ when the product $m_w$ first falls
below $r$. Its cylinder has mass at most $r^s$ and length at least
$|J|\min(m_0,m_1)r$. These cylinders are disjoint, so an interval
of length $r$ meets at most a constant number of them. This measure
bound gives dimension at least $s$ by summing over covers. The fixed
prefix $up_0^6$ acts by a bi-Lipschitz map on $J$. The bound applies
to $K_q$ and to the corresponding subset of the fiber.

## Tuning the displacement

We apply the [two-return calculation](../2026-12-12-period12/near/returns.md#tuning-the-size-by-moving-single-copies-of-a)
to points of $K_q$ itself. Take $A=F_{p_0}^2$, $B=F_{p_1}^2$.
They are strictly positive, unimodular and satisfy
$\det(AB-BA)\ne0$. Let $\ell$ be the bottom row of $F_{up_0^6}$,
and $x,z$ the distinct fixed points of the two return maps in $J$.
Every product $W$ of $A,B$ gives a difference of two points of $K_q$
of absolute value
$$
 \frac{|x-z|}{(\ell W e_x)(\ell W e_z)},\qquad e_t=(t,1)^{\mathsf T}.
$$
Both signs are available by exchanging the two itineraries.

For completeness let $\alpha>1$ be the leading eigenvalue of $A$,
$\rho=\alpha^{-2}$ and $P$ the leading spectral projection. Write
$PBP=bP$, $PB(I-P)BP=b^2\gamma P$. Then $b>0$, and $\gamma\ne0$
since in an eigenbasis of $A$ the product of the off-diagonal entries
of $B$ is nonzero by the determinant check. In particular
$PBA^iBP=\alpha^i b^2(1+\gamma\rho^i)P$.
The positive step sizes
$$
 h_i=2|\log(1+\gamma\rho^i)-\log(1+\gamma\rho^{i+1})|
$$
are asymptotic to $2|\gamma|(1-\rho)\rho^i$. Fix $i_0$ so that
$\rho/2<h_{i+1}/h_i<1$ for $i\ge i_0$, then choose an integer $M$
with $Mh_{i_0}>2\log\alpha$ and $M\rho/2>1$.

For $K$ levels let $i_j$ list $M$ copies of each integer from
$i_0$ through $i_0+K-1$. Take $L=2K$ and
$$
 W=A^N\prod_{j=1}^{MK}\left(A^{L+1-\sigma_j}B A^{i_j+\sigma_j} B\right) A^L,
 \qquad \sigma_j\in\{0,1\}.
$$
Combine $A^N$ with its neighbor. Replacing each separating power
and the final power by its leading term has entrywise relative
error $O(K\rho^{2K})$, uniformly in $N\ge0$. Indeed
$A^j=\alpha^j(P+\rho^j(I-P))$, $P$ has strictly positive entries
and nonnegative multiplication preserves entrywise comparisons.
The resulting product is
$$
 \alpha^{N+L+\sum_j(L+1+i_j)} b^{2MK}
 \prod_j(1+\gamma\rho^{i_j+\sigma_j})P .
$$
Thus the negative log of the displacement, up to the same error,
starts at a minimum of order at most $O(K^2)$ for $N=0$.
It increases by $2N\log\alpha$ and any independent sums of zero
through $M$ steps $h_i$ at each level.

Given $T=\log(1/d)$ choose $K=\lfloor c_0\sqrt T\rfloor$ with
$c_0$ sufficiently small, so the initial minimum is below $T$.
Choose $N$ to leave a nonnegative remainder below $2\log\alpha$.
Greedily subtract multiples of $h_i$ in increasing order of $i$.
Each remainder is less than the last step since $Mh_{i+1}>h_i$.
The final log error is $O(\rho^K)$. Exponentiating proves the
stated distance estimate. For a gap at distance $d$, first test
distance $3d/2$ to rule out length at least $d$ for small $d$.
Testing its midpoint then gives the claimed bound. The distance
estimate itself rules out a gap with endpoint $q$.

## A gap of one restricted language at 4.3

Let $C_F$ consist of all fractional tails over 1, 2, 3 avoiding
the five words of language F, even allowing arbitrary initial
digits. In this section $C_F$ denotes a Cantor set. For two arms
$p(\alpha)$ and $r(\beta)$ let
$E(p(\alpha),r(\beta))=3+[0;p,\overline\alpha]+[0;r,\overline\beta]$.
The component of $\mathbb R\setminus(3+C_F+C_F)$ containing 4.3 is
$(a,b)$ with the following exact endpoints.

| | Left arm | Right arm | Approximate value |
|---|---|---|---:|
| $a$ | `1121(111323)` | `1211(3313)` | 4.299993107976644 |
| $b$ | `112(1333)` | `12111(111323)` | 4.300020413466864 |

Run `python3 -B research/2026-12-13-rational-returns/model-gap.py`.
The [check](model-gap.py) covers every pair of prefixes, starting
empty. For a fixed prefix the two extremal continuations follow the
alternating greedy order, since the digit cylinders are disjoint,
the maps decrease and every proper-prefix state has a successor.
The last three digits and parity determine the choices, making the
tails eventually periodic. Bound both independent arms by those
extrema. Stop if their whole sum is on one side of the gap. Strict
comparisons use disjoint rational enclosures and ties are checked
as equality of the infinite strings, up to swapping arms. Otherwise
extend the shorter prefix by every legal digit. All 117 pairs stop
by depth seven on each side, with two ties per endpoint. The four
specified arms are legal, proving maximality for this model. They
also begin with `11` or `12`, so both endpoints themselves are
in $S$ by the F bounds.

**The full spectra have points inside this model gap.** The row
for `43/10` uses language S, and the checked width of its six-return
prefix is less than the distance from 4.3 to either model endpoint.
It follows that
$$
 4.3+(K_{4.3}-K_{4.3})\subseteq (a,b)\cap L_3\cap M_3 .
$$
This rules out a proof covering 4.3 exclusively by the five-ban
arm construction, regardless of the choice of ratio bins. It places
no restriction on languages with different bans.
