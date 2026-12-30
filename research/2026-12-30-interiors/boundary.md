# Upper box dimension strictly below one

Write $E_{11}$ for [the exact left reach](../2026-12-29-reserved/README.md).
We prove
$$
 \overline{\dim}_{B}\big((\partial L\cup\partial M)
                   \cap [E_{11},\infty)\big)<1 .
$$
The two spectra are closed. On $[E_{11},4.49)$ the
[interval inclusion](../2026-12-29-reserved/README.md) leaves
at most one boundary point. Above 4.528 use
[Hall's ray from the Freiman constant](https://arxiv.org/pdf/2612.39774#page=2).
It suffices to cover $D=(\partial L\cup\partial M)\cap[4.49,4.528]$,
which lies in $M$. We will not use ordered exits at equality in
this estimate.

## Two strict cuts yield an interval of comparable length

For each $t\in D$ choose a realization $h_0=H=t$. Group the paths
by central digit and both outward prefixes stopped at their first
scales $\ell\le r$ at $r=B^{-k}$, $B=2^m>25$. Here
$\ell=Q^{-2}$, so each stopped scale is at least $r/25$.
A group has height diameter at most $2r$. Use the two outward
continuation trees of the group. A success means that the given
path on **each** arm passes a node admitting one of the
[strict cuts](density.md#detecting-interior-by-dimension) after
or at the current stop and strictly before the next stop at
$r/B$. This is a property at a node with any two suitable witnesses
in that tree, not necessarily the given path itself.

There are at most $C B^{1.44}$ next prefix pairs in a group, and
at most $C B^{.92}$ arising from failures by $.72+.20=.92$.
The constant $C$ does not depend on $B$.
In a tree of paths visiting no cut, a split in the tree is a split
in the full group tree at the same cut-free node. The forced packs
therefore apply to the restricted tree too. If necessary consider
whole infinite paths through the next stop when identifying a forced
pack overshooting that stop.

At a success we repeat the
[unique maximum construction](../2026-12-28-absolutely/typical.md#1-preparing-a-marker-with-arbitrary-four-digit-exteriors).
We include the estimates to track the dependence on $r$.
Change both arms at the cuts to the specified bridges and 60 twos,
followed by arbitrary four-digit exteriors. Each inserted fraction
at a cut lies strictly between the two corresponding witness
fractions with distance at least $\tau=10^{-4}$ from either.
If a 4 is an option the preceding digit is 3 or 4 and is retained.
The new center is in $[t-2r,t+2r]$. At a retained site $j>0$
on the right write the prefix up to the cut as $A_j D_j$ with
$|A_j|=j$. Against the witness giving the larger outward
fraction there, we gain at least
$$
            \tau\ell_{D_j}/4
             \ \ge\ \tau r/(4B\ell_{A_j}).
$$
This uses the minimum derivative, submultiplicativity and the
fact that the cut is strictly before the next stop. The old
height is at most $t+2r$, and the other arm costs at most $r$
by agreement through the opposite stop. The same holds on the
left, with possibly different witnesses. Thus every retained site
with $|j|>j_0(B)$ is below $t-4r$, and so are all bridge and pad
sites for small enough $r$, by uniform slack.

For the finitely many remaining sites, derivatives in either
exterior have absolute value between $c_B r$ and $C_B r$.
Indeed the prefix ending at a cut has scale in $(r/B,r]$ and
the added and removed lengths are bounded. At sites $j<k$ the
left derivative at $k$ in absolute value is at most $25/36$ times
that at $j$. Hence the difference of their heights has absolute
left derivative bounded below by $c'_B r$. Fix the right exterior
at all 2s. Take a fixed list of distinct binary left exteriors
longer than the number of pairs of sites. For a sufficiently
small fixed $\xi_B>0$, each pair can be within $\xi_B r$ at at
most one of these choices by the derivative bound and the minimum
separation of the list. At the remaining choice the maximum is
unique with gap at least $\min(\xi_B,1)r$.

Freeze a bounded number of the binary digits on both arms so that
the previous near-site heights change by less than
$\min(\xi_B,1)r/4$ for arbitrary further four-digit tails.
Append a further long **fixed** run of 2s to each frozen prefix.
All added binary sites are below 4. The winner stays unique for
the retained sites. Measured there, both scales are still comparable
to $r$ with constants depending on $B$, and the winning height is in
$[t-4r,t+4r]$. The first [projection radius](projection.md) now
gives an open interval of length at least $b_B r$, $b_B>0$,
inside this window. Every value there is in $L\cap M$ by
[the new-site bound and truncation proof](density.md).
In particular this interval misses $D$. All constants here are
uniform in the group and level after choosing $B$.

## Counting scales

Over $N$ steps starting at a sufficiently late fixed $k_0$, paths
having at most $N/10$ successes give at most
$$
 C_1(2C)^N B^{(.92+.52/10)N}\le C_1 B^{.99N}
$$
final groups, choosing $m$ large first. Indeed fix the successful
steps, use the two counts at each stage and sum over choices. The
groups give covers at length $2 B^{-k_0-N}$.

Consider instead a point with more than $N/10$ successes.
Use ordinary half-open dyadic cells and their fixed translates by
$1/3$ and $2/3$. At depth $mk-6$ one of these grids has a cell
containing $[t-4r,t+4r]$ in its interior, since the boundaries
of different grids at that depth are $64r/3$ apart. Such a cell
is flagged if at least one of its depth-$h$ descendants misses
$D$, where $h$ is a fixed positive integer with $128\cdot2^{-h}<b_B$.
At each success we have such a flag by the preceding interval.
Some grid and some residue of depths modulo $h$ therefore give
at least $N/(30h)$ flagged ancestors of the point, allowing unused
levels. Take final depth $n=m(k_0+N)$ and ignore the bounded
number of flags too close to $n$ to finish the step of length $h$.

For a fixed grid and residue start at its finitely many occupied
cells of that residue in the first $h$ levels. Divide unit mass
per such root equally among the occupied descendants at each
step of length $h$, and similarly at a final shorter step.
Use only the cell tree down to depth $n$. A cell on one of the
stated paths has mass at least
$$
           2^{-n}(1-2^{-h})^{-N/(30h)+O(1)}.
$$
Indeed each flag saves at least one of the $2^h$ children.
There are thus $O(2^{(1-\epsilon)n})$ such cells for some
$\epsilon>0$, even summing over grids and residues. The half-open
convention counts grid endpoints as well. Combining the two cases
gives the strict upper box bound, since the final scales for
successive $N$ have fixed ratio.

## A conditional extension to the target

If [hypothesis (H) for cp35](../2026-12-21-transfer/README.md)
holds then the same upper box bound holds on $[4.1,\infty)$.
In fact on $[4.1,E_{11}]$ all realizations are ternary. Use the
[ternary cuts and exterior estimates](../2026-12-28-absolutely/typical.md#1-preparing-a-marker-with-arbitrary-four-digit-exteriors)
with failure exponent $.88$ and total exponent $1.44$. Repeat the
success construction above. After the final pads take cp35 tails
from the all-2 state. The noncentral estimates and closure by
short return words in the cited transfer proof apply since the
cp35 cap is below $4.09999$. Increase the fixed pads if necessary.
The two coefficients at the winner have magnitudes comparable
to $r$, so their signed ratio stays in a compact subset of
$\mathbb R\setminus\{0\}$. The transfer lemma in that proof yields
a nondegenerate common interval locally in both shapes and this
ratio. Compactness gives a uniform positive lower bound on its
normalized length. No particular location within the window is
needed. This supplies $b_B$ and proves the conditional claim.
The same reasoning works for a connected background with those
transfer and padding properties and a strict cap below 4.1.
No such hypothesis is inferred from the upper-range computation.
