# A projective grid with no closed family up to five digits

**Bounded obstruction.** On the grid specified below there is no
nonempty subfamily of whole closed cells in which each point has at
least one permitted successor in the family. The successor may depend
on the point, may switch coordinate signs and may land on any face.
All legal extensions of total length 1 through 5 are included.
This leaves longer extensions and other cells open. In particular
it gives no gap in either spectrum.

## Grid and rule

Keep the longest suffix that is a proper prefix of a ban and the
last two digits. The bans are `131,32313,31323` on each outward arm.
For words of length at least two these labels and all transitions
are determined by at most four final digits and the proposed digit.
[charts.py](grid/charts.py) enumerates 13 labels and checks consistent
transitions. It chooses a fractional linear map $X_i$ for each label
using thirty forward and reversed interval iterations, centered near
the hulls and rounded onto a common integer scale. The resulting
[input](grid/input.txt) defines the grid exactly. After the count,
each row contains four matrix entries in row-major order, successors
for `1,2,3` ($-1$ for a ban) and an integer $R_i$. The final list
contains 26 bins and their 27 integer cuts $w_k$, chosen near
$S/(1+\exp(-0.098k))$ with $S=2^{21}$. The grid need not contain
all the shapes or equations of earlier searches.

With $X=X_i(x)$ and $Y=sX_j(y)$ for $s=\pm1$, the equation is

$$
 aXY+pX+(1-p)Y-z=0.
$$

This is another normalization of the [bilinear
equation](../2026-12-13-reachable-covers/atlas.md).
The larger linear coefficient goes first. Each pair of labels, sign,
bin $0\le k<26$ and index $0\le m<512$ gives the cell

$$
 \frac{w_k}S\le p\le\frac{w_{k+1}}S,\qquad
 |a|\le c_{ijk}/S,\qquad f_a(u_m)\le z\le f_a(u_{m+1}),
$$
$$
 c_{ijk}=3+\left\lceil
 \frac{106}{10^9}\max_{w=w_k,w_{k+1}}\{(S-w)R_i+wR_j\}
 \right\rceil,\quad u_m=-1+\frac{m}{256},\quad f_a(u)=u+au^2.
$$

These are planar faces in the three coefficients. The knots track
the displacement of the diagonal. The cuts and radius bounds give
$|a|<0.011$, so $f_a$ is strictly increasing on $[-1,1]$.

For a legal word pair $u,v$, substitute $F_u(x'),F_v(y')$ in the
raw tail equation and clear denominators. Use the new labels and
allow any nonzero common rescaling of the four entries, either sign
of the second coordinate and either order of arms. This specifies
the successor relation. No intermediate step must lie in the grid.

## Why each deletion is valid

Start with all $2\cdot13^2\cdot26\cdot512=4,499,456$ cells.
[sieve.cpp](grid/sieve.cpp) looks for points missed by fast approximate
projections. Only [reject.h](grid/reject.h) can authorize a deletion.

1. Check that a proposed point $(p,a,z)$ belongs to the particular
   closed parent, with integer numerators over $2^{21},2^{21},2^{23}$
   respectively. In raw coordinates its matrix, up to scale, is
   $X_i^\mathsf T\left(\begin{smallmatrix}sa&p\\s(1-p)&-z\end{smallmatrix}\right)X_j$.
2. Traverse left digits first and then right digits. Each nonempty
   prefix pair is tested, including either empty arm. At any node
   prune only if all four corners of $[1/4,4/5]^2$ give the same
   strict sign. A bilinear form then has no zero there. The interval
   is invariant under the three digits. Every possible child has
   a zero at $X=Y=u$ for some $u\in[-1,1]$ by monotonicity of $f_a$.
   The input checks ensure $X_i^{-1}([-1,1])\subset[1/4,4/5]$ for
   every label. Hence no descendant of a pruned node can be a child.
3. Convert with the two adjugates of the child maps. If the resulting
   entries are $(A,B,C,D)$ in row-major order, $B,C$ must be nonzero.
   Write $l=\operatorname{sign} B$, $r=\operatorname{sign} C$.
   For $|B|\ge |C|$ use sign $lr$ and
   $(rA,|B|,|C|,lD)/(|B|+|C|)$ in the signed coordinates.
   For $|C|\ge|B|$ try the transposed order too. This considers
   every possible normalization, including both on a tie.
4. Test all closed bins containing the new $p$, including adjacent
   bins at an endpoint. Check the cap and search every relevant
   surviving run using monotonicity. With unnormalized signed
   entries $(a',p',q',d')$, the sign at knot $u=x/256$ is the sign of
   $a'x^2+(p'+q')256x+65536d'$. All run endpoints are exact
   multiples of $1/256$. They start that way, are only split at
   such knots and are checked after every row update.

If no child remains, even a pointwise choice cannot serve the
witness. By induction no closed family present at the start can
lose a member. Deletions in each row use the previous version of
that row, so simultaneous deletions are also safe. The program
checks the sum of remaining and deleted counts in every sweep.

All comparisons in the deletion test are integral. The chart entries
have absolute value $<2^{16}$. Word matrices of length $n$ have
entries at most $4^n$. Each product of a chart, a word and a child
adjugate is bounded by $2^{34+2n}$, and the parent integer matrix
has entries of magnitude at most $2^{24}$. For total length at most
five, child entries have magnitude below $2^{104}$. Multiplication
by a cut after adding two entries stays below $2^{126}$, and knot
tests stay below $2^{123}$. The corner check precedes the adjugates
and uses smaller products. These fit signed 128 bits. Parent
membership and cap calculations fit signed 64 bits.

## Replay

From the repository root with assertions enabled, use

```sh
grid=research/2026-12-13-projective-search/grid
tmp=$(mktemp -d)
python3 -B "$grid/charts.py" > "$tmp/input"
cmp "$grid/input.txt" "$tmp/input"
c++ -O3 -std=c++17 "$grid/sieve.cpp" -o "$tmp/sieve"
"$tmp/sieve" 5 150 < "$tmp/input" > "$tmp/sweeps"
diff -u "$grid/sweeps.txt" "$tmp/sweeps"
```

[Recorded sweeps](grid/sweeps.txt) give pass number, survivors,
cumulative vetoes of proposed point deletions and cumulative
search nodes. The last three survivor counts were 639, 8 and **0**
at pass 104. There were 1,473 vetoes. Floating-point choices may
alter the path, so the decisive test is successful exit with zero
survivors. Reaching the sweep limit with a nonempty table leaves
that replay inconclusive.
