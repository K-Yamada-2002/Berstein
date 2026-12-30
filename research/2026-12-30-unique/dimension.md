# A synchronized set of unique representations

Use the two occurrences of state B given by
[the selection argument](selection.md), in the **same** graph.
Suppose $G$ on the unit square has partial derivatives of the
same strict sign, with
$$
   \frac{\inf_{j=1,2,\ p\in[0,1]^2}|\partial_jG(p)|}
        {\sup_{j=1,2,\ p\in[0,1]^2}|\partial_jG(p)|}
                           \ge \frac{999}{1000}=m.
$$
We apply $G$ in the coordinates $(Z_B(x),Z_B(y))$ for the two
points of $K_B$. Its range on this product is separated from
the other values coming from the original competitors, as in
the selection proof.

## Comparing one more word with all alternatives

An affine change of $p_r(x)=x/(1+rx)$ gives $Z_B(x)$, with
$r=1/(-\bar H_B)>0$. At a synchronized word $D$ the new
coordinate $Z_B F_D$ on both arms is again an affine change
of $p_s$ with **identical** affine part on both arms. Indeed
for $[D]=\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)$
the new shape is $s=(c+ra)/(d+rb)=F_{\operatorname{rev}D}(r)$.
Thus, after changing output sign when needed, a comparison
of the images of two pairs can be made by summing their two
$p_s$ differences with positive weights of ratio at least $m$
(smaller over larger). The mean value theorem on two successive
segments suffices. This usage does not degrade the value of $m$
at long prefixes.

[The routes](routes.txt) have vertices $(i,V)$ consisting of
the common graph state and the last three digits of the
synchronized past. The initial vertex has state B and `333`.
An enclosure for the shape is $[l,r]=F_{\operatorname{rev} V}
[1/4,4/5]$, with interval ends sorted. The initial shape belongs
to this interval by [direct comparison](diagonal.py).
Appending $w$ changes the state by reading $w$ and the word to
the last three digits of $Vw$. The new interval contains all
propagated shapes. Each row is prefix-free.

Consider a selected word $w$ in a row. To isolate both copies
it suffices to separate every other pair of points from the
**whole range** on the two copies. Compare first with its
lowest input endpoint $z$ in the original fraction coordinate,
using the sign for increasing output. An alternative pair of
input upper endpoints $x\le y$ gives strictly smaller output if
$y<z$, or if $x<z\le y$ and
$$
       (y-z)(1+l x)<m(z-x)(1+l y).                         \tag{3}
$$
Indeed $(1+s x)/(1+s y)$ is nonincreasing in $s$. For the
opposite comparison take $z$ the highest selected endpoint and
$x\le y$ the two alternative lower endpoints. It suffices that
$x>z$, or that $x\le z<y$ and
$$
       (z-x)(1+r y)<m(y-z)(1+r x).                         \tag{4}
$$
All inputs may be enlarged outward within the hull of the current
state. If a rounded interval goes slightly outside that hull,
apply the bounds to the true points, using monotonicity of $p_s$
for the numerical enlargement. No extension of $G$ is required.

The [check](diagonal.py) starts with the full ordered product at
the row state and enlarges cylinder endpoints by
[the two-tick bounds](../2026-12-30-chambers/radius.md#exclusion-of-all-other-directions).
It closes a pair if both words already start with $w$.
Otherwise it applies the strict comparisons, or splits one side
over all its outgoing digits and repeats. Swaps of the two
intervals in the test are harmless, since the comparisons hold
for **either** assignment to the two coordinates. This procedure
terminates on the supplied rows.

|graph|vertices|words|nodes visited|both selected|strict separations|
|---|---:|---:|---:|---:|---:|
|cp35|34|65|769|65|434|
|nine|12|28|556|28|340|

Every infinite path now gives levels with **unique**
representations. Indeed any other pair must stay in the two
copies of the selected word at every step. Cylinder diameters
vanish, so it must equal the selected pair. Moreover these levels
belong to the boundary. At any finite path its product has a
range separated on both sides from all other products (iterate
the strict comparisons over the finitely many steps and use the
initial isolation). Its maximum is therefore followed by a
nonempty gap, possibly extending to infinity. These maxima
approach the chosen level. The minima give the same conclusion
on the other side.

## Dimension of the path set

For each vertex $i$ here including the past suffix, take an edge
$w:i\to j$ with matrix bottom right entry $d$ and top right $b$.
Put $u_w=d+r b$ with $r$ the upper past bound at $i$.
For the dimensions
$$
     \sigma_{\rm cp35}=.256,\qquad \sigma_{\rm nine}=.255
$$
[the exact weights](diagonal.json) satisfy
$$
          \sum_{w:i\to j} u_w^{-2\sigma} h_j
                         \ge \beta h_i,\qquad h_i>0,
\qquad
 \beta=\begin{cases}
  1.001559650923 &\text{cp35},\\
  1.000020496449 &\text{nine}.
 \end{cases}                                             \tag{5}
$$
The code computes lower bounds by integer power comparisons
at unit $10^{-12}$. Its 220 iterations only find proposed
weights. The final check of every inequality is independent of
convergence. Both factors written here are rounded down.
In particular the same inequalities with factor 1 hold at
some $\sigma'>\sigma$ by finiteness.

Give an edge conditional probability proportional to
$u_w^{-2\sigma'}h_j$. A path cylinder has probability bounded
by a constant times the product of the $u_w^{-2\sigma'}$.
For its concatenation $D$, starting at the true shape $s_0$,
the product of $d+s b$ along successive actual shapes $s$ is
$d_D+s_0 b_D$. This follows by multiplying the row $(s_0,1)$
by the word matrices. Hence the probability is
$O(d_D^{-2\sigma'})$. The diameter of the corresponding
**original** fraction cylinder is comparable to $d_D^{-2}$
since $0\le c_D\le d_D$ and the terminal graph states have
positive minimum hull width. Projection along the synchronized
diagonal is bi-Lipschitz on the initial hull, since the two
partials have the same strict sign and $Z_B$ has derivative
bounded away from zero.

For completeness stop when $d_D^{-2}$ first drops below
$\epsilon$. At each crossing it stays above $c\epsilon$ for a
uniform $c>0$ by bounded word lengths. The stopping cylinders
are prefix-incomparable and have disjoint hulls, so only boundedly
many can meet any interval of length $\epsilon$. Summing the
probability bounds gives $O(\epsilon^{\sigma'})$. The mass
distribution principle proves Hausdorff dimension at least
$\sigma'>\sigma$. The constant $\sigma'$ can be chosen uniformly
over all starts and functions in the specified graph, though
the constants in the mass bound need not be uniform.
