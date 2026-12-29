# The least restrictive choice at a given ceiling

Use the [two lists](proof.md) and a target $b-\tau$ with
$0<\tau\le h(4)$. Among the flank conditions considered here
there is a **greatest surviving language** attaining this bound.
It is obtained from one or two words. This holds even when there
is no minimum length requirement or bound on the number of words.
No statement about arbitrary deleted words is needed.

## Necessary and sufficient pairs

On the grid $a\ge6,c\ge4$, mark the pairs
$$
                     f(a+1)+h(c+1)<\tau .                         \tag{4}
$$
Use only strict inequality, even at an algebraic target.
This is an upward closed set. Every marked cell must be excluded.
Indeed the limiting construction for $x_{a+1},y_{c+1}$ exceeds
the target with a positive margin. For long enough approximations
a guard that excludes it must be of the form $(u,v)$ with
$u\le a,v\le c$. No occurrence away from the selected peak can
exclude these approximations. Thus every valid family excludes
every occurrence specified by $(a,c)$.

Conversely, it suffices to prohibit the minimal marked pairs.
At an actual violation the inward and outward readings violate
the bound at edge $48\to57$, since every other edge is lower.
Let $a,c$ be the longest left and right matches, using the
index conventions of the proof. Shorter indices than 6 or 4
respectively cannot violate the bound. If both are finite then
the two failures imply $f(a+1)+h(c+1)<\tau$.
For an infinite match, take a sufficiently large finite index
using convergence and strict inequality. Thus some marked pair
would occur. Any further constraint on the guard length is
feasible exactly when all minimal marked pairs meet it.

## At most two minimal cells

Strictly decreasing values of $f$ from 7 and $h$ from 4 have
the following merged order, writing only the first index where
a repeated value is reached.

$$
\begin{split}
 h_4,h_5,h_6,f_7,h_7,h_8,h_{10},f_{10},
 h_{11},f_{13},h_{12},h_{13},h_{14},\\
 \left(f_{14+4j},h_{15+4j},f_{17+4j},h_{16+4j},
        h_{17+4j},h_{18+4j}\right)_{j\ge0}.
\end{split}
$$

Here subscripts denote evaluation. More strongly, each displayed
number exceeds the **sum** of the following first $f$ and following
first $h$. [merge.py](merge.py) checks these inequalities on the
first line by enclosure, and for every position of the subsequent
blocks by multiplying all three terms by $\Lambda^{2j}$ as in
[the uniform comparisons](proof.md#uniform-comparisons).
For the last entries the comparisons use the initial entries of
the next block with the same multiplier. The resulting ratio
of sum to leading term is below .983 in the first line and below
.91 in the rest. The repetitions omitted from the list are the
ones in the [tables](proof.md#the-two-lists).

Choose the first $i\ge7,j\ge5$ for which $f(i)<\tau$ and
$h(j)<\tau$ respectively. If $f(i)+h(j)<\tau$ the unique minimal
cell is $(i-1,j-1)$. Otherwise put
$$
 u=\min\{p>i:f(p)+h(j)<\tau\},\qquad
 v=\min\{q>j:f(i)+h(q)<\tau\}.
$$
The two minimal cells are $(u-1,j-1),(i-1,v-1)$.
To see this, suppose $f(i)>h(j)$. At the first strict drop of
$f$ after $i$, the sum with $h(j)$ is already less than
$f(i)<\tau$ by the merged order. Thus $u$ is exactly this first
strict drop. While still on the plateau one needs $q\ge v$.
For $h(j)>f(i)$ interchange the two coordinates. Equality
between the two lists is impossible.

For example, at $4.311552342750141$ the least restrictive pair
is $(6,7),(9,6)$. Compared with the two guards of length 24
in the [example](README.md), it permits two extra digits in the
second specification, while keeping the same upper bound.
If any additional guard is required to use at least 25 digits,
this target cannot be achieved in the specified family.

[select_guards.py](select_guards.py) implements the comparisons
exactly. The periods $1323,1113,1311$ have discriminants
$1440,165,165$ respectively. The [quadratic evaluator](../2026-12-28-grouped/grouped.py)
uses the positive fixed point and reads the prefix backwards in
the appropriate quadratic field. Compare
$q+r\sqrt{10}+s\sqrt{165}$ with zero by taking the sign of
$q+r\sqrt{10}$ first. For opposite signs compare squares in
$\mathbb Q(\sqrt{10})$. This also covers equality, without a
sign assumption about the conjugate of a continued fraction.
The JSON target is the triple of rational coefficients
$(q,r,s)$. The command accepts rational targets directly or
rational losses with `--drop`.

```sh
f=research/2026-12-29-prehistory
python3 -BS "$f/merge.py"
python3 -BS "$f/select_guards.py" 4.311552342750141
python3 -BS "$f/select_guards.py" --drop 0 1e-8 1e-10
```
