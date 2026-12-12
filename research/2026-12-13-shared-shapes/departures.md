# A second 131 must move outwards

Let $q_*=2+\sqrt5$, $\alpha=(\sqrt5-1)/2$ and $r=\alpha^2$.
For each integer $n\ge12$ consider the closed interval

$$
 I_n=q_*-(-r)^n[0.10121,0.10127].
$$

These intervals approach $q_*$ from both sides. At $q_*$ itself,
a marked 3 between two infinite strings of ones suffices.

**Forced positions.** In every two-sided word realizing a Markov
maximum in $I_n$ at the mark, another `131` has its 3 at absolute
distance **$n+2$, $n+3$ or $n+5$**. Each of the three possibilities
occurs alone in uncountably many examples belonging to both spectra.
In particular a scheme banning `131` outside a fixed distance
from the mark misses entire $I_n$ for large $n$, regardless of
the resolution or transition rules in its table.

**Moving the exception.** Write $S=L_3\cap M_3$. Even using just
the $n+2$ option we have

$$
 \forall t\in I_n,\qquad \operatorname{dist}(t,S)\le10^{-13}r^n .
$$

Consequently the width of any open subinterval of $I_n$ missing
$S$ is at most $2\cdot 10^{-13}r^n$. The three necessary positions
concern realizations with a marked maximum. The approximation
theorem leaves open whether $I_n$ is an interval of the spectrum.

[Classification checker](departures.py) · [Result](departures.json) ·
[Uniform projection](scaled.py) · [Changes to the projector](scaled.patch) ·
[Result](scaled.json) · [Replay commands](README.md#reproduction).

## Scale and sign

Every value in $I_n$ lies strictly between 4.23606 and 4.23607.
A maximum here forbids digits at least 5. A 4 would give height
at least $4+2/5$. Thus the word is ternary. All fractional tails
lie in $J=[5/19,19/24]$ and a digit at most 2 cannot be marked.
For a supremum that is approached along a sequence of positions,
a convergent subsequence of the shifts gives an attaining word,
by compactness and continuity on this finite alphabet.

Put $s=\sqrt5$, $\varphi=1+\alpha$, $h(x)=1/(1+x)$ and

$$
 T(z)=\frac{s(\alpha-z)}{\varphi+z},\qquad
 D_k(z)=\frac{T(z)}{1+(-r)^k T(z)/s}.
$$

Since $T(h(z))=-rT(z)$, the exact displacement after $k$ leading
ones is $h^k(z)-\alpha=-(-r)^kD_k(z)$. At a first departure
$z$ starts with 2 or 3, so $0.191<T(z)<0.422$. Interchange arms
so the first departures occur after $k\le l$ ones. An infinite
string contributes zero, with both strings infinite impossible here.

For every $k$, $0.176<D_k<0.455$. The leading sign is fixed by
$k$ since $0.176-r\cdot0.455>0$. Thus $k$ has parity $n$. For
$k<4$ the absolute displacement is at least
$r^3(0.176-r\cdot0.455)>0.10127r^{12}$. For $k\ge4$ the estimates
sharpen to $0.19<D_k<0.425$. In units $r^k$ the absolute sum is
between $0.19-r\cdot0.425$ and $0.85$. The lower bound exceeds
$0.10127r^2$ and $0.85r^4<0.10121$. Therefore $k=n$ or $k=n+2$.

* At $k=n$ the other arm must oppose the first at $l=n+1$.
  Even $0.19-r^2\cdot0.425>0.10127$.
* At $k=n+2$ we need $l=k$ since
  $r^2(1+r)0.425<0.10121$.

## The finite list

With $x,y$ the tails starting at the departures, the displacement
divided by $-(-r)^n$ is within 0.000002 of the indicated form.

| $k,l$ | Linearized form | Necessary starts, up to exchange for equal lengths | Distance of 3 flanked by ones |
|---|---|---|---|
| $n,n+1$ | $T(x)-rT(y)$ | `2113 / 3112` | $n+2$ |
| $n,n+1$ | $T(x)-rT(y)$ | `2322 / 21131` | $n+5$ |
| $n+2,n+2$ | $r^2(T(x)+T(y))$ | `2132 / 3111` | $n+3$ |

Indeed the total error replacing both $D$ terms by $T$ is at most
$2r^{12}(0.422)^2/(s-r^{12}\cdot0.422)$. Use the enlarged interval
$[0.101208,0.101272]$ in the search. Start both words with a 2
or 3. Enclose each remaining tail by $J$ and use the decreasing
function $T$. Discard a pair only if the enlarged interval is
missed or a visible 3 already exceeds 4.23607 using just the
preceding twelve ones and the current prefix, with $J$ on both
unknown sides. Otherwise extend the shorter word by every digit,
left first at a tie. At length seven on both arms all surviving
pairs have the starts in the table. The enumeration visits 671
pairs. The 171 leaves are upper candidates.

For sharpness, use the following longer departures with arbitrary
independent infinite binary continuations. The two arms start with
the specified numbers of ones before these words.

| $k,l$ | Departures | Unique other `131` |
|---|---|---|
| $n,n+1$ | `21132111 / 3112211` | $n+2$ |
| $n,n+1$ | `2322211 / 2113112` | $n+5$ |
| $n+2,n+2$ | `213231 / 311112` | $n+3$ |

The checker uses the smaller interval $(0.101212,0.101268)$ for
the linearized forms and checks that all other threes have height
below 4.23606. Once the two words are fixed the continuations
create no 3. Increasing centered blocks separated by long strings
of twos give the Lagrange realization. Fixing one continuation
and varying the other already gives uncountably many distinct sums.

## One template for every scale

Use $n$ initial ones on **both** sides and then the two words
`2113 / 13112`. Beyond them prohibit every newly completed `131`
on each arm. The exceptional 3 on the right is preceded inward
by at least twelve ones and followed outward by `112`. Its height
is at most $408899/97160<4.23606$. Every other noncentral 3 has
at least one neighbor at least 2, giving the upper bound
$3+\max F_1(J)+\max F_2(J)<4.23606$. The same separator argument
as in the [absolute bound](README.md#infinite-realization) applies.

Write $p=(-r)^n$, $\beta=\varphi+p\alpha$, $\gamma=1-p$. Use
the **same** map on the two tails $z$ after removing the $n$ ones.

$$
 V_p(z)=1+\frac{s(z-\alpha)}{\beta+\gamma z},\qquad
 h^n(z)=\alpha+p(V_p(z)-1),\qquad
 V'_p(z)=\frac{5}{(\beta+\gamma z)^2}.
$$

Thus a target in $I_n$ is equivalent in this chart to a sum in
$[1.89873,1.89879]$. The desired accuracy becomes $10^{-13}$
independently of $n$. There is no evaluation of two almost equal
physical endpoints at precision $r^n$.

For a further prefix matrix with rows $(a,b),(c,d)$ the effective
bottom row is $(\gamma a+\beta c,\gamma b+\beta d)$. The numerator
5 in the derivative cancels from the ratio and multiplies the
absolute error by 5. The projector checks the transformed shapes,
ratios, physical knots in these coordinates and the adjusted
tolerance using the [one-ban table](README.md#finite-precision).
Use individual parameter boxes for $12\le n<32$ and one box
$[-r^{32},r^{32}]$ rounded outwards to cover every later $n$.
The latter uses just 12 dyadic units on either side of zero.
All 21 boxes passed, using 517,754 projected bands. Every realized
central value exceeds 4.23606. Multiplying the certified error by
$|p|$ proves the claim.

A zero-error version would need a return on the admissible shapes
and a normalized interval of positive width at each step. The
disjoint ranges $I_n$ leave spaces between successive scales even
if their individual approximation errors could be removed.
