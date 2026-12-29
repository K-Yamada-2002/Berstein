# How much of the target can have short returns?

Keep the notation and the moving coefficient of the [cut lemma](cut.md).
We use either of two settings, with exponents $\delta,d$.

* **Marked.** For $q=41/10$ or $43/10$, set
  $C(z)=q-3-z$. The two words $A,B$ must start the outward
  arms of some bilateral word with central digit 3 and all
  heights $\le q+C_3 R$. Use any fixed positive $C_3$.
  Write $d=d(q)$ for the dimension of all one-sided tails
  under the cap $q$ and $\delta$ for the dimension of pairs
  realizing $q$ at the mark under that cap.
* **Diagonal.** Set $C=I$. The words are paths in a fixed
  primitive finite continued-fraction graph with separated
  digits and $d>1/2$ its tail dimension. Use $\delta=d$.
  We can allow any starting states.

In the marked setting a return does **not** require a solution
of the projected equation. For $\alpha=\gamma=0$ and actual arms
$x,y$ the equation would be $3+x+y=q+\tau$. The pair of words
is only required to satisfy the conditions above and (1) of the
cut lemma. They imply $3+x+y=q+O(R)$ by that proof and (2).
In particular it is legitimate to use the following input on
the entire marked class.

## Number of initial pairs

In the marked setting, such pairs $(x,y)$ are within $O(R)$
of the exact marked fiber $\Gamma_q$ at $q$. This follows from
[proximity and regularity](../2026-12-29-tangencies/pasts.md)
for the two base points. In the diagonal setting, the two
continued fractions are within $O(R)$ of each other. Indeed
$|G(x_A)-x_B|\ll s\ll R u$ as in the proof of the cut lemma.
Thus in either case $O(R^{-\delta})$ boxes of side $O(R)$
suffice to cover the initial coordinates of all pairs.

Let $s_1>d$ be fixed. For $p\ll R$ the number of possible pairs
$P,Q$ from (3), with both scales comparable to $p$, is
$$
             O\left(R^{-\delta}(R/p)^{2s_1}\right).             \tag{5}
$$
In the diagonal case we may take $s_1=d$ by the
[cylinder estimates](../2026-12-29-diagonal/operator.md).
In each box there are boundedly many prefixes through the
first crossing of $R$ on either side. If a word stops before
this crossing and has scale comparable to $R$, there are also
only boundedly many choices.

For the continuations at a marked point, there is a finite set
of nonempty digit words covering the one-sided tails under
cap $q$, with
$$
                         \sum_w\ell_w^{s_1}<1 .
$$
Indeed start with a finite cover by small open intervals
of arbitrarily small $s_1$-sum. Replace each by all cylinders
of the first crossing of its length that meet the interval.
Sizes are comparable by bounded distortion and there are only
boundedly many such cylinders per interval. This cylinder cover
persists for the shift with cap $q+C_3 R$ for sufficiently small
$R$, by compactness and the clopen prefix condition in symbol
space. All alphabets here are ternary for small $R$. A digit
at least 5 is immediately excluded and with at most four digits
a 4 already gives at least $4+2/5$.

Iterate the finite cover. Each tail remains in the one-sided
projection by shifting or reversing, and
$\ell_{wv}\le\ell_w\ell_v$. The sum of the $s_1$ powers of
the stopped scales is bounded by one, even counting histories.
The overshoot at a first crossing is bounded by a fixed factor.
Thus the number of continuation words of scale comparable to
$p/R$ is $O((R/p)^{s_1})$. A target word can stop between
two successive cover words, costing only a bounded number of
choices. This proves (5) without taking a right limit of
dimensions.

## The projection of all possible returns

Count the parameters for which there is a return of scale
$s\ge S$. This is a union over all word lengths, all matrices
in the fixed finite list, and all admitted prefixes.
Put $\theta=\tau/R$ and measure subsets of the bounded
$\theta$-interval. For $0<\lambda\le1$, a cover by intervals
of diameter $O(u^2)$ has $\lambda$-sum at most
$$
 C_\lambda\, R^{-\delta} u^{2\lambda}
                   (R u/S)^{2s_1-\lambda}.                     \tag{6}
$$
Indeed $S/u\ll p\ll R$. In each dyadic range of $p$, multiply
(5) by $(C p u^2/R)^\lambda$ using the [one-interval bound](cut.md#moving-one-coefficient)
and finiteness of $D$. Sum the geometric series since $2s_1>1$.
The bound for $\lambda=1$ is also a relative Lebesgue measure
estimate. It is uniform over the other two coefficients in their
prescribed ranges. It does not require choosing a single suffix or
a single scale of suffix in advance.

In particular take $u=R^b$ with $b>\delta/2$ and $S=R^\kappa$.
For $\kappa<1+b$ there are no such returns for small $R$ by (2).
For
$$
       1+b\le\kappa<1+b+\frac{2b-\delta}{2d-1}                   \tag{7}
$$
the relative measure tends to zero at a power rate. To see this
take $s_1$ sufficiently close to $d$ for the exponent of $R$
in (6) to be positive. This applies on either sign of the
translation. For $R=2^{-j}$, with the other two coefficients
chosen once per $j$, the set of $\theta$ admitting infinitely
many such returns has Hausdorff dimension at most
$$
            \frac{\delta+2d(\kappa-1-b)}{\kappa+b-1}<1.         \tag{8}
$$
For every larger exponent up through 1, (6) can be made summable
in $j$. All bounds remain true for any fixed constant factor
in $S$ or $u$. By taking countable unions, (8) permits arbitrary
fixed constants, even arbitrary finite lists of rational target
matrices.

For $b=1$ the upper end of (7) is $(4d-\delta)/(2d-1)$.
The following entries are strictly below that end by the
[rational substitutions](check.py).

|Setting|Upper bound for $d$|Upper bound for $\delta$|Choice of $\kappa$|
|:--|--:|--:|--:|
|[4.1](../2026-12-29-efficiency/pressure.md)|.65089529|.24449384479380|7.81696|
|[4.3](../2026-12-28-rational-variation/README.md)|.68258398|.316859440881259|6.60922|
|[Diagonal, nine words X](../2026-12-23-short/README.md)|.649110741756|same as $d$|6.52981|

The first upper bound for $\delta$ uses the
[marked dimension](../2026-12-28-scales/README.md).
The quotient decreases in both variables for the ranges here.
Thus almost every direction, eventually at all dyadic scales,
requires $d_A>R^{-\kappa/2}$ for **any nontrivial return** of
this kind. No conclusion follows about the absence of a solution
to the original height equation. A solution may have no such
short return or may use no return at all.
