# Arithmetic of gap endpoints and exact approximation

28 December 2026 JST. Analytical work on the source tree at
`6f531dba6ef7577d24775e6935ca51407aa070ed`, with the upstream pin
`3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` unchanged.
No numerical premise, search bound or claim of literature priority.

Write $h_i$ for the Perron height of a bilateral word and $H=\sup_i h_i$.
By a left endpoint for $S=L$ or $M$ we mean $a\in S$ with
$(a,a+\delta)\cap S=\varnothing$ for some $\delta>0$.
A centered maximum satisfies $h_0=H$.

## Results

* At a left endpoint $a$ of $M$, every centered maximizing word is
  periodic if $a$ is irrational and $a^2$ is rational. If the condition
  fails, none of these words is periodic. At a left endpoint of $L$,
  the same dichotomy holds for the centered limits along occurrences
  approaching the limsup in any expansion of Lagrange constant $a$.
  These assertions use different witness classes.
* Each such endpoint has degree $1,2$ or $4$. Its normalized field
  trace is nonnegative, and vanishes exactly in the periodic case.
  In the other case each conjugate is strictly greater than $-a$,
  and at most one conjugate can be nonpositive.
* A Lagrange gap left endpoint $a$ is **admissible** if and only if
  $a\notin\mathbb Q$ and $a^2\in\mathbb Q$. In particular, every
  irrational $\sqrt r\in L$ with $r$ rational is admissible, whether
  or not it is an endpoint. The latter statement does not assert
  that all those values come from periodic words.
* At any such left endpoint of $L$, for every nonquadratic irrational
  $\alpha$ of Lagrange constant $a$ the deficit obeys
  $$
    q^2\left(a-\frac{1}{q\lVert q\alpha\rVert}\right)
    \longrightarrow +\infty .
  $$
  At a right accumulation point $a$ of $L$ any prescribed positive
  excess tending to zero is exceeded infinitely often by continuum
  many different irrationals of constant $a$. See the
  [proof and exact alternatives](approximation.md).
* If a rational Markov maximum is attained at two positions, their
  distance is odd. For such a maximum at a left endpoint of $M$ both
  asymptotic cycles are constrained by the gap. For a transitive
  presentation at a left endpoint of $L$, two equal rational maxima
  are impossible. See [ties and parity](ties.md).

[Gayfulin, Theorems II′, 1 and 2](https://arxiv.org/pdf/1704.08060#page=3)
relate the problem to eventual periodicity and give the criterion
in terms of the existence of a quadratic irrational with the given
constant. See also [Gayfulin and Pitcyn, Theorem 1](https://arxiv.org/pdf/2601.10051#page=2).
We give an argument using finite graphs and algebraic conjugation,
including the quantitative one-sided conclusion. The basic tools from
continued fractions used below are the convergent formula for the
approximation coefficient, Legendre's criterion, the quadratic
irrationality criterion and Perron's formulas for the spectra.

## 1. A comparison for a single quadratic arm

Suppose that at a marked position of any word of finite height $H$ we
have
$$
 h_0=d+x+y,\qquad
 x=[0;u_{-1},u_{-2},\ldots],\qquad
 y=[0;u_1,u_2,\ldots].
$$
Suppose for now that only $x$ is known to be quadratic. Denote its
other real root by $x'$. We claim
$$
 D_x=x-x'\le H.
$$

If $x'\ge-1$, then $D_x\le 1+x<d+x+y$. Otherwise
$1/x>1$ has conjugate $1/x'\in(-1,0)$, so $1/x$ is purely periodic by
the reduced-irrational criterion. The left-infinite arm already agrees
with a purely periodic word up to the cut. At this phase its periodic
extension has complete quotient $-x'$ in the other direction.
Indeed, for a period $p_1\ldots p_m$ of $1/x$, the positive fixed
point of the product of the digit matrices
$\left(\begin{smallmatrix}p_i&1\\1&0\end{smallmatrix}\right)$ is
$1/x$. The positive fixed point for the reversed product, its
transpose, is the negative reciprocal of $1/x'$. This follows
either from the two quadratic equations or by orthogonality of the
respective eigenvectors. Thus the height of the periodic comparison
at this cut is $-x'+x$. Translates of the original word far along
that arm converge at this phase to the comparison word. In fact
$D_x$ is at most the limsup in that direction.

Now suppose $h_0=H=t$. Equality $D_x=t$ gives $-x'=d+y$. Uniqueness
of the infinite CF expansion shows that the other half of the word
also agrees with the periodic extension at the cut. Conversely a
bilateral periodic word gives $D_x=t$ at this position. The same
comparison works for the other arm.

## 2. Trace, degree and periodicity

Let both arms be quadratic and $h_0=H=t$. Work in the compositum
$K=\mathbb Q(x,y)$. Each embedding can replace $x$ and $y$ only by
their respective two roots. The normalized trace of $t$ from
$\mathbb Q(t)$ is the same as its average over the embeddings of $K$,
namely
$$
 \overline t=t-\frac{D_x+D_y}{2}\ge0.
$$
Equality holds exactly for a periodic word by Section 1.
If the two quadratic fields agree, conjugation sends $t$ to
$t-D_x-D_y$. If they differ, all four choices occur and give
distinct numbers, since the difference between the two roots of
one quadratic irrational is an irrational in its own field and
the two fields intersect in
$\mathbb Q$. The extra single-flip values are $t-D_x$ and $t-D_y$,
both strictly positive in the nonperiodic case. The double flip is
then strictly greater than $-t$.

For a periodic word the two complete endpoints of the period matrix
at the cut are conjugates $d+y$ and $-x$. Their difference is an
irrational with rational square. Conversely an irrational with
rational square has trace zero. This proves the asserted equivalence.
A rational $t$ has positive normalized trace $t$. Testing $t^2$
alone without testing irrationality would not suffice.

The comparison also shows that a height $t$ achieved with both
directional limsups at most $b<t$ satisfies
$$
 \overline t\ \ge\ t-\max(b,1+\max(x,y)).
$$
In particular $\overline t\ge t-b$ when $b\ge2$. If $t$ is the
right endpoint of a gap $(a,t)$ of $M$ and $t\notin L$, both
directional limsups are in $L$ and at most $a$. A centered word
exists by taking a limit of translates. For any such word there
are only finitely many positions in the clopen marked set used in
the [finite-marker theorem](../../theory/verified/right-end-finite-markers.md),
since marked heights exceed $a$ by a fixed positive amount.
That theorem supplies eventual periodicity, so Section 2 applies
and $\overline t\ge t-a$ for $a\ge2$.

## 3. Which endpoint words have quadratic arms?

For $M$ the [endpoint argument](../../theory/verified/gap-endpoint-fibers.md)
gives an SFT, the subshift of finite type $X_a=\{H\le a\}$.
Here is a common construction covering $L$ as well. Fix
$0<3\epsilon<\delta$ and a finite alphabet containing all digits
at most $a+2\epsilon$. All expansions considered for $L$ eventually
use this alphabet. Take windows $[-k,k]$ so long that the height
oscillation for any two completions of the same window by positive
digits is less than $\epsilon$. This follows from uniform contraction
of finite CF cylinders, even for terminating pasts. Form an overlap
graph with a directed edge for each such window whose infimum over
completions is at most $a+\epsilon$. The vertices are the overlapping
words of length $2k$. Use the middle digit of each edge as label.

For $M$ all bilateral paths have height at most $a+2\epsilon$ and
hence at most $a$ by the gap. All words with height at most $a$ occur.
For $L$ keep individual strongly connected components supporting
cycles. Every periodic path in any one component has maximum at
most $a$, since its maximum belongs to $L$. Every finite path
in the component can be closed there. Thus all bilateral paths
in each such component have height at most $a$, by continuity.
An expansion of constant $a$ eventually follows this graph
and eventually stays in one component. Every shifted limit along
a subsequence approaching the limsup belongs to that component
and has centered height $a$. For $L$ we make no assertion about
arbitrary paths between different components.

In the appropriate graph, fix a centered edge of a bilateral path
with marked height $a$. Both outward tails must be maximal among
the continuations of this edge, since the two choices are independent.
These maxima exist by compactness, and both digit tails are eventually
periodic. To see it, discard continuations with no infinite extension
and optimize by alternating lexicographic order. The set of current
vertices and the parity of the next choice update deterministically
and have only finitely many possibilities. This also works with
the reversed graph. It proves the required quadraticity and finiteness
of the centered words. Sections 1–2 now give the endpoint statements.

## 4. Limits of the conclusion for Berstein's conjecture

The [separate gap-width certificate](../2026-12-28-mesh/README.md)
allows only very short gaps in the target interval. The arithmetic
restrictions here do not bound the periods or the preperiods from
above uniformly in the gap width. A prospective nonperiodic left
endpoint can still have positive trace. Excluding all of these
and any surviving periodic endpoints inside the uncovered part of
the target is open.

## 5. Sharp rate spectrum and examples

The [dimension formula](rates.md) quantifies the left-endpoint
dichotomy. Let $D$ denote the Hausdorff dimension of the set of
irrationals of Lagrange constant $a$ in $(0,1)$.
For a nonisolated left endpoint, nonquadratic generators with
deficit exponent $\beta\in[0,2]$ have Hausdorff dimension
$D(2-\beta)/(2+\beta)$ and packing dimension $D$.
In particular the isolated case is exactly $D=0$ at a left endpoint.
The exponent concerns the coefficient $1/(q\lVert q\alpha\rVert)$,
not the unscaled rational approximation error.

The [arithmetic examples](examples.md) apply the criterion to
15 previously verified left endpoints. Only the rank-one gap of
width $0.0002262298\ldots$ has admissible left endpoint among them.
