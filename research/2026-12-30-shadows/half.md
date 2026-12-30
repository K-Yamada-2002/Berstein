# Half a turn

In the [notation of this note](README.md), put
$$
 H=\frac{192+8\sqrt{410}}{83},\qquad
 \alpha_*=\frac{24-\sqrt{410}}8=\frac2H .
$$
Then $c(1/2)=H$. The minimizing $x$ are $1/H$ up to sign and
translation by $1/2$.

By these symmetries arrange $0<x\le1/4$ and put $\alpha=2x$.
Rationals are excluded by infinite height. The two translates together give
$$
 \max(V(x),V(x-1/2))=
 \max\left\{2\sup_{q\ \mathrm{odd}}\frac1{q\|q\alpha\|},\
                         \frac12 V(\alpha)\right\}.
$$
For odd $q$ the two distances minimize over integers and
half-integers. Even denominators $2k$ on the left give the
unweighted test for $k$ on the right, multiplied by $1/2$.
For a cap greater than 4, it suffices to test the convergents
of $\alpha$ with weight 2 at odd denominators and $1/2$ at even
ones. Indeed a violation at odd denominator remains odd after
reduction, and a violation for the second test either retains its
weight or increases it. The unweighted height of a violation
exceeds 2, so Legendre's criterion applies.

Assume the cap $H$. Every digit is at most 8 and a digit after
an odd denominator is at most 2. Thus the expansion starts with
2 and the first height gives $2/\alpha\le H$, or $\alpha\ge\alpha_*$.

Consider the even denominator now reached. Its previous denominator
is odd and the ratio of previous to current is $v\ge1/2$.
The next digit $a$ produces an odd denominator, so its future has
value greater than $1/3$. The inequality $8+1/2+1/3>2H$
implies $a\le7$. The next digit has past at least $1/8$ and
future greater than $1/9$. It must be 1 since
$2+1/8+1/9>H/2$. This yields another odd denominator. Its next
digit is also 1 since its past is at least $1/2$. We return to an
even denominator with ratio at least $1/2$. Hence the blocks
after the initial 2 are $a,1,1$.

If $a=7$, the following block must have first digit at least 4.
At the last 1 of the present block the past is at least $15/17$.
A following digit at most 3 would give future at least $3/11$
because that digit is followed by two ones. But
$1+15/17+3/11>H/2$.

It follows by alternating continued fraction order that
$$
 \alpha\le[0;2,\overline{711411}]=\alpha_* .
$$
Indeed at the first difference an even position starting a block
cannot exceed 7, and an odd one preceded by the 7 block cannot be
smaller than 4. The period matrix has rows $(11,20),(83,151)$.
Its positive fixed point $z$ solves $83z^2+140z-20=0$ and
$1/(2+z)=\alpha_*$. Equality is therefore forced.

Conversely the initial weighted height of this word is $H$.
At the leading 7 or 4 each adjacent fraction is at most $2/3$,
so the weighted height is at most $(7+4/3)/2$. At either 1
one fraction is at most $1/(4+1/2)=2/9$ and the other at most
$8/9$, giving at most $2(1+2/9+8/9)$. Both bounds are smaller
than $H$. This proves attainment as well as uniqueness modulo the
stated symmetries.
