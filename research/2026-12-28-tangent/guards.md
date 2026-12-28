# Local tests at the two attachments

Use [(5)](reduction.md#2-exact-scaled-formula) and $D=11/20$.
The exact reconstruction checks every radius-seven window
at each noncentral 3 of an accepted pair, including the
near-center windows, against arbitrary ternary exteriors
with bound below 4.099131. Each prefix pair used in (5)
extends to such a pair. Thus the only noncentral positions
that need tests are the two portions of the prefixes within
seven letters of their outer ends and the two residual tails.
The two long prefixes keep the central seam unchanged. At
1 and 2 the bound below 4 is automatic.

We give two versions of the truncation. In the first keep
the entire marked word fixed, which suffices at arbitrary
fine frequency. In the second retain only its last few
outward letters on each side, so that renewal can vary the
rest of the path independently of these tests.

## 1. Arbitrary tail length

For $l\ge16$, test the last seven letters of $U,V$ and the
first $l$ letters of each residual tail, using the **minimum**
over exteriors of the full marked word extended by $2l$ digits
on each side. Call this test at $b$ $J_{b,l}$.
The alphabet for the minima may be taken to be $1,\ldots,4$.
Uniformly for every such path and every $l$,
$$
  \int |1_{\rm safe}-J_{b,l}|\,d\kappa_b(x)d\kappa_b(z)
                          \ll 2^{-Dl}.                          \tag{6}
$$
For a violation farther than the first $l$ residual letters,
use the last part of
[the end-law argument](../2026-12-28-ceiling/arms.md#2-passing-the-constraints-to-the-limit)
and sum the geometric bound. On each tested site, if the
minimum passes but the true test fails, its actual height
is within $C2^{-l}$ of $b$. For a site in a residual arm
after $p$ digits, fix those digits and the site itself, and
the opposite arm. The outward term is an unmodified fractional
tail. Its mass on any given interval of size $h$ is bounded
in the following summed sense. Stop the following word
at first scale $\le h$, use boundedly many stopped intervals
meeting the target and the bound
$\kappa_b([vw])\le C\ell_v^{s_b}\ell_w^{s_b}$.
Sum the fixed portions of length $p+1$ by the uniform
minimum-test bound, since the end law is supported there.
This costs $O(h^{s_b})$ independently of $p$.
At a tested position in a prefix there are at most six
intervening fixed letters before the exterior arm. Apply the
same estimate with the inverse derivative cost of these
boundedly many letters. The total cost on tested positions
is $O((l+7)2^{-s_b l})=O(2^{-Dl})$ since $s_b\ge5/8$.
The minimum is necessary for every actual safe choice, giving
(6). This proof does not rely on independence of the digits
within one exterior.

## 2. Local tests for varying prefix lengths

Take $l=\lfloor 10^{-4}\log(1/r)\rfloor$ with natural log.
Consider also $r'$ between $r/2$ and $2r$ throughout, with
the **same** $l$. Use the same list of tested sites as above,
but take the minimum on their radius-$l$ windows and require
it to be at most $q$. Call this test $J_l$. Each window stays
within the last $2l$ letters of a prefix and the first $2l$
of its residual arm. The prefix lengths exceed $3l$ for both
scales by the lower scale bound $\ell_v\ge16^{-|v|}$
on ternary words. If this test differs from actual safety
on a tested site then the true height is within
$C(2^{-l}+r)$ of $q$, and $r\ll2^{-l}$. Section 1 proves
(6) also with $J_l$ for either scale. For both variants,
the contribution to (5) of all resulting errors together
is bounded by $C2^{-Dl}\|f\|_\infty$ by the path count.

Suppose now $f$ is Lipschitz supported on $[-3,3]$ and
write $\|f\|_{\rm Lip}=\|f\|_\infty+\operatorname{Lip}(f)$.
We can make the following additional replacements in (5)
at total cost $O(r^c\|f\|_{\rm Lip})$ for some $c>0$:

* Replace $a_b,B(b),s_b$ by $a_q,B(q),s$, and the central
  weight $(q+r Z_r)^{-2s_b}$ by $q^{-2s}$.
  Use [the mass estimate](../2026-12-28-ceiling/arms.md#4-a-quantitative-change-of-the-two-end-laws),
  Hölder continuity of $B,d$, and $r^{2s_b-P}=r^\delta
  (1+O(r^{D}|\log r|))$. The factor $h$ in (5) lies in
  a fixed compact subinterval of $(0,\infty)$.
* With $J_l$ and $L_j$ evaluated on actual digits, replace
  $x,z$ in the smooth factors and $Z_r$ by the fractions of
  the first $2l$ letters with terminal argument 0. The errors
  are $O(2^{-2l}\|f\|_{\rm Lip})$ by uniform derivatives.
* Replace each $\kappa_b^{(2l)}$ by $\kappa_q^{(2l)}$
  by [(12) of the end-law proof](../2026-12-28-ceiling/arms.md#4-a-quantitative-change-of-the-two-end-laws).
  The total variation cost on these finite marginals is
  $O(r^{D} \log(e/r))$. Both scales now use the same
  terminal distributions and tests when their final paths
  agree.

At a primed scale the symbol $b$ in these steps means $q+4r'$.
These replacements are for testing by Lipschitz functions.
We do not claim them with these errors for arbitrary Borel
sets.
