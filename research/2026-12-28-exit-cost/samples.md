# From site mass to finite samples

Use the notation of [the result](README.md). Suppose along some
sequence $r\downarrow0$, writing $L=\log(1/r)$, that
$$
              \omega_{q+r}\{h_0>q-r\}\ge e^{-(2s-\alpha)L}
                                                                    \tag{2}
$$
for a fixed $\alpha>0$. We shall show $\alpha\le D$.
Subsequence extractions are allowed. An exponent bigger than
$D$ in (2) would follow from any failure of (1).
Constants can depend on $q,\alpha$ and fixed multiples of $L$
in length cutoffs. Write $F_v$ for the continued fraction prefix
map, $Q(v)$ for its continuant and $\ell_v=Q(v)^{-2}$.

## 1. Strict completions

For words of length $O(L)$ use the
[minimum test and bounds](../2026-12-28-absolutely/words.md)
at $q+r$, with weights $\ell_v^s$. This change from exponent
$d(q+r)$ costs a bounded factor by Hölder continuity of $d$
and $\ell_v\ge25^{-|v|}$. In particular each length sum is
$O(1)$, and for length $m$ an interval of length $h\ge2^{1-m}$
in the fractional value costs $O(h^s)$ even with arbitrary
terminal arguments. A cylinder on consecutive sites costs
$O(\ell_v^s)$ by the equilibrium bound. We may split into any
fixed number of adjacent fragments, reverse orientations,
drop restrictions down to the minimum test on each, and use
the product of their weights as an upper bound up to a constant.

Fix $0<\beta<1$ so that $2s\beta<\alpha$. For a large fixed
$C$ discard configurations in (2) with
$$
            h_i>q-r e^{\beta L}\quad(0<|i|\le\lceil CL\rceil).
$$
They have mass $O(L e^{-2s(1-\beta)L})$. Indeed, for each $i$
fix the two tested digits and the intervening word.
The [two-site calculation](../2026-12-28-ceiling/two.md#1-uniformly-for-every-second-position)
confines both outward values to intervals of length
$O(r e^{\beta L})$. The two maps through the intervening word
and the far digit have Lipschitz constants at most $1/9$.
Use a fragment of length $\lceil4L\rceil$ in each outer direction,
the interval bounds on both and the length sum on the middle.
There is no period identification in this use of the calculation.

Take $W$ to be the central block of radius $n=\lceil cL\rceil$
with $c$ so large that $2^{1-n}<e^{-7L}$.
For each $W$ consider pairs of outward extensions of length
$m=\lceil CL\rceil-n$ occurring in the undiscarded set.
Use the [rectangle estimate](../2026-12-28-absolutely/words.md#2-uniform-pressure-for-the-larger-family)
on this subset. The total product weight for any one $W$
with no rectangle is at most $C_0 e^{-\kappa m}$ with
$\kappa>0$ uniform. The exponent change costs a factor
$1+o(1)$ for any fixed $C$. Summing the weight of $W$ itself
costs $O(1)$. Choose $C>c$ large enough that this loss is
$o(e^{-2sL})$.

In each remaining $W$ there are outward prefixes $P,Q$
such that after them both choices 1 versus some digit at least
3 occur, in all four combinations. Use **one** completion
$$
                      2^\infty P^{\rm rev} W Q\,2^\infty .
$$
At every noncentral site inside $P^{\rm rev}WQ$ choose the
quadrant increasing both terms of that site's height relative
to the displayed sequence. This works by strict ordering about
a tail starting with 2, with the parity on each side of that
site. Every such site therefore has height at most $q-r e^{\beta L}$.
The added twos have height $<4$. For each original configuration
represented by this completion the central height changes by
$O(e^{-7L})$. We keep **original mass** for counting. All
estimates of that mass below use the original $X_{q+r}$.

## 2. The size of the remaining constraint

At a noncentral site $i$ put
$$
     y_i=2\log Q(\text{outward arm prefix through }i),\qquad
     d_i=q-h_i,\qquad t_i=\log(1/d_i).
$$
Use these variables for the original sequence only on
$0<|i|\le\lceil CL\rceil$, and on all sites off the mark
for the completion. They are well defined and
$t_i\le(1-\beta)L$ for large $L$. Form
$$
              a_*=\max\left(0,\ \sup_i(t_i-|y_i-L|)\right).
$$
Only $y_i\le2L$ matter. Such sites are inside $W$. Their
outward remaining prefix to the end of $W$ has scale
$O(e^{-5L})$ by the continuant product estimates.
The corresponding inward errors are at most $O(e^{-7L})$
through the other arm. Thus $d_i$ changes by $O(e^{-5L})$,
so $a_*$ changes by $o(1)$ uniformly.

Select one central digit and a bin of width 1 for the
original $a_*$, retaining mass at least
$\exp(-(2s-\alpha)L-o(L))$, since there are $O(L)$ bins.
After taking a subsequence both versions satisfy uniformly
$$
                    a_*=\theta L+o(L),\qquad 0\le\theta\le1.    \tag{3}
$$
Use the [balanced rational graph](../2026-12-28-rational-dimension/coordinates.md#1-from-a-putative-failure-of-the-local-bound-to-paths)
on the full four-letter arms at the fixed center.
Project the completion to a full-alphabet exact pair, changing
each arm by $O(r)$. No further inequalities are required of
this projected pair. Fix one projection per completion.

After $j$ edges write $u_j,v_j$ for the two arm words and
$z_j=\log(Q(u_j)Q(v_j))$. The last cut $b$ before first
crossing above $L-\sqrt L$ has
$$
 b\asymp L,\quad z_b=L-\sqrt L+O(1),\quad
 c_0(j-i)-B\le z_j-z_i\le B(j-i) \quad (0\le i\le j).           \tag{4}
$$
The $z_j$ are nondecreasing and $z_0=0$. By balance,
$2\log Q(u_j),2\log Q(v_j)=z_j+O(1)$ separately.
In particular through $b$ the projected digits are the same
as in the original and completed sequences, by digit separation.
For the digit read at edge $i\le b$ we have $y=z_i+O(1)$.
The notation for the site will switch from physical indices
to edge indices in [the length calculation](lengths.md).


## 3. Extra mass cost at the terminal cut

For **each** terminal path prefix through $b$ the original mass
represented by it is at most
$$
                     \exp(-(2s+s\theta)L+o(L)).                \tag{5}
$$
Indeed the two cylinder weights cost
$e^{-2sz_b}=e^{-2sL+o(L)}$. This suffices for $\theta=0$.
Otherwise some original noncentral site $i$ satisfies
$$
              0<q-h_i\le \exp(-\theta L-|y_i-L|+o(L)).
$$
There are $O(L)$ choices for it. Extend the **opposite**
arm from the stopping prefix by $\lceil10L\rceil$ digits.
Keep those fixed temporarily, so the inward term at $i$ is
determined within $O(e^{-6L})$ once the digits through $i$
on its own arm are fixed. Summing the opposite extension
later costs $O(1)$.

If the site is within its own stopping prefix, write the
outward fraction there as $F_w(x)$, where $w$ consists
of the remaining letters on that arm through the stop.
Then $|F_w'|\asymp e^{y_i-z_b}$ on $[0,1]$ by balance and
the continuant product estimate. Hence $x$ is confined to
an interval of length at most
$$
            \exp(-\theta L-|y_i-L|+z_b-y_i+o(L))
                         \le \exp(-\theta L+o(L)).
$$
The inward uncertainty is absorbed here using $0\le y_i\le2L$.
If the site is farther out, fix the additional digits through
the site, with length sum $O(1)$. The outward fraction starting
just after it satisfies the same final interval bound directly.
In both cases use $\lceil4L\rceil$ digits for the outward
interval test, enlarging if needed to length at least
$2^{1-\lceil4L\rceil}$. This costs $\exp(-s\theta L+o(L))$,
proving (5). All bounds can be taken on finite unions of
cylinders even if the choices made for witnesses are arbitrary.

There are $O(L)$ possible $b$. By (2)–(5) keep $M$ distinct
path words of one length $b$, one completed and one projected
representative per word, with
$$
                \log M\ge(\alpha+s\theta)L-o(L).               \tag{6}
$$
All paths start at the same root. The only restrictions
on the part of a completion beyond the two stops that will
be used are strictness, (3), agreement through the stop,
and the eventual strings of twos.
