# One root with finite rational exclusions

Use $4\le b\le4.39$, $s=d(b)$,
$K_{b,N}$ from the [rational holes](../2026-12-29-rational-holes/README.md)
and $r=N^{-2}$. Set
$$
    \mu_{b,N}=r^{s-1}1_{K_{b,N}}(x)\,dx,\qquad
    p_b(x)=1/(b-x)
$$
on $[0,1]$. Let $J_b(x)$ test all digits of the one-sided
continued fraction of $x$ at height $\le b$, with initial
inward fraction $p_b(x)$. At each step advance this fraction
by $p\mapsto1/(i+p)$ upon reading digit $i$. Put
$$
                       \eta_b=J_b\,\kappa_b .
$$
There is a uniform $c>0$ such that on every interval $I$
$$
      |\mu_{b,N}(I)-D(b)\eta_b(I)|\ll N^{-c}.                  \tag{12}
$$
Here $D(b)$ is the boundary constant [(11)](exits.md#3-the-boundary-constant).
Both measures have mass $O(h^s)$ on intervals of length $h>0$.
All assertions concern real $N\ge1$.

## 1. A flexible version of the exit calculation

Consider the following three choices of test. Use the digits
of $x$, and test position $i$ when
$Q_{a_1\cdots a_{i-1}}\le N$.

1. Use $p_b(x)$ as above. This gives $1_{K_{b,N}}$ almost
   everywhere. By the [cut identity](../2026-12-28-forms/criterion.md#1-all-denominators),
   at a convergent $l/m$ the absolute form value
   $|(l-mx)(l-m(x-b))|$ is $b$ divided by the height
   of the next digit. This uses just the fractional argument
   $1/(b-x)$ on the other side. At a convergent the
   distance to $x$ is at most 1, so an absolute value below
   1 means membership in that root's hole. Conversely
   a violating fraction is a convergent by the
   $1/(2m^2)$ bound and Legendre. Include the empty convergent.
2. Use any constant initial value in the four-digit hull
   $[u_-,u_+]$. Here $u_-=(\sqrt2-1)/2$, $u_+=2(\sqrt2-1)$.
3. At each site use its minimum with respect to the initial
   fraction in $[u_-,u_+]$, independently for different sites.
   Write $G_{b,N}(x)$ for this test. It dominates both others,
   since $p_b(x)\in[u_-,u_+]$. It decreases with $N$.

The exit proof applies to all three, with no past sites tested.
For clarity the **denominator ratio starts at zero** in all
three cases, regardless of the initial value in the height.
Thus use $p=0$ in (8), which removes the power of $1+p x$
from (7). The last three digits and free-minimum restriction
are justified as before even at the first digit, since
$u_-+1/5>0.39$. Dependence of the initial value on $x$
changes only the first attachment. In the third test,
monotonicity of the inward composition fixes the minimizing
endpoint according to parity. In the first test, with the
digits through the site fixed, the height as a function of
the following tail has derivative between $8/9$ and $10/9$.
Indeed only the inward term can modify the unit derivative,
and both digit compositions have absolute derivative at most
1 while $|p_b'|\le1/9$. Consequently the same near-equality
bound holds. Truncation beyond $2l$ letters also changes the
initial value by $O(2^{-2l})$. At the far end the change of
the initial condition is exponentially small, including in
the minimum version. These facts prove (12), and the versions
with $J_b$ defined by the other two initial tests. In the
third case $J_b=1$ almost surely under $\kappa_b$ by the
[one-sided characterization](../2026-12-28-ceiling/arms.md#3-the-one-sided-law).

For $h\le r$ the asserted mass bound even for
$r^{s-1}G_{b,N}(x)\,dx$ follows from the density. Above this
scale use the decomposition $WB$ of the exit calculation.
The scales of $W$ are comparable to $r$ and their total
weights are bounded by the scale version of the
[word estimates](../2026-12-28-absolutely/words.md#2-uniform-pressure-for-the-larger-family).
For $h$ sufficiently large relative to $r$ stop inside $W$
at scale $h$. Only boundedly many stopped intervals meet
the given interval. Each has weighted cost $O(h^s)$ by
summing its suffixes in a bounded number of scale bins
about $r/h$ and using (9). Use the density for $h\asymp r$.
The infinite bound follows directly from the cylinder
bound for $\kappa_b$.

We will use also the conditional version. For a prefix $v$
of scale $d\ge C r$, the measure
$r^{s-1}1_{G_{b,N}}\,dx$ inside $F_v([0,1])$, in the
argument after $v$, has mass $O(d^s h^s)$ on intervals of
argument length $h$. In fact the image has length at most
$d h$, so the preceding estimate already suffices. These
bounds apply to submeasures and to comparable scales of $N$.

## 2. Regularity of the constant

$D(b)$ is bounded above and below uniformly by the exit
proof, and is Hölder continuous on this interval. For the
latter use (11) and
[the end-law variation bound](../2026-12-28-ceiling/arms.md#4-a-quantitative-change-of-the-two-end-laws).
For $w=|b-a|$ small take $l=\lceil 2\log_2(1/w)\rceil$.
Truncate the reversed end to its first $2l$ digits and
test only its first $l$ sites and the three terminal sites.
The proof of (10) on the limiting laws gives error
$O((1+l)2^{-D_0 l})$ with $D_0=11/20$. Under a common
truncated law any switch due to the ceiling or completion
is confined to a height interval of length $C(w+2^{-l})$
at one of these sites, costing $O((1+l)w^{D_0})$ as in that
proof. Smooth factors, including their exponent, change by
$O(w^{D_0})$. Use the cited marginal bound for changing
the law, and Hölder continuity of $a_b,B(b),d(b)$.
In particular there is no need to identify the infinite
end laws at two nearby ceilings in total variation.
