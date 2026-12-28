# Matching the bad scales for ternary continued fractions

In [the tree rule](README.md) even $k=1.02$ is impossible for
$$
 A=\phi(E),\qquad B=\psi(K),
$$
where $E$ is any Cantor subset of $C=C(3)$, $K$ is a Cantor set
given by infinite words read on a finite labelled graph over
$1,2,3$ from specified starts, and $\phi,\psi$ are arbitrary $C^1$
diffeomorphisms on neighborhoods of the hulls (increasing or
decreasing). Thus one cannot evade the
[ordinary thickness obstruction](../2026-12-23-ternary-thickness/)
by varying the order of the cuts from branch to branch, provided
one coordinate retains a graph presentation. This does not require
a particular forbidden list.

A portion below is a nonempty proper closed subset. Separation
means distance to all the remaining points of the same set.

## Arbitrary side

For every sufficiently small $s>0$ there is a portion of $A$
of diameter $<0.91 t$ and separation $\ge t$ for some
$$
                         0.01s\le t\le s.                    \tag{2}
$$

Use $F_d(x)=1/(d+x)$, $F_u$ in digit order from left to right
(outermost first), and $P_r(x)=x/(1+rx)$. For the matrix of $F_u$
with bottom row $(c_u,q_u)$ write $\ell_u=q_u^{-2}$,
$r_u=c_u/q_u\in[0,1]$. Then
$$
 F_u(x)=F_u(0)+(-1)^{|u|}\ell_u P_{r_u}(x).
$$
The hull of $C$ has endpoints $(\sqrt{21}-3)/6,(\sqrt{21}-3)/2$
from the alternating periods $31,13$, and lies in $(.263,.792)$.
First-digit hulls lie in $[a_j,b_j]=[1/(j+.792),1/(j+.263)]$.

Take any piece $D$ of $A[s]$, after $s$ becomes small enough for
a nontrivial partition. If its width is below $.90s$, take
$t=s$. Otherwise strip the longest common prefix of its original
addresses. With the largest two occupied digits $i>j$,
the portion in digit $i$ is extreme, possibly after reversal.
Before $\phi$, its diameter divided by the inter-portion gap is at
most
$$
 \frac{b_i-a_i}{a_j-b_i}\frac{1+r_u a_j}{1+r_u a_i}
 \ \le\ \frac{b_i-a_i}{a_j-b_i}\frac{1+a_j}{1+a_i}
 \ \le\ \frac{83582}{94043}<.89.
$$
Also $a_j-b_i>.05$, $P_r'\ge1/4$ on $[0,1]$ and the undistorted
full width in the $P_r$ coordinate is at most $.529$. Hence the
gap has length at least $.05/(4\cdot.529)$ times the width of
$D$ before $\phi$. The ratios of maximum to minimum absolute
derivative of $\phi$ on the original hulls of the pieces are
$\le1.01$ for all sufficiently small $s$, by uniform shrinking.
The inter-portion gap $t$ in the final coordinate is therefore
$<s$ (internal to $D$), $>.01s$, and the extreme portion has width
$<.91t$. Points outside $D$ are at distance at least $s$.
This proves (2).

## Two incommensurable return scales

Make the graph deterministic by taking reachable sets of possible
vertices after each word and trimming to infinite continuations.
This preserves the infinite words by finite branching. Reach a
terminal strongly connected component. A terminal deterministic
cycle would give an isolated point, so some vertex $i$ in it has
two different first digits on return paths. Square each word so
that the two matrices $U,V$ are strictly positive integral matrices
of determinant one. Their positive fixed points have different
first digits, so the matrices do not share a positive eigenline.
They cannot share the other eigenline either, since the two
fixed points of each matrix are quadratic conjugates. Indeed
$T^2-4$ is nonsquare for integral trace $T\ge3$, and neither
eigenline is rational.

There are two even returns $a,b$ at $i$ with
$\log\rho_a/\log\rho_b$ irrational, where $\rho$ is the larger
eigenvalue. To see this, let $\lambda=\rho_U$ and suppose every
$\mu_n=\rho_{U^n V}$ has logarithm commensurable with
$\log\lambda$. All $\mu_n$ then lie in $\mathbb Q(\lambda)$,
because positive powers of these norm-one units are irrational
(the conjugate is their reciprocal). In a basis diagonalizing
$U$, the diagonal entries $u,v$ of $V$ give
$$
 \mu_n+\mu_n^{-1}=u\lambda^n+v\lambda^{-n},\qquad
 \mu_n\lambda^{-n}\longrightarrow u>0.
$$
Positivity of $u$ follows by applying the positive left and right
Perron vectors of $U$ to $V$. The convergent sequence on the left
in the limit statement consists of norm-one algebraic integer
units of the same real quadratic field. Its traces with the
reciprocals are bounded integers, so the sequence is eventually
constant. Comparison in the displayed formula gives $v=u^{-1}$.
Since $\det V=1$, one off-diagonal entry vanishes, contradicting
the absence of a common eigenline. We may thus use $U$ and some
$U^n V$.

## Finite graph side

For **every** sufficiently small $t>0$, $B$ has a portion of
diameter $<.96t$ and separation $>1.02t$.

Let $p$ reach $i$, let $K_i$ be the set of tails read from $i$,
and use $u=p a^n b^m$. Standard rank-one limits here follow
directly by writing each return matrix as its two eigenprojections
times its eigenvalues. In particular, as $\min(n,m)\to\infty$,
$$
 \ell_u=(c+o(1))\rho_a^{-2n}\rho_b^{-2m},\qquad
 r_u\longrightarrow r_*,\qquad
 F_u(x)\longrightarrow F_p([0;\overline a]),
$$
where $c>0$, $0\le r_*\le1$, and the last limit is uniform on
$[0,1]$. The leading matrix is the product of the prefix matrix
and the two positive Perron projections, with positive bottom-right
entry. Put $L=|\psi'(F_p([0;\overline a]))|$. After translation
and possible reflection, the $u$ cylinder divided by $L\ell_u$
is a uniformly vanishing perturbation of $P_{r_*}(K_i)$, point
by point with matching tails. The cylinder is complete by
determinism. Any point outside it diverges after a shorter common
prefix $v$, with $\ell_v\ge\ell_u$. Hence separation from outside
in these normalized coordinates is at least
$$
                  c_0=\frac{.05\,\min|\psi'|}{4L}>0.
$$

$K_i$ is a Cantor set by branching and strong connectivity, or
by identifying it with a clopen cylinder in the original set.
Apply (2) once to $P_{r_*}(K_i)$ with a sufficiently small scale.
Fix the resulting portion with separation $\ge h$ and diameter
$<.91h$, where $0<h<c_0/2$. Its images have diameter
$<.92 h L\ell_u$ and separation $>.99 h L\ell_u$ for all large
$n,m$, including separation from outside.

For every sufficiently small $t$ one can choose such $n,m$ with
$$
                    .96 < t/(hL\ell_u)<.97 .
$$
Indeed first demand a strictly smaller open window inside these
bounds for the leading asymptotic. Modulo $2\log\rho_b$, a
finite block of the multiples of $2\log\rho_a$ starting past
any chosen lower bound is dense to within half that log window,
by irrational rotation. Select one of these $n$ and adjust $m$
by whole periods. As $t$ decreases the required $m$ is uniformly
large. The lower bound on both exponents absorbs the asymptotic
error. Finally $.92/.96<.96$ and $.99/.97>1.02$, proving the
assertion.

Choosing $s$ small enough in (2) gives simultaneous bad portions.
The scale test with $1.02\cdot .96<1$ proves the claimed
impossibility. $\square$
