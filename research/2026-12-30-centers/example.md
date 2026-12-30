# An entire displacement component in the two graphs

Use [the rational displacement](../2026-12-30-unique/experiments.md#a-displacement-and-a-short-example-of-the-criterion)
$$
                  10^{12}z=(57167026842,120140811393,-27825822099).
$$
For each graph the [component check](component.py) gives the
following six facets in the [trace chart](centers.md).
With $+$ use the minimum of the first cylinder and the maximum
of the second, and with $-$ take the other extremes.

|index|first word|second word|sign of $D_z$ inside|
|---:|---|---|---|
|0|`3111213`|`23111211`|$+$|
|1|`3111213`|`23111212`|$-$|
|2|`22133`|`1111323`|$-$|
|3|`22132`|`1111322`|$+$|
|4|`113231`|`1321121`|$-$|
|5|`1132322`|`13211213`|$+$|

The endpoint pairs depend on the graph. [The output](component.json)
specifies each endpoint by the finite prefix followed after a
colon by the period to repeat. The common incidence pattern
is that of a cube. Each of the eight vertices is obtained by
choosing one index from each pair $(0,1),(2,3),(4,5)$.
All other contact inequalities are strict at these vertices.

## Verification of the polytope

1. At the rational matrix, split the larger cylinder of a pair
   until the signs are strict on the product hull. For each
   extreme use the [greedy words](../2026-12-30-unique/anchors.py)
   and the positive fixed point
   $(a-d+\sqrt{(a+d)^2-4})/(2c)$ for the period matrix
   $\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)$.
   The choice of which arm to split does not enter correctness.
   There are 135 nodes and 86 leaves in each case.
2. First keep just the six inequalities in the table. Write
   $A$ and $B$ for the matrices with rows $(x+y,1,-xy)$ for
   positive and negative sides respectively (no sign in the row).
   Verify $B^\top r=A^\top\mathbf1$ with $r>0$ and $B$ invertible.
   A recession direction $d$ would satisfy $Ad\ge0$ and $Bd\le0$.
   The displayed equality gives $Bd=0$, thus $d=0$. The six
   closed half spaces therefore give a bounded polyhedron.
3. Test all 20 triples by Cramer's rule. The 12 infeasible
   triples each strictly fail some other inequality. At every
   feasible vertex verify norm below $1/2$ and all remaining
   inequalities strictly, including those from the other
   80 leaves. Their minimum signed margin exceeds $10^{-6}$
   on both graphs. The three defining equalities hold
   algebraically by construction. All six planes are actual
   facets (one can locally release one or two of the three
   independent constraints at each vertex). Convexity and
   the description by vertices give exactly the closure of
   the component by (1).
4. At vertex $(0,3,5)$ all three active signs are positive.
   For this point $z_*=(t_*,u_*,v_*)$ solve
   $$
             A^\top b=(2t_*,u_*,v_*)^\top .
   $$
   All coefficients are positive. Thus for any other $z$ in
   the closed polytope, the linear part in the expansion of
   $\|z\|^2$ about $z_*$ is nonnegative and the quadratic
   part is positive. This proves nearestness even on faces
   and edges. By [descent](descent.md), the infimum $R$
   over **all** displacements is strictly less than this norm.
5. The [alternating center formula](centers.md#computing-the-candidate)
   applied to indices $(1,3,4,5)$ gives a positive separation
   $e$. Every other leaf satisfies the prescribed inequality
   with separation strictly larger than $e$. This proves the
   claimed global optimum of $E$ **within the component**.

|graph|nearest norm|center norm|largest separation|
|---|---:|---:|---:|
|cp35|.147457942017199988|.147459117967461609|.000000333848192897681|
|nine|.147456916946328512|.147459045189796137|.000000649348427856622|

These decimals are truncated. [The recorded numbers](component.json)
give floors at unit $10^{-42}$ except for `other_lower`, which
is a lower bound at that unit. Arithmetic in [boxes.py](boxes.py)
uses outward integer enclosures with denominator $10^{80}$.
Every division tests the denominator against zero. Square roots
are bounded by an integer square root and its successor. All
orders in the checks are strict. In particular the four exact
active equalities for the center use cross ratio invariance and
the linear equations, never a small floating residual.

[The control](controls.py) takes the **rounded** rational
coordinates of each center and independently bounds the
separation there. It starts each tail with $[1/4,4/5]$ and
maintains the product with least lower bound in a priority
queue, splitting one arm at a time. A product upper bound on
the absolute error is also a global upper bound on the
minimum, since both cylinders are nonempty. The queue test
finishes at absolute error $10^{-39}$ and the result agrees
within $2\cdot10^{-39}$ with the recorded separation.
It uses neither the greedy endpoint evaluation nor the six
candidate faces. The certificate of optimality is the
preceding alternation argument.
