
# Strict realizations with the secondary ceiling lowered

Write $A=A_q$, and $d(t)$ for the dimension of the one-sided
projection of the shift of height $\le t$. Put
$$
 E_t(u)=\{(x,y):3+x+y=t,\quad \sup_{i\ne0}h_i\le A-u\},
$$
using ternary digits, so $E_q(u)=E(u)$. Fix $\nu>0$.
For all sufficiently small $R>0$ put $t=q\pm Rz$, $1\le z\le2$.
There exist $s<1$ and $a,\xi,c>0$ such that, outside a set of
$z$ covered by intervals with sum of $s$-powers $O(R^\xi)$,
**simultaneously** for both signs and
$$
                    R^{a/2}\le u\le c,
$$
we have
$$
           t\in L_3\cap M_3\cap S,\qquad
           d_{\rm H}(E_t(u),\Gamma)\asymp u^2.               \tag{10}
$$
Here $S$ is the support of variation of $d$. Every ball about
$p\in\Gamma$ of radius $C u^2$ contains a subset of $E_t(u)$
with Hausdorff dimension greater than $2d(A)-1-\nu$.
The corresponding lower bound on the directed distance **from**
$\Gamma$ uses no exception, by the local reverse estimate in
[the proof of (3)](collar.md). Distance to an empty set is infinite.

We also show that the upper bound is usually much better at a
typical $p$, giving versions of [(4)–(6)](distribution.md).
The proof uses a modification of the
[displacement construction](../2026-12-29-tangencies/pasts.md).
The main issue is that an unrestricted return can use competing
sites approaching $A$ arbitrarily closely. We need a return which
still allows fine tuning and which leaves a uniform margin at
**all** the new sites.

## At one scale

Fix $p\in\Gamma$ and stop its two arms at scale $D$ as in
[the proof of (1)](collar.md), with $0<D\ll1$ and $R/D$ small.
Go by a bounded path to the
[prescribed vertex](../2026-12-29-tangencies/pasts.md#a-prescribed-recurrent-vertex)
$v$ (246 or 313). Write stream 1 first. Go around the periodic
cycle at $v$ enough times to add at least 100 binary digits
to both streams, ending back at $v$. We can also require even
output length on the first stream. Fix these two cuts with words
$L,L'$ of scales comparable to $D$. They are prefixes of a
marked pair. If we instead appended the completion strings
$x,y$ at this stage, they would give
$$
      [Lx]M=C[L'y],\qquad
      M=\begin{pmatrix}-7&8\\9&4\end{pmatrix},\qquad
      C=\begin{pmatrix}-10&10(q-3)\\0&10\end{pmatrix}.        \tag{11}
$$
As before brackets denote continued-fraction matrices.

After the cuts we require the following.

1. There is a one-vertex branching system with a fixed finite set
   of prefix-free first-arm digit blocks of even length. Each
   block has an associated second-arm block. Arbitrary sequences
   $W,W'$ of these pairs, followed by a fixed completion, give
   prefixes $X,Y$ with $[X]M=C[Y]$. Both inputs for the secant
   estimate below lie in a common outgoing interval.
2. Append $P^m,Q^m$ to $X,Y$, with $P=$ `12221` and
   $Q=$ `21122`. Use [the periodic exit](../2026-12-29-tangencies/period.md),
   namely `3` and `21`, then $3^{3m}$ and a fixed common pad
   of 2s on both arms. Afterwards use independent paths in a
   finite block set $K$ of dimension greater than $1/2$.
   For $m$ sufficiently large every site **after the cuts**
   must have height below $A-c_*$ for some fixed $c_*>0$.
   The same should hold upon exiting the paths to constant 2s.

Here are two ways of arranging this.

* For a direct binary construction, include the completion $x,y$
  in $L,L'$ before the extra blocks (there is then no terminal
  completion). Besides $[P]M=M[Q]$ we have
  $[2211221]M=M[1122122]$. See [the integer check](cycles.py).
  Use all four ordered pairs of these generators as blocks.
  They have even lengths and are prefix-free on either side.
  Thus (11) persists. Up to the explicit periodic exit all
  these new digits are binary.
* One can ensure a first-arm block dimension
  $\delta_0>\delta-\nu'$ for any fixed small $\nu'>0$.
  Use [the primitive deterministic graph](../2026-12-29-tangencies/pasts.md#reading-one-stream)
  at the singleton of $v$. Each length-$n$ first-arm loop
  lifts to a paired return to $v$. Take all these loops at one
  large even $n$, **preceded on each block** by a fixed even
  periodic return at $v$ adding at least 100 binary digits on
  each arm. End the concatenation with $x,y$. The matrix equation
  follows from returning to $v$. The sum of $\ell_w^{\delta-\nu'}$
  over these first-arm blocks tends to infinity: at exponent
  $\delta$ the sum over length-$n$ loops is bounded below by
  primitivity and the [pressure argument](../2026-12-29-diagonal/operator.md#graphs-and-measures).
  The added fixed return costs a fixed factor. Thus the sum of
  the $(\delta-\nu')$ powers of the minimum derivative is greater
  than 1 for $n$ large, giving the claimed dimension by the
  same pressure argument. The label consisting of the periodic
  return and a further $n$ digits need not be available for
  an arbitrary even $n$. Choose $n$ a multiple of twice the
  first-arm period length of the actual paired cycle at $v$.
  In particular the periodic outgoing interval at this block
  length is present.

For the second version, the paired path with periodic continuation
is an actual $q$-pair. At every special 3 after the cuts, its
inward tail sees a run of 100 binary digits after at most a
bounded number of steps. It therefore differs from the greedy
inward maximizer within bounded length. The other 3s already
have fixed slack. All such sites in $X,Y$ retain fixed slack
for any continuations after $P^m,Q^m$, by contraction as $m$
grows. This bound may depend on $n$, which is fixed first.
The estimate through the cuts for **both** versions uses (1)
of [the two-ended estimate](collar.md) directly.

In either version the new runs of 3s at the exit have height
below $4.05<A$ by the
[exit calculation](../2026-12-29-tangencies/period.md#guaranteeing-a-high-center).
Choose $K$ with Bernoulli exponent $D_0>d(A)-\nu/4$ and $D_0>1/2$
in the [finite block construction](../2026-12-28-slices/marked.md#uniform-finite-background-choices),
now applied at **$A$**. Both values of $A$ are in $(4.082,4.52173)$.
These are ternary words since a 4 with ternary neighbors
already gives height at least $4.5$ (even with digits through
4 one gets $4.4$). Take the pad long enough to have fixed slack
at every site in these paths, also with exits at block boundaries
to all 2s. This proves requirement 2. Every resulting height
is in $L_3\cap M_3\cap S$ by the same concatenation and
eventually constant approximations as in the exit calculation.

## Transfer of the height estimates

Use the [tuning calculation](../2026-12-29-tangencies/pasts.md#tuning-the-displacement)
with a one-state system as above of dimension $\delta_0>0$.
The functions $k_W$ and $B_L$ in that proof are unchanged.
In the version with no terminal completion remove $x$ from
the two inputs there. Take $b=3$ in the
[two-argument estimate](../2026-12-29-diagonal/operator.md#the-two-argument-operator).
For $m$ large the two inputs have the full first periodic block
in common, so they belong to one outgoing interval as required.
Choose $m$ by parity and $\epsilon=\Lambda^{-2m}\asymp(R/D)^\beta$
for sufficiently small fixed $\beta>0$. In either version this
gives, for each target $t_0$ of displacement in $[R,2R]$, a family of
$$
                    N\asymp \epsilon^2(D\epsilon/R)^{\delta_0}
$$
first-coordinate cylinders separated by $\gg R/\epsilon$.
Each has its associated second cylinder and a pair of maps $f,g$
on $K$ with opposite derivatives of magnitude comparable to
$h=R\epsilon$, and
$$
        \sup|3+f+g-t_0|+\sup|f'+g'|\ll l=R\epsilon^2.
$$
All constants are uniform over $p,D,R$. In the first version
$L,L'$ include $x,y$; this only changes the constants. The
sign choice is possible since all blocks have even length
on the first arm. The exact displacement and derivative
calculations use (11) and its periodic extensions, without
requiring the systems to have the same dimension as $\Gamma$.

Apply the [one-window and annulus estimates](../2026-12-29-tangencies/heights.md#one-witness-and-one-window)
to these pairs. The background block system has the hypotheses
there, and the proofs of the following two conclusions use $\delta$
only in the count of the families, so $\delta_0$ suffices.

* For **every** $t=q\pm Rz$ there is an actual output height
  within $O(R\epsilon^{2+\kappa})$ of $t$, for some $\kappa>0$.
  It has a witness within $O(D)$ of $p$ with all noncentral
  heights $\le A-c_1\sqrt D$, by the two parts of the construction.
* For some $\psi>0$ and $s<1$, outside an exceptional set of
  normalized parameters $z$ of interval $s$-cost
  $O((R/D)^\psi)$, both signs admit at least $N/2$ successful
  choices in a window covering each height. In each choice
  the height is attained by an actual family of arm pairs of
  Hausdorff dimension $>2d(A)-1-\nu$. Indeed the argument for
  [local dimension](../2026-12-29-tangencies/heights.md#local-dimension-inside-the-successful-contacts)
  applies with our $D_0$ and any
  $0<\zeta<\min(\nu/2,2D_0-1)$. It discards one set of Hausdorff
  dimension strictly below 1, which costs arbitrarily little
  after increasing $s$ toward 1. The noncentral bounds hold
  on the entire family. In particular **every** one of these
  pairs is within $O(D)$ of $p$, is covered through the cuts by
  (1), and has the fixed margin $c_*$ thereafter.

## All positions and scales together

For every dyadic $D$ between $R^{a_0}$ and some small fixed
constant, take a $D$-net of $\Gamma$ of size $O(D^{-\delta})$.
Use the last conclusion at all net points. The total exceptional
cost in $z$ is
$$
          O\left(\sum_D D^{-\delta}(R/D)^\psi\right)
                          =O(R^{(1-a_0)\psi-a_0\delta}).
$$
Fix $a_0<1$ so the exponent is positive. Every $p\in\Gamma$
can now use the same outputs as one of these net points at
each $D$. For $R^{a_0/2}\le u\le c$ choose $D$ between
$C_1u^2$ and $2C_1u^2$, with $C_1$ sufficiently large and
$c$ sufficiently small. This gives (10) and the dimension
claim, since
$$
     \sup_{p'\in E_t(u)}\operatorname{dist}(p',\Gamma)\ll R
$$
by [near-height proximity](../2026-12-29-tangencies/pasts.md).
In fact one can require $\gg R^{-\delta+\nu}$ separated
successful choices within $O(u^2)$ of every original point:
first take $\nu'$ and $\beta$ sufficiently small in the
second version, then $a_0$ sufficiently small.
For a dyadic sequence $R=2^{-n}$ the normalized parameters
exceptional infinitely often have Hausdorff dimension at most
$s$, by summing costs.

## Distribution at nearby heights

Fix such a nonexceptional parameter and write
$Z(p)=\operatorname{dist}(p,E_t(u))$. For $u$ as above, (4) and
(5) hold with $Z$ in place of $d_u$ on the range
$$
                        C_2 R^{a_0}\le r\le c_0u^2.          \tag{12}
$$
Here and below constants in those estimates may change.
For the upper tail and survival lower bound, take a dyadic
$D$ comparable to a sufficiently small constant times $r$,
so the successful outputs at a nearest net point are within
$r$ of $p$. If $Z(p)>r$, any such output must have a violating
site before the cuts, since $u<c_*$. By (1) it has
$cD/u\le L_i\le C u$. Thus it shares the digits through the
site with $p$ by the $O(D)$ distance and the first-digit gaps.
The change of height there is $O(D/L_i)=O(u)$. Hence the
[same events and survival induction](distribution.md#where-a-competitor-can-be-high)
give those bounds.

For the lower tail estimate in (4), use the same separated balls
as in (9). The local reverse bound excluded **all** ternary
pairs sufficiently close to each ball center, irrespective of
central height. For the upper bound in (5) the set $E_t(u)$
need not be in $\Gamma$. Write $N(V)=\{p\in\Gamma:Z(p)\le V\}$.
Use disjoint balls of radius $V/4$ centered at a maximal
$V$-separated subset of $N(V/2)$. They are in $N(V)$ and
their total mass is $\gg\mu(N(V/2))$. Applying (9) in each
one gives, with $\eta=u^{2\delta}$,
$$
 \mu(N(V))-\mu(N(V\exp(-C_3/\eta)))\ge c_3\mu(N(V/2)).
$$
Since the right side dominates $c_3\mu(N(V\exp(-C_3/\eta)))$,
iteration proves the estimate.

In particular, for any fixed $b>0$, we can use $a>0$ smaller
than $a_0 b/(b+\delta)$ in (10) and obtain uniformly
$$
           \int Z(p)^b\,d\mu(p)\asymp u^{2b+2\delta}.
$$
The unresolved scales below (12) contribute at most $O(R^{a_0 b})$.
The median bounds hold when $C_2 R^{a_0}\le\exp(-C_4/\eta)$
for sufficiently large $C_4$.

These claims about actual neighboring fibers retain an exceptional
set. A uniform intersection theorem near the identity for
the block system below $A$ would remove that exception by the
[same conditional argument](../2026-12-29-tangencies/heights.md#conditional-bound-throughout-a-neighborhood).
