# Both signs at every sufficiently small scale

Use $s=d(q)$, and the [word estimates](../2026-12-28-absolutely/words.md)
with alphabet size four. We recall the required facts. For the
language $\mathcal W_k(t)$ of $X_t$, the sum of $\ell_w^{d(t)}$
at length $k$ is at least 1 and its logarithmic rate (pressure)
is zero. The absolute pressure slope with respect to exponent
is bounded by $\log25$. Even in $\mathcal V_k(t)$, the words
whose minimum at **each site separately** over four-letter
extensions is at most $t$, the sum at $d(t)$ is uniformly
bounded. At length $M$ this weight on words whose fractional
values lie in an interval of size $h\ge2^{1-M}$ is $O(h^{d(t)})$,
allowing any terminal arguments. In $\mathcal V_m^{++}(t)$,
the words safe at *all sites under every exterior*, the sum
at $d(t)$ is uniformly bounded below for all large $m$.
Use the uniform statements for $t$ in a small neighborhood
of each $q$.

## 1. Upper estimate for a zero row

Put $a=q-r$, $b=q+r$ and $M=\lceil4\log_2(1/r)\rceil$.
Take $k>2M$ and one actual extension in $X_b$ for each
$w\in\mathcal W_k(b)$. If a height in the middle $k-2M$
letters exceeds $a$, its two arms belong to the
[approximate cover](graphs.md#4-upper-consequences)
with $O(r^{-D'})$ squares, $D'<D_*$. For that position
and square, the two adjacent length-$M$ words, read
outwards, cost $O(r^{2d(b)})$ by concentration on each side.
One can use terminal zero, enlarging the square by $O(2^{-M})$.
Reversal preserves scales, and both remaining fragments have
bounded length sums at $d(b)$. Otherwise the middle word
belongs to $\mathcal V_{k-2M}(a)$. Its scale is at most
$2^{1-k+2M}$. Sum that word at $d(a)$, the exterior pieces
at $d(b)$. By submultiplicativity and $d(b)\ge s$ this gives
$$
   1\le C k r^{2s-D'}+C\, 2^{(1-k+2M)(d(b)-d(a))}.
$$
Choose $k=\lfloor c r^{-2s+D'}\rfloor$ for sufficiently small
fixed $c>0$. The first term is at most $1/2$, so
$d(b)-d(a)\ll r^{2s-D'}$. Here $2s-D'>B>1$.

## 2. Independent endings in an infinite row

Take the [family of returns](graphs.md#5-lower-consequences)
with exponent $D'>D_*$ and Bernoulli masses bounded by
$C\ell^{D'}$ on cylinders of the first projection.
Decrease $D'$ towards $D_*$ if needed to have $2s>D'$,
which is possible since $s>11/20$. Take $[a,b]$ to be either
$[q-r,q]$ or $[q,q+r]$.

Stop each common code at the first whole symbol with first
scale (including the entry) at most $\epsilon r$, with
$\epsilon>0$ fixed and small. Both scales are comparable
to $\epsilon r$ by the paired estimates and finite costs.
There are at least $c_\epsilon r^{-D'}$ stops by the mass
bound. At each stop consider two infinite continuations,
each repeating a different symbol, with respective first
coordinates $x_1,x_2$. They satisfy $|x_1-x_2|\asymp\epsilon r$
by separation and bounded distortion. The second coordinates
are $q-a_0-x_1,q-a_0-x_2$. Crossing the choices gives either
sign of this displacement from $q$. Choose the desired sign
and fix $\epsilon$ small so that the result lies in $(a,b)$
at distance at least $c_1 r$ from both ends.

Retain only a large fixed number of repeated symbols and take
the fixed exits on both sides. Under arbitrary four-digit
exteriors the additional error is at most $c_1 r/2$, by uniform
contraction on both sides beyond the stop. These finite marked
words have every noncentral site below $a$ by the fixed
margin. Both finished arm scales are comparable to $r$, both
lengths $O(\log(1/r))$, and the full word scale including the
reversed left arm and the marked digit is comparable to $r^2$.
The multiplicity is bounded. In the completion by infinite 2s
the unique height above $a$ identifies the mark and the
left arm determines the stopped word by the fixed lengths
and distinct first symbols. Thus the total weight of the
markers at $d(a)\le s$ is $\gg r^{2s-D'}$.

## 3. From insertions to the lower estimate

Alternate a word of $\mathcal V_m^{++}(a)$ of any sufficiently
large length and one of the markers, $k$ times. Extend by 2s
at both ends. This gives actual words of $X_b$ with precisely
the $k$ marked heights above $a$. Thus $k$ is intrinsic, and
at each mark each outward length has only boundedly many
choices since its scale lies in a fixed band about $r$.
The factorization multiplicity is at most $C_0^k$.

Sum at $d(a)$ with a further factor $e^{-z|w|}$, $z>0$ small.
The first word of each pair contributes at least $c_2/z$
after summing over lengths. Product scales lose a factor at
most 4 per join. The series over all actual words of $X_b$
therefore dominates
$$
       \sum_{k\ge1}
       \left(c_3 z^{-1} r^{2s-D'} e^{-C z\log(1/r)}\right)^k .
$$
For $z=c_4 r^{2s-D'}$ with small $c_4>0$ this diverges. Thus
the pressure of $X_b$ at $d(a)$ is at least $z$, giving
$d(b)-d(a)\ge z/\log25$. Now $2s-D'<B<1$. The two estimates
prove [the proposition](README.md).
