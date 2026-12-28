# What can occur far out on a pair of arms at 4.1?

28 December 2026 UTC, from `be53b18eb255ee241a67d224c03e7155cdbfca2d`.
Proposed exact results for review. They apply a two-stream constraint to
the [marked equality problem](../2026-12-20-fiber/README.md).

Write $\lambda(x)$ for the ordinary Lagrange value of an irrational
number, and put
$$
 \Lambda_N(x)=\max(\lambda(x),\lambda(Nx)),\qquad
 E_N(t)=\{x:\Lambda_N(x)\le t\},\qquad d_N(t)=\dim_H E_N(t).
$$
Denote the finite values of $\Lambda_N$ by $\mathcal L_N$.
There is also a [two-sided version](graph.md) $\mathcal M_N$.
The subscript here is the absolute determinant of a primitive matrix
relating the two streams. In particular it does **not** bound the digits.

## The gap

Use $\langle u,v\rangle=[0;u,\overline v]$. Define
$$
\begin{aligned}
 A&=3+\langle2122111121331333,121333\rangle
       +\langle1212312,113221113222\rangle,\\
 W&=\tfrac{362}{97}+\langle21213311213212,133312\rangle,\\
 B&=W+\frac{100}{97^2 W}
   =\frac{869506342211268824400-5784469863260\sqrt{2}}
          {212061712578346559831}.
\end{aligned}
$$
Then
$$
 \boxed{\quad [A,B]\cap\mathcal M_{100}
          =[A,B]\cap\mathcal L_{100}=\{A,B\}.\quad}
$$
In particular the component of the complement containing $4.1$ has
endpoints $4.099065623213021123332497\ldots$ and
$4.1002514006839046956835374438\ldots$.
One can replace $100x$ by $x+1/10$ or $11/10-x$ in the statement
about $\mathcal L_{100}$. Only the unmarked values are invariant
under this replacement. The sets of $x$ change by a unimodular map.

## Exact set and dimension

Let $D$ denote the fractional arms of two-sided words with
height $4.1$ at the origin and all heights at most $4.1$.
Write $\delta=\dim_H D$. The [previous bounds](../../theory/verified/sharp-pressure-410.md)
give $0.24449384479379<\delta<0.24449384479380$. For a set $S$ of
irrationals write $[S]$ for its saturation by integral fractional
linear maps of determinant $\pm1$. For every $A\le t<B$,
$$
 \begin{aligned}
 E_{100}(t)&=E_{100}(A),\\
 [E_{100}(t)]&=[D]\ \sqcup\ [\{[0;\overline{111323}]\}].
 \end{aligned}
$$
The second term in this disjoint union is a single countable
equivalence class. Each of the two arms of **every** exact solution at $4.1$
has Lagrange value at most $A$. This is sharp, even simultaneously
for both arms.

The constant interval of the dimension function is closed. For small
$r>0$ we obtain
$$
 \boxed{\quad
 d_{100}(A-r)<d_{100}(A)=d_{100}(B)<d_{100}(B+r),\qquad
 \delta-d_{100}(A-r)\asymp r^{2\delta}
       \asymp d_{100}(B+r)-\delta .\quad}
$$
Here $d_{100}(t)=\delta$ on $[A,B]$. In contrast to the set statement,
the dimension statement includes $B$. The endpoint estimates are
analytical deductions from the certified graph, with no numerical
claim about the implied constants.

## Proof and checks

1. [Balance arbitrary cuts and enumerate all possible matrices](graph.md).
2. [Maximize in the smaller graph and prove the two-site inequality in the larger one](gap.md).
3. [Realize the endpoints and identify the arms up to finite prefixes](attainment.md).
4. [Control the weighted path sums and the loss at the lower end](loss.md).
5. [Count the additional words at the upper end, allowing overlap](gain.md).
6. [Reproduction, experimental record and limitations](experiments.md).

The old $4.1$ problem specifies the center and constrains both full
arms, including the junction. Here we can remove the center and
classify **all** possible paired tails up to finite changes of prefix.
The calculation isolates which changes in the tail language are
possible when varying a ceiling near $4.1$. The ordinary spectra
already contain $4.1$. Neither the gap nor the dimension plateau
above excludes any value from either ordinary spectrum, and the
interiority of $4.1$ remains open.
