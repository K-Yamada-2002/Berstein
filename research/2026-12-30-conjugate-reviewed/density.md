# Width on both sides of every retained maximum

Let $b$ be one of the [347 heights](maxima.txt), $S$ the relative
support of variation of the arm dimension as in the
[principal component argument](https://github.com/K-Yamada-2002/Berstein/blob/a8a0a7d04a77d5b416247963109833c03adff97a/research/2026-12-28-components/support.md#2-principal-heights),
and $E=S\cap L_3\cap M_3$.
There exist $c>0$ and $r_0>0$ such that, for both signs and
$0<r<r_0$,
$$
       |\{h\in[cr,r]: b\pm h\in E\}|\ \ge\ cr .                 \tag{16}
$$
Length denotes Lebesgue measure. We can take common constants on
this finite list, without an explicit numerical value. The same
bound holds when requiring a representation whose two exterior
fractions are $O(r)$ from the recorded ones. This is a lower density
result. It gives no whole interval about $b$.

## Two independently variable tails at comparable scales

Use one of the two constructions of
[the enumeration](sweep.md#removing-the-surviving-candidates).
For a prefix matrix with bottom row $(c,d)$ acting on a fraction
in $[0,1]$, the absolute derivative is between $1/(4d^2)$ and
$1/d^2$. The second derivative is bounded in magnitude by twice
the first. Thus the magnitude of a change at the indicated cut
is comparable to $d^{-2}$ using the strict signed change there.
The multiplier from one choice of $j$ to the next is bounded
away from zero on this scale since the inserted word is fixed.

For even peak distance use both decreases for the lower side
and both increases for the upper side. Choose the two repetition
counts independently to have $d^{-2}\asymp r$ on each side,
small enough that all peak changes are $<r/2$ in magnitude.
Then both peaks move by at least a constant times $r$ in the
specified direction. For odd distance and an increase, use the
left increase and right decrease with the same scale choice.
The first peak increases by at least a constant times $r$.
For odd distance and a decrease, take equal repetition counts
in the matched construction. The two scales are comparable,
by symmetry or the common eigenvalue computation. The strict
ratio inequalities in that calculation imply both peaks
decrease by at least a constant times $r$. This also follows
directly from the positive derivative along the equal-decrease
direction in the symmetric case. All choices are for sufficiently
small $r$.

There is a uniform margin at every remaining site, by the window
checks and the original slack. Keep a sufficiently large fixed
number $L$ of 2s after the new seam on each side and let both
continuations be **arbitrary** binary tails. The change at either
peak is $O(r\,l(2^L))$ in the notation of
[the scale proof](https://github.com/K-Yamada-2002/Berstein/blob/a8a0a7d04a77d5b416247963109833c03adff97a/research/2026-12-30-conjugate-bounds/scales.md). The change at any fixed-part
position with digit 3 is $O(l(2^L))$ since the new tails are beyond
the entire retained pad. Digits 1 and 2 still have height below
4. Taking $L$ large preserves all the strict bounds just used,
with room in the constants. Every resulting maximum is one of
the two indicated heights and on the desired side at distance
between $c_1r$ and $r$ from $b$.

Each such maximum belongs to $M_3$ by construction. Truncate
the binary continuations at increasing lengths and pad by all
2s. The supremum of heights converges since only finitely many
positions have digit 3. The maxima with padding lie in $S$ by
the [padded-word criterion](https://github.com/K-Yamada-2002/Berstein/blob/a8a0a7d04a77d5b416247963109833c03adff97a/research/2026-12-28-components/refinement.md#results).
The limit lies there by relative closedness. Repeating the
successive truncations with growing pads realizes the same
limsup with ternary digits. In detail, all 3s occur in copies
of the fixed finite core for this $r$, and at each of those
positions the heights converge to their two-sided values.
This gives $L_3$.

## From sums to maxima

Take the fixed binary Cantor probability in the
[reviewed smoothing proof](../../theory/verified/2026-12-27-density-one/README.md#2-uniform-smoothing-for-all-smooth-maps-with-fixed-derivative-bounds)
and independent continuations with this law. At either one of
the two peaks, subtract $b$ and divide by $r$. The resulting
function is the sum of two separate functions of the remaining
tails, plus a constant. The absolute first derivatives are bounded
above and away from zero, and second derivatives are bounded,
uniformly in $r$. Indeed the two prefix scales are comparable
to $r$, also after the extra fixed digits to the other peak and
the two pads. The normalized functions can be translated to
have bounded values. Their sum before such translations already
lies in a fixed bounded interval.

The cited proof gives absolute continuity and uniform
$L^1$ continuity of the densities in this fixed-bounds family.
Equivalently use its summable uniform dyadic approximation error
in $L^1$. In particular the two laws are uniformly absolutely
continuous with respect to length. For instance, fix one smooth
approximation so the $L^1$ error is below $1/8$, then use its
uniform supremum bound to make the mass of every sufficiently
short measurable set smaller than $1/4$.

The event that the normalized **maximum** belongs to a measurable
set is contained in the union of the corresponding two events for
the peaks. Its law therefore gives mass less than $1/2$ to every
set shorter than a fixed constant. Its compact image has at least
that length. Undo the normalization and decrease the constant
to at most $c_1$ to obtain (16). This use of smoothing does not
assume independence between the two peak heights.
