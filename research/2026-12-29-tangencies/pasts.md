# Returning after any long marked prefix

Retain the [matrix notation](period.md) and write
$\ell_w=d_w^{-2}$. For either $q$ put
$$
      \Gamma_q=\{(x,y):3+x+y=q,\ H=q\},
      \qquad \delta=\dim_H\Gamma_q ,
$$
where $H$ is the supremum of heights for the word with central
digit 3 and outward fractional tails $x,y$. We use the max norm.
Recall the following inputs for
[4.1](../../theory/verified/sharp-pressure-410.md) and
[4.3](../2026-12-28-rational-variation/fiber.md).

* $\Gamma_q$ is Ahlfors $\delta$-regular, with
  $0.24449384479379<\delta<0.24449384479380$ at $4.1$ and
  $0.316859440881258<\delta<0.316859440881259$ at $4.3$.
* If $|h_0-q|\le r$ and $H\le q+r$, for sufficiently small $r$
  the mark is a 3 and the pair is within $O(r)$ of $\Gamma_q$.
* At $q$ the [paired graph after the accepted entrances](../2026-12-28-double-430/mixed.md#recovering-the-arms-and-bounding-every-competitor)
  represents precisely $\Gamma_q$ and bounds every competing
  height by $A_q<q$. All paths continue in one strongly connected
  component.

## A prescribed recurrent vertex

The [check](contact.py) uses stream 1 as $X$ and stream 0 as $Y$.
At a paired state $i$ reached by $X,Y$ its residual matrix satisfies
$$
                      [Y]m_i=\pm C[X].                         \tag{1}
$$
Indeed the primitive normalization agrees at all entrances and
after each edge. Right multiplication by a digit on stream 1,
and left multiplication by its inverse on stream 0, preserve
primitivity. Both sides have determinant of absolute value 100.
It follows in particular that $\ell_X\asymp\ell_Y$, by taking
norms of bottom rows and using the finitely many invertible $m_i$.

We use a vertex $v$ with an infinite periodic continuation of
the form $x\overline{P},y\overline Q$ after the two current
prefixes. In this table $x,y$ are **finite strings**.

| $q$ | entrances | vertices and edges | $v$ | $x$ | $y$ |
|---|---|---|---|---|---|
| $41/10$ | 202 | 875 and 1,023 | 246 | `1` | `2` |
| $43/10$ | 38 | 4,794 and 6,040 | 313 | `2221` | `1122` |

For one entrance at $v$, the continuation is checked by a cycle
returning to that state after advancing both period counters by
the same positive number. The finite strings simply finish both
periods at one common period number. For **any** pair $\tilde X,
\tilde Y$ reaching $v$, the words $X=\tilde X x$, $Y=\tilde Y y$
give $[X]M=C[Y]$. In fact $m_v^{-1}[y]$ is proportional to $[x]M$
by the check. Use (1) and $C^2=100\,\mathrm{Id}$, then compare
determinants and positive bottom right entries. The completed
prefixes need not occur simultaneously as a cut by the reading
rule. They are prefixes of an actual infinite continuation.

For $0<D\le1$, given any $z_0\in\Gamma_q$, follow its coding from
an entrance to the first stage with $\ell_X\le D$, starting the
test at the entrance. Append a bounded path to $v$, possible by
strong connectivity. Call the resulting words $L,L'$. Both scales
are comparable to $D$ by (1), bounded one-digit scale ratios and
finiteness of the entrances and connecting paths. Consequently
**any** extensions of the two words, including independent tails,
remain within $O(D)$ of $z_0$.

## Reading one stream

At $v$ start with the singleton subset $\{v\}$ and read all
possible finite runs on stream 0 followed by one edge on stream 1.
The maximum same-stream runs are 2 for $4.1$ and 3 for $4.3$.
Take the union of possible destinations for each stream 1 digit.
The resulting deterministic graphs have respectively 441 vertices
and 593 edges, and 2,335 vertices and 3,660 edges. The largest
subset size is two. Each graph is strongly connected and has
period one by the path length gcd check. Every loop at the initial
singleton lifts to a paired path from $v$ to $v$. An infinite path
also lifts, by finite branching and the run bound.

The dimension at the initial singleton is $\delta$. Indeed it
is at most $\delta$ since prepending the exhibited entrance
puts that fraction in the projection of $\Gamma_q$. Conversely
each entrance destination can be reached from $v$ by a fixed
paired path. Prepending it to all continuations of that entrance
embeds their projection into the singleton language. Use the
bi-Lipschitz prefix maps, finitely many entrances and the
isometric projection of the graph $Y=q-3-X$ in the max norm.

Group edges into pairs so all return words considered below
have even length. This preserves primitivity and the full
one-sided sets. Outgoing labels are prefix-free, and there
is branching. The [secant renewal estimate (2)](../2026-12-29-diagonal/operator.md#the-two-argument-operator)
therefore applies to this graph. Both arguments we use at
the singleton start with the first two digits of $xP$, an
outgoing label by the check.

## Tuning the displacement

Fix $0<R<D$ with $R/D$ sufficiently small, and let
$R\le |t_0-q|\le 2R$. We claim there are
$$
                     \asymp\epsilon^2(D\epsilon/R)^\delta         \tag{2}
$$
choices of $X,Y$ to use in [the contact construction](period.md),
with the following simultaneous properties.

* $X,Y$ extend the specified $L,L'$, satisfy the required matrix
  equation and give an actual $q$-pair on periodic continuation.
* $\epsilon=\Lambda^{-2m}\asymp(R/D)^\beta$ is common, for
  any sufficiently small fixed $\beta>0$.
* $|t_*-t_0|\le R\epsilon^2$. The first-coordinate cylinders
  after $X$ are pairwise separated by at least $cR/\epsilon$,
  for a constant $c>0$ uniform in the input.

Use even-length loops $W$ of the deterministic graph at the
singleton and choose a paired lift with second word $W'$.
Take $X=L W x$, $Y=L' W' y$. The parity of $X$ is fixed.
Choose $m$ of the parity required by the sign in (3) of the
contact construction, with $\epsilon$ as stated. It suffices
to take the nearest integer of that parity to
$\beta\log(D/R)/(2\log\Lambda)$. Set
$$
 Z_0=F_{xP^m}(z),\qquad Z_1=F_{xP^m}(v_*),\qquad
 \Delta=|Z_0-Z_1|\asymp\epsilon ,
$$
using $z$ and $v_*=(MV)z$ of that calculation. For arguments
$a,b\in J$ put
$$
 k_U(a,b)=\sqrt{|F_U'(a)F_U'(b)|},\qquad
 B_L(a,b)=k_L(a,b)/D .
$$
Both $B_L$ and its reciprocal are uniformly bounded in $C^1$
by the continuant formula. The exact secant identity gives
$$
 |t_*-q|= D\Delta\, k_W(Z_0,Z_1) B_L(F_W(Z_0),F_W(Z_1)).
$$
Use the renewal estimate with
$k=\log(D\Delta/|t_0-q|)=(1-\beta)\log(D/R)+O(1)$ in the
role of the large time. Test at $u=-\log k_W-k$ with
$$
             \Phi(a,b,u)=\varphi((u-\log B_L(a,b))/\epsilon^2),
$$
where the smooth nonnegative bump is one on $[-1/8,1/8]$
and zero outside $[-1/4,1/4]$. Its support ensures the asserted
additive error since $|t_0-q|\le 2R$. The main term is comparable
to $\epsilon^2$. The error is
$O(e^{-\eta' k}\epsilon^{-2(N+1)})$, smaller for
$(1-\beta)\eta'>2\beta(N+2)$. On the support each renewal
weight is comparable to $(R/(D\epsilon))^\delta$. Thus at
least a constant times (2) words qualify, and we can take
that order, growing unboundedly if $\beta<\delta/(2+\delta)$.

All such words have $\ell_W\asymp R/(D\epsilon)$, so nested
ones differ by boundedly many digits by the uniform contraction.
Select a prefix-free fraction bounded below by a positive
constant, for instance by digit length modulo a fixed large
integer. After $L$, any two that differ see a one-digit gap
at a common prefix of scale at least $cR/\epsilon$.
Here first-coordinate cylinders mean images of $J$ or subsets
thereof. This proves the claimed separation.
