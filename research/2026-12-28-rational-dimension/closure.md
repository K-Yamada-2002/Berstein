# Attach the entrance, verify every site and take dimensions

Use the loops in [the return construction](returns.md), each
with the reference path giving (14). Choose one of these reference
paths up to its start cut as a **single fixed entrance**. Append
any infinite sequence of loops from $\mathcal W$ in any order.
It is a graph path from the root, hence has $h_0=q$ exactly.
The $k$ edges before and after every join agree with the prescribed
ones, since $m>2k$.

## 1. Guard comparison at each join

Consider a site $i$ in a reference loop, $l<i\le l+m$, at the
corresponding digit in the concatenation. Read on the same arm.
For its inward fraction we have all the common letters from the
site back to the start of the loop and through the preceding $k$
edges. For the outward fraction we have all the common letters
up to the end of the loop and through the next $k$ edges. Thus the
change in height is at most
$$
       C_2 e^{-ck}\left(
        e^{-(z_i-z_l)}+e^{-(z_{l+m}-z_i)}\right).               \tag{15}
$$
Indeed between any two cuts in the reference path the squared
continuant of either intervening arm word is comparable to the
exponential of the $z$ difference by (3) and the product bounds.
Omitting the current digit costs at most a fixed factor and
reversal preserves the continuant. The preceding or following
$k$ edges supply the extra factor using (3). This comparison
does not need matching continuant values of the two entrances.

For $1\le i\le l$ in the fixed entrance the outward change is
at most $C_2 e^{-ck}e^{-(z_l-z_i)}$. For the inward one the change
is through the opposite arm, where at least the entrance and
the next $k$ edges agree. It costs at most $C_2e^{-ck}e^{-z_l}$.
All these bounds hold for arbitrary subsequent loops.

Take $k$ large enough that $2C_2e^{-ck}<\tau/4$ in (15) and the
entrance estimates, before choosing the positive-measure context
and then $m$. Comparing with (14) leaves at least $\tau/4$ times
the corresponding exponential or maximum there. There are finitely
many entrance and loop sites in the references. Their minimum
remaining margin is positive, uniformly over infinite concatenations.

## 2. Dimension

Each coordinate of the loop list consists of distinct words of
a common length. In fact if two loops have identical words on one
arm, place each between the same entrance and the same infinite
future. That coordinate is unchanged. The exact sum fixes the
other coordinate too. Uniqueness of the irrational digit expansions
and the deterministic choice of arm and edge give the same path.
Thus the first-level loop cylinders are separated by a positive
gap on each arm.

For any loop word $w$ on either arm,
$$
         2\log Q(w)\le \lambda m+C_3
$$
by (14) and (3). Its fractional-linear map on $J$ has absolute
derivative at least $e^{-\lambda m-C_4}$. In the independent
uniform distribution on the loops, distinct depth-$n$ cylinders
are separated by at least the first gap times
$e^{-(n-1)(\lambda m+C_4)}$. The mass distribution bound gives
dimension at least
$$
       \frac{\log|\mathcal W|}{\lambda m+C_4}>s_0
$$
for sufficiently large $m$ from the chosen subsequence.
The fixed entrance is bi-Lipschitz on $J$ in each coordinate.
This proves the strict family assertion for every $s_0<s$.

If (2) fails with $\delta=\dim_H D_q^*$, choose $s>\delta$
below the failed exponent and apply this construction, a
contradiction. Hence it holds. In particular $\dim_A D_q\le\delta$,
while $\dim_H D_q^*\le\dim_H D_q\le\dim_A D_q$, proving (1).
The strict family's existence for every exponent below $\delta$
uses (5) with $R=1$ and the ordinary lower box bound by Hausdorff
dimension. The same argument gives the projections or one can
use the finitely many lines $x+y=q-a_0$. For the near sets
the upper bound is (2), and the lower bound uses $D_q\subset D_q(r)$.

## 3. Certificates from below

One can enumerate all root paths ending at a vertex followed
by lists of loops based there, requiring distinct same-length
words in each coordinate. Test the noncentral positions by
arbitrary finite radii with outward rational bounds. In detail,
at radius $R$ enumerate the sites in the entrance, those in the
first $R+1$ loops, and one middle loop with $R+1$ full loops on
each side. Allow all choices of loops within the windows, and
use a further $R+1$ loops beyond those first $R+1$ when testing
their last sites. At least one digit per arm per loop suffices.
The central symbol is included for all sites whose radius
reaches it. Enclose the tails after the window by $[0,1]$.
These tests cover all sites and converge uniformly as $R$
increases. Thus every uniform strict family constructed above
eventually passes, and any passing family gives strict witnesses.

The lower derivative bound $1/(4\max_w Q(w)^2)$ on one arm
gives a computable lower bound
$\log|\mathcal W|/\log(4\max_w Q(w)^2)$ by the same separated
cylinder proof. Every smaller nonnegative rational exponent
can be checked by an integer power comparison. The bound suffices
to approach $\delta$ by the construction above.
Dovetailing the tests, starting from zero, proves lower
semicomputability. The proof gives no upper approximation algorithm
by this enumeration.
