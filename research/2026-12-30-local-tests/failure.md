# Long false tests at typical marked heights

Let $J_1=[4.1,4.128]$. We use the [two-arm conventions](eight.md)
and a neighborhood of any actual marked representation as in
[the localized slice result](slices.md). All heights of interest
here have central digit 3 and use only ternary digits.

**Theorem.** For each sufficiently small $\eta>0$, outside a subset
of $J_1\cap M$ of Hausdorff dimension strictly below one, the
following holds. Take a marked height $t$ and **any** such neighborhood.
There is a constant $C$ such that for all integers $D\ge1,J\ge0$
with $N=D+J$ sufficiently large, at every real scale parameter
$v\ge C N$ sufficiently large for the neighborhood, one can find
at least
$$
                         \exp((2d(t)-1-\eta)v)
$$
pairs of even prefixes $U,V$ in that neighborhood, mutually
incomparable on each axis, ending in `33` and with
$\ell_U,\ell_V\asymp e^{-v}$ and $d_U/d_V=1+o(1)$ as $N\to\infty$.

* No completion of those prefixes has $h_0=H=t$. In fact an
  interval about $t$ of radius at least $e^{-v-C N}$ misses
  **all** marked heights with these prefixes.
* Yet for **each** pair there are at least $2^{\lfloor D/b_N\rfloor}$
  distinct further pairs of $D$ digits each, distinct on either
  coordinate, with
  $$
                  b_N=\frac{4\log N}{\log(1/\tau)}+O(1),
       \qquad \tau=\frac{2807-53\sqrt{2805}}2 .
  $$
  Each has a continuation by $J$ more digits per arm after which
  the same two cylinders admit genuine strict maxima on both
  sides of $t$, belonging to $L_3\cap M_3$. All noncentral sites
  in these witnesses are below $t$ by a fixed positive margin
  for this neighborhood and height. The entire tails after $U,V$
  can be taken in the graph cp35 from its state `3`.

In particular for polynomial lookahead $J\le D^p$ the number per
pair grows at least as $\exp(c_p D/\log D)$. The statement permits
arbitrarily large $J$ but in that case the displayed floor can
be zero. These are holes for prescribed prefixes at genuine
spectral heights. No complementary interval of the whole spectrum
is asserted.

In the regime $N\to\infty$, $N=o(v)$ the outer multiplicity has
the **sharp exponential rate** $2d(t)-1$ at almost every such
height, using a countable sequence of tolerances. Indeed any
bracketing product at scales $\asymp e^{-v}$ meets the variable
ceiling test $|h_0-t|\le C e^{-v}$, $H\le t+C e^{-v}$ by
the diameter bound on its central values. The
[upper count](../2026-12-28-slices/marked.md#upper-dimensions-including-variable-ceilings)
in boxes of that size gives the matching upper exponent. With
fixed comparability constants only boundedly many word pairs meet
one such box, by digit separation and bounded nesting. One may
use the same comparability constants throughout the lower bounds
since $e^v\ell_U,e^v\ell_V$ converge to the same positive chart
constant in the construction below.

## Two necessary exclusions suffice for isolation

Use the row 1 constants and coordinate $Z$ of
[the charts](../2026-12-30-overhang/charts.md). The inner set $C$
is the image by $Z$ of the cp35 tails from context `3`.
For the outer set $C^+$ allow any infinite ternary tail $w$ such
that `33` followed by $w$ avoids `3131` and `333132`, and take
the same image. We have $C\subset C^+$ since cp35 forbids `131`
and `3132`. The outer restriction applies after **any** prefix
ending in `33` in a word of height at most $4.128$.
Indeed [outer.py](outer.py) uses the following four cuts and
their reversals, where the star is 3 and the other digits are
in ordinary left-to-right order:
$$
           31{*}1,\quad21{*}1,\quad132{*}12,\quad232{*}123.
$$
All give a strictly larger height already with free ends
$[1/4,4/5]$. At $3331{*}2$, minimize independently on each
arm through seven digits avoiding these cuts. The minimum lower
bounds use $1333313$ and $2132333$, giving
$101278751/24534575>4.128$ including the 3. Apply also to
reflected sequences. For $t=4.128$ drop the endpoint in the
theorem's exceptional set when using a neighborhood of heights.

As in the inner chart $B=3133$ gives the leftmost block after
`33`. The first three digits of the minimum are `313`, and
the fourth is forced by the two exclusions. The same applies
after each copy of $B$, and the minimum is attained by the
inner periodic tail. Thus
$$
  C^+\subset[0,2],\qquad
  C^+\cap[0,\tau^j]\subset\tau^j C^+ .
$$
For the second inclusion, the $B^j$ cylinder reaches $\tau^j$
by the inner tail at 1 and is strictly ordered before any other.
For the bound 2 use $Z(4/5)<2$. On $(C^+)^2$ the condition
$|x+y-H_*|\le10^{-12}$ forces the initial words $(P,Q)$ or
$(Q,P)$ with
$$
                 P=321333,\qquad Q=331233,\qquad H_*=a+b .
$$
Here $H_*$ is the row constant, distinct from the supremum of
heights. The [receipt](outer.json) uses 90 nodes. At each node
every possible next digit is visited on the split coordinate
unless excluded by the two words. The hull uses free ends
$[1/4,4/5]$, rounded out on the $10^{-26}$ grid after applying
$Z$. The second independent example in the receipt uses row 3.

## A target missed by the outer set and bracketed by the inner one

Use [the mirror construction](../2026-12-30-overhang/mirrors.md)
for row 1. Write $m\ge6$ for the smallest integer such that
$\rho=\lambda\tau^m\le1/N$, and set
$$
 b_N=6+4m,\quad k=\lfloor D/b_N\rfloor,\quad n=\lceil N/b_N\rceil+1,
 \qquad \epsilon=10^{-14},\qquad d_0=\epsilon\rho^n/8 .
$$
Then $m\to\infty$, $n\rho=o(1)$ and $\rho^n\ge e^{-C_1 N}$.
The two product blocks use words $PB^m,QB^m$ in either order.
Write $\Phi_m$ for the additive expression (2) there. Its
summands are $\alpha_i^* p_{s_i}$, with
$p_s(x)=x/(1+sx)$, $s_i=O(\tau^m)$ and
$\alpha_i^*=1+O(\tau^m)$. The symmetric bilinear form $E$ there
satisfies
$$
 E(x,y)=(1+s_1x)(1+s_2y)(\Phi_m(x,y)-H_*),\qquad
 E(T_\omega z)=\rho^{|\omega|}(1+o(1)) E(z)
$$
uniformly on $[0,2]^2$ for product strings $|\omega|\le n$.
Indeed each factor is $\rho(1+O(\tau^m))$ and $\lambda$ is fixed.

We record why the [negative gap argument](../2026-12-30-overhang/radius.md#2-actual-gaps)
still works. For $-\epsilon\le E<0$, isolation applies since
$E=x+y-H_*+O(\tau^m)$. Suppose the initial words are $P,Q$.
The coordinates are $x=f_P(x_0),y=f_Q(y_0)$ with $x_0,y_0\in C^+$
because the words end in `33`. The derivatives of $E$ are at least
$1/2$ and $E(a,b)=-\rho H_*$. As both fractional denominators
in $f_P,f_Q$ are at most 1 and positive,
$\lambda(x_0+y_0)\le2\rho H_*<\rho$. Hence the next $m$ copies
of $B$ are forced on both sides, and the remaining point belongs
to $(C^+)^2$. The other orientation gives the same conclusions,
including $E\ge-\rho H_*$.

If $|\Phi_m-(H_*-d_0)|\le d_0/2$, the value of $E$ is negative
of magnitude between $d_0/3$ and $2d_0$ for large $m$. After
$j\le n$ forced blocks this becomes a magnitude between
$d_0/(4\rho^j)$ and $3d_0/\rho^j$, always below $\epsilon$.
At $j=n$ it exceeds $\rho H_*$, impossible. On the other hand
after **any** $n$ blocks use the remaining points $(0,0)$ and
$(1,1)$ of $C^2$. The two signs of $\Phi_m-(H_*-d_0)$ are
opposite, with margins at least $.05\rho^n$ by the same identity.
Thus a sup norm perturbation below $d_0/8$ preserves the needed
gap and both brackets.

## Fitting actual words at the mark

Use (8) of [the localization](slices.md). Choose a sufficiently
large fixed $K$ and append the two suffixes
$$
       S_i=2^{\,2\lceil K N\rceil}33(P_i B^m)^l,\qquad
       P_1=P,\quad P_2=Q,\quad l=\lceil K N/b_N\rceil .
$$
Write $G_i=F_{S_i}Z^{-1}$, $x_i=G_i(0)$, $c_i=G_i'(0)$.
They have $x_i\in[0,1]$ and $e^{-C_2 N}\le c_i\le1$ for large
$N$, by their lengths and positivity. Prescribe
$$
                    \alpha_i=\alpha_i^*/c_i,\qquad z=-H_*+d_0 .
$$
These targets are in range if $v\ge C N$ with $C$ large enough.
For each resulting pair append $S_i$ to obtain $U,V$. On the
square $[0,2]^2$ the normalized physical equation satisfies
$$
 e^v\left(3+F_U Z^{-1}(x)+F_V Z^{-1}(y)-t\right)
       =\Phi_m(x,y)-H_*+d_0+O(e^{-\sigma v}+2^{-K N}).
$$
Here is the shape estimate in detail. For a prefix $W$, subtract
the value of $F_W Z^{-1}$ at 0 and divide by its derivative there.
This gives $p_s$ with $s$ a smooth function of $r_W$ near the
limiting reversed shape $r_*$, taking value 0 there. In fact $s$
is the ratio of the linear and constant coefficients of the
denominator after composing $(r_W,1)$ with the matrix of $Z^{-1}$.
It is bounded and smooth there since the constant coefficient
is proportional to $1+r_W m_*>0$. The reversed last $l$ blocks
agree with the respective periodic past of (2), so their shapes
differ by at most $2^{1-KN}$. For large $N$ the denominators
on $[0,2]$ are bounded away from zero. This proves the displayed
estimate by (8) and the chain rule. It also gives
$\ell_U,\ell_V\asymp e^{-v}$ and $d_U/d_V\to1$, since the two
normalized derivatives tend to 1 and both reversed shapes tend
to $r_*$. Increase $K$ first and then $C$ to make the error
less than $d_0/8$, using $\rho^n\ge e^{-C_1 N}$.

This excludes every actual marked value sufficiently close to
$t$ within these cylinders by the outer argument. For the brackets
choose the first $k$ blocks freely, then complete to $n$ by a
fixed choice. Already at $D$ digits these choices are distinct
on each axis. The two witnesses for each choice agree through
$N$ digits after the root, by $n b_N\ge N$.

## Verification away from the center

The first part of the long run of twos is the required terminal
pad for the old sites in (8). From the all-2 state of cp35 one
can read `33` and arrive at `3`, since the memory is at most
10 and the checker verifies this transition after 18 twos.
The two long blocks return there. On both sides every cp35
completion is therefore available. With an infinite run of twos
towards the inside their sites are below $4.09999$, also after
reflection. Comparing through at least 24 digits in each direction
costs less than $10^{-6}$ as in
[the transfer proof](../2026-12-21-transfer/README.md).
The pad itself has height below 4. Together with (8) this gives
a uniform positive margin for all sites other than the mark.
The bracket heights approach $t$ uniformly, so the mark is
strictly maximal. To see membership in $L_3$ as well, truncate
each cp35 tail arbitrarily late, connect back to the all-2 state,
and surround the word by long runs of twos. The cp35 bound also
applies at the new ends. Repeat these words with increasing
separation, or take limits of their periodic heights. This proves
both claimed spectral memberships.
