# When a finite test certifies a true endpoint

Use the [circle criterion](../2026-12-28-forms/criterion.md).
Write $M[Q]$ for the set of $t>4$ admitting some $z\bmod1$ with
$$
 |F_{t,z}(p,q)|\ge1,\qquad F_{t,z}(p,q)=(p-qz)^2-(tq/2)^2,\qquad
                p\in\mathbb Z,\quad 1\le q\le Q .
$$
The intersection over $Q$ is the classical Markov spectrum $M$
above 4. For $t\in M$, the simultaneous solutions $z$ correspond
to bilateral words $w$ with $h_0=H=t$,
$$
 h_i=w_i+[0;w_{i+1},\ldots]+[0;w_{i-1},\ldots],\qquad H=\sup_i h_i.
$$
Call these words centered witnesses. A tie at $j\ne0$ means $h_j=t$.

## Finite one-sided gaps

Fix $t>4$ in $M$. The following two tests use **all** centered
witnesses, with no subshift or finite complexity restriction.

* There exist $Q$ and $e>0$ with $(t,t+e)\cap M[Q]=\varnothing$
  if and only if every centered witness is periodic.
* There exist $Q$ and $e>0$ with $(t-e,t)\cap M[Q]=\varnothing$
  if and only if every centered witness is periodic **and**
  has an odd tie.

In particular finite detection of a gap immediately below
a true point always implies finite detection of another gap
immediately above that point.

**Proof.** Put $a=w_0$, $x=[0;w_1,w_2,\ldots]$,
$y=[0;w_{-1},w_{-2},\ldots]$, so $a\ge3$, $t=a+x+y$,
$z=x-t/2\bmod 1$. Vary $x,y$ independently near these values,
keeping $a$ fixed. This is a local coordinate system for $(t,z)$.
Every active equality from a positive denominator comes from
a tie. Nonprimitive pairs are never active, and the nearest-root
estimate and the convergent criterion identify the indicated
convergent by [the proof of the circle criterion](../2026-12-28-forms/criterion.md#1-all-denominators).

For a tie on the right at $j>0$ write $p/q=[0;w_1,\ldots,w_{j-1}]$.
The corresponding constraint is
$$
      |F|=q^2|x-p/q|\,(a+y+p/q)\ge1.
$$
The sign of $x-p/q$ is $(-1)^{j-1}$. In a neighborhood of the
witness the exact condition on increments $X,Y$ becomes
$$
 \begin{array}{ll}
      X\le \rho Y & (j\ \text{even}),\\
      X\ge-\rho Y & (j\ \text{odd}),\\[2pt]
      \displaystyle\rho=\frac{|x-p/q|}{a+y+p/q+Y}\in(0,1/2).
 \end{array}                                                     \tag{1}
$$
Indeed both fractions lie in $[0,1]$ and $a\ge3$. For a left
tie exchange the variables, using the negative root and the
integer change of numerator from the circle criterion.

An even tie on **each** side implies $X,Y\le0$ by (1). This
forbids an increase and isolates the witness at that fixed $t$.
Odd ties on both sides force $X+Y\ge0$, strictly if either
increment is nonzero. A periodic word always has even ties
on both sides. One odd tie in a periodic word gives odd ties
on both sides by translation through even multiples of a period.
In the asserted sufficient cases every point of the compact set
of solutions $z$ at $t$ is isolated, hence there are finitely
many. Take neighborhoods as above and the maximum of the
finitely many required denominators. The remaining compact
part of the circle is covered by strict violations, so a finite
subcover works also in an interval about $t$. This proves the
two sufficiency statements.

For necessity, a nonperiodic word has at most one tie by the
[three-height theorem](../2026-12-25-height-multiplicity/README.md).
If it is on the left exchange the arms, so any tie is on the
right. To raise the height by $h>0$ take $(X,Y)=(0,h)$.
To lower it by $h$ use $(-h/2,-h/2)$ in the absence of odd ties
or $(h,-2h)$ in the presence of the single right odd tie.
These variations obey all active inequalities in (1). Decreasing
both arms also works for a periodic word without odd ties.
At each fixed $Q$ there are only finitely many other constraints
near equality, so all pass for $h$ small enough. This proves
necessity.

For a left endpoint $a>4$ of a gap in $M$ this gives the
following exact decision. The gap immediately to the right is
present at **some finite cutoff** starting at the same point $a$
if and only if
$$
                       a\notin\mathbb Q,\qquad a^2\in\mathbb Q .  \tag{2}
$$
This uses the [periodicity dichotomy](../2026-12-28-conjugates/README.md)
for left endpoints. The statement is local. The other endpoint
of the finite gap need not equal the true one.

## Uniform room for the other constraints

Suppose at a nonperiodic witness the heights other than the
central site and a possible tie are $\le t-\eta$ for some
$\eta>0$. There is $c>0$ independent of $Q$ such that
$$
                     [t-c/Q^2,t+c/Q^2]\subset M[Q].             \tag{3}
$$
Indeed for $|F|\le11/10$ the reduced pair comes from a
convergent and $|F|=t/h_j$ at the witness. Thus every constraint
other than the possible tie has slack bounded below by a
positive constant, also counting nonprimitive pairs. In a
fixed neighborhood only $|p|\le Cq$ need be considered, and
the change in $F$ is $O(q^2(|X|+|Y|))$. The variations for
necessity give (3). The same lower-side conclusion holds for a
periodic witness without odd ties by periodicity and (1).
For the latter statement the size of the neighborhood in (1)
is uniform in $j$ for the **direction** of the inequality.
Even ties have $x<p/q$ on the right, and decreasing $x$ only
increases that distance. The same holds on the left. Thus
no upper bound on the tie denominators is required here.
