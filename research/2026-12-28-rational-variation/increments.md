# Upper and lower bounds of the same order

Use $[a,b]=[q-r,q]$ or $[q,q+r]$, with $r>0$ small.
The [grid inequality](../../theory/verified/grid-pressure.md)
applies at this level. All its marked pairs in $X_b$
of height above $a$ have an $O(r)$-nearby exact pair by
[the paired graph proof](fiber.md#1-exact-guards).
Ahlfors regularity therefore gives
$$
       d(b)-d(a)\ll r^{2d(b)} N_r(E_{a,b})
                         \ll r^{2s-\delta}.
$$
Here $E_{a,b}$ is the set of these marked pairs. For any
fixed power of $r$ one can replace $d(a)$ or $d(b)$
in the exponent by $s$ up to bounded factors by the same
grid theorem's Hölder bound.

## Constructing markers

Fix one decorated entrance. Stop each path the first
time the emitted left scale including its entry is at
most $\epsilon r$, for a small fixed $\epsilon>0$.
There are $\asymp r^{-\delta}$ stops. On the primitive
graph from each terminal state choose a fixed path to
$o=(2338,2111)$, with 2111 the four-letter lookahead.
Append this path and denote the resulting outward prefixes
by $U,V$. By finite choices and paired scale comparison
both $\ell_U$ and $\ell_V$ are comparable to $\epsilon r$.
The [chart check](chart.json) verifies two returns to $o$,
with left and right outputs
$$
       (E,E')=(211111212,121111122),\qquad
       (F,F')=(211121212,121211122).
$$
All these digits are binary. Consider first exact infinite
continuations by repeating either loop. The left coordinates
$x_E,x_F$ after the entry and path satisfy
$$
          |x_E-x_F|\asymp \ell_U
$$
by separation of $F_E(J),F_F(J)$ and the derivative bounds.
The corresponding full right coordinates are $13/10-x_E$
and $13/10-x_F$. Cross these two choices so the new central
height differs from $q$ by $\pm|x_E-x_F|$, using the
desired sign. Taking $\epsilon$ sufficiently small puts
this height strictly inside $(a,b)$ with distance at least
$c r$ from the ends for some $c>0$.

Keep just $m$ occurrences of each selected loop after $U,V$.
The change under arbitrary ternary exteriors is bounded
by $O(\epsilon r\,2^{-9m})$, so a single fixed $m$ suffices.
All noncentral positions are strictly below $a$. Indeed
the sites within eight positions of the center see the
accepted entrance with arbitrary $J$ tails. Every farther
3 is before the binary part and its whole radius-eight
window is in one arm of an exact witness. The binary sites
are safe directly. This verifies all positions of each
marker, for any attachments.

Every finished outward scale is comparable to $r$ and both
lengths are $O(\log(1/r))$. Any given completed marker
has bounded multiplicity in the recipes. The center is
specified by the unique height above $a$ with fixed
exteriors. The left cut length has only boundedly many
possibilities in the stopped scale band, and likewise on
the right. At given lengths the original path is fixed by
its two strings and deterministic reading, and the extra
four letters recover the decorations. Thus there are
$\asymp r^{-\delta}$ distinct markers. In particular the
upper bound $N_r(E_{a,b})\ll r^{-\delta}$ has a matching
lower bound already for periodic words with one maximum
per least period. Repeat each marker. A radius-$r$ ball
meets only boundedly many finished prefix pairs by separation
and the bounded number of lengths possible along a single
arm in a fixed scale band.

## Insertions

The total $\ell^{d(a)}$ weight $p_*$ of distinct markers,
with the left word reversed and the center included, is
comparable to $r^{2s-\delta}$. Use the
[safe words](../../theory/verified/safe-scale-words.md)
at $a$ at geometric scales $h_j=h_0\lambda^j$,
$j\ge1$, taking $0<\lambda<1$ sufficiently small that the
word scale bands are disjoint. Each family has weight
bounded below and lengths $O(1+j)$. Consequently their
union has weight at least $c'/z$ under an additional factor
$e^{-z|w|}$, for sufficiently small $z>0$.

Alternate such a word and a marker $k$ times and complete
by infinite 2s. These actual words in $X_b$ have exactly
the $k$ marker centers above $a$. The number of parsings
is at most $C_0^k$, since the finished arm scales determine
each extent up to boundedly many choices. This applies
across all $k$, since the count of centers determines $k$.
The [insertion argument](../../theory/verified/marker-pressure-lower.md)
can now be seen from the length series at $d(a)$.
By the product scale bound $\ell_{vw}\ge\ell_v\ell_w/4$,
that series with penalty $e^{-z|w|}$ dominates
$$
       \sum_{k\ge1}\left(
        C_0^{-1}4^{-2d(a)}(c'/z)
                   p_* e^{-C z\log(1/r)}\right)^k.
$$
Take $z=c''p_*$ with sufficiently small $c''>0$.
Since $p_*\log(1/r)\to0$, this series diverges.
The pressure at $d(a)$ in $X_b$ is therefore at least $z$,
and its absolute slope is bounded by $\log 16$. This
proves the lower bound. In particular the two-sided
ordinary derivative at the center is zero by $P>1$.
