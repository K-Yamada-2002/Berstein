# Local mobility at every equality word and scarcity of unstable contacts

Use $s=.2199999$ and the [local alternative](tubes.md). The digit
maps in the spectral statements on this page are unperturbed.
In particular $K_i$ is the fractional continued-fraction set from
state $i$ of the three-word graph.

## Two rational heights

Let $q=4.1$ or $q=4.3$. Take **any** bilateral positive integer word
$a$ whose Perron heights have $h_0=\sup_i h_i=q$. It has ternary
digits and $a_0=3$. Set
$$
 B=6\sqrt{1495}/53,\qquad
 A_q=\begin{cases}
  4.099065623213021\ldots &(q=4.1),\\
  4.299938890584378\ldots &(q=4.3).
 \end{cases}
$$
Use the exact values in the [first](../2026-12-28-double/README.md)
and [second](../2026-12-28-double-430/joint.md) determinant-100 gaps.
For $N\ge1$ let $Q_N$ be the larger of the continuants of the first
$N$ digits of the two outward arms. There are constants $c,C>0$
independent of the word and $N$ with the following property.

* Every $t\in[q-c Q_N^{-4},q+c Q_N^{-4}]$ is the central height of
  a ternary word agreeing on $[-N,N]$, with **all**
  $h_i<A_q$ for $0<|i|\le N$, and with $h_i\le B$ everywhere.
  Both arm fractions change by at most $C Q_N^{-4}$.
* If the bound on the first $N$ competitors is relaxed to
  $(A_q+q)/2$, the exponent 4 in the interval and distance bound
  can be replaced by 2.

For the changed word one may replace the central observable
$3+x+y$ by $3+x+y+b(x,y)$ with $\operatorname{Lip}(b)\le c$
and $\|b\|_\infty\le c Q_N^{-4}$ (respectively $c Q_N^{-2}$).
Use the original heights at the other positions. **The remote
bound $B>q$ is essential to the scope of this result.**

### Regularity at every marked point

Write $D_q$ here for the pairs of arm fractions of all the equality
words, at the given $q$. It is Ahlfors $\delta_q$-regular, with
$$
 .24449384479379<\delta_{4.1}<.24449384479380,\qquad
 .316859440881258<\delta_{4.3}<.316859440881259 .
$$
We give the details of the lower regularity used here. By the
[entrances and independent mixtures](../2026-12-28-double-430/mixed.md#recovering-the-arms-and-bounding-every-competitor),
$D_q$ is a finite union of paired entrances followed by all paths in
the associated strongly connected graph (202 or 38 entrances).
The [first pressure estimate](../2026-12-28-double/loss.md#pressure-and-finite-multiplicity)
and the [second](../2026-12-28-double-430/gain.md#weights-and-loss-on-the-left)
give a probability from each entrance with cylinder mass comparable
to the negative $2\delta_q$ power of the first output continuant,
and the two continuants are comparable. The dimension inputs are
the [4.1 calculation](../../theory/verified/sharp-pressure-410.md)
and the [4.3 calculation](../2026-12-28-rational-variation/README.md).
Use an equal mixture of these probabilities. The fixed initial
entrances affect constants only. The scale of an output cylinder is
the inverse square continuant. At the first crossing of a small
multiple of $R$ it is comparable to $R$. On a path for a given
point the corresponding cylinder lies within its $R$-ball by
bounded distortion. This gives a lower mass bound $c_0 R^{\delta_q}$,
even at a point admitting other codings. The bounded multiplicity
at stopping gives the corresponding upper bound. In particular
$$
              N_r(D_q\cap B(p,R))\ \gg\ (R/r)^{\delta_q}
                           \qquad(p\in D_q,\ 0<r<R\ll1).      \tag{5}
$$

Every equality word avoids the three factors globally. Indeed
$1313$ at its first 3 gives at least
$3+1/(1+.8)+1/(1+1/(3+.25))>4.3$, as does its reflection.
The middle 3 of $21312$ gives at least
$3+2(2+.25)/(3+.25)>4.3$. Fix the first four digits on each
arm. For a small uniform $R$, (5) about a given point only
uses words with these digits, by the positive first-digit gaps
and finiteness at depth four. Strip those fixed words on each
arm. The changes of coordinates in both directions are
bi-Lipschitz with uniform constants. Apply (3) in the resulting
pair of continuation sets with $f(z,w)=3+F_u(z)+F_v(w)$,
where $u,v$ are the fixed words. For $r/R$ a sufficiently
small fixed positive constant, (5) contradicts (3), since
$\delta_q>s$. Conclusion 1 of the alternative yields an interval
of radius $\gg R$ around $q$, stable for the stated central errors,
using arm fractions within $O(R)$ of the originals.

The three bans still hold across the center, because every
crossing word of length at most five is fixed and the bans are
closed under reflection. The [eight-edge calculation](height.py)
bounds the height on every bi-infinite path by $B$. At each
3 edge compare the two independent greedy continuations. Six
sums have rational upper bound below $B$, and two give the
periodic pair in the [background computation](../2026-12-28-projective/README.md#all-noncentral-heights).
Digits at most 2 are automatic.

### Uniform distance below the sharp secondary height

Let $i\ne0$ and $U$ consist of the digits between sites 0 and $i$,
excluding both, in outward order. Write $L=Q(U)^{-2}$, taking
$L=1$ for the empty word. The original equality word satisfies
$$
                          A_q-h_i\ \gg\ L .                   \tag{6}
$$
For the nonexceptional edges this follows from the uniform bound
in the [same mixture proof](../2026-12-28-double-430/mixed.md).
For each exceptional 3 edge its two greedy fractions sum with 3
to $A_q$. The [test of visits](../2026-12-28-double-430/arms.py)
in `greedy` and `rivals` excludes the entrance root `-1`
in **every** state subset for the greedy inward digits, up to
and hence after repetition. The inward path for the actual word
does pass through this root after the $|i|-1$ visible digits
$U^{\rm rev}$. The edge out of the root at the beginning of the
arm is visible, so it is detected by the subset after that many
digits. Thus these digits already differ from the greedy ones.
At the first difference the fractional loss is at least a fixed
multiple of the common prefix scale by the first-digit gaps.
This is at least a fixed multiple of $L$ by invariance of
continuants under reversal. The other fraction cannot exceed its
own maximum. This proves (6), including that an exceptional
edge is impossible right next to the center.

Let $R$ be a small constant times $Q_N^{-4}$. The changes $O(R)$
preserve the first $N$ digits by the first-difference estimate.
At $0<|i|\le N$ the inward fraction changes by $O(R)$ using the
fixed intervening digits. The outward fraction changes by $O(R/L)$,
by inverting the fixed prefix through position $i$, whose continuant
is at most $4 Q(U)$. Since $L\ge Q_N^{-2}$, (6) persists with a
positive margin after choosing the small constant. With the fixed
slack $(q-A_q)/2$ the same proof allows $R$ a small constant times
$Q_N^{-2}$. This proves both claims.

## A bound for the whole unstable part

For the product $K$ and height $h$ of the [local alternative](tubes.md),
let $\mathcal B$ be the levels that can be removed from the image
by arbitrarily small perturbations in supremum norm plus Lipschitz
seminorm. All boundary levels are included. Then
$$
                      \dim_A(K\cap h^{-1}(\mathcal B))
                         \le 1+s = 1.2199999.
$$
In a ball of radius $R$ the image has diameter $O(R)$. Take
$O(R/r)$ levels of $\mathcal B$ forming an $r$-net of its relevant
part. Each contributes at most $C(R/r)^s$ balls by (3).
For $R$ larger than the fixed local radius use finitely many
patches. The same calculation covers points within height $r$
of the unstable part by enlarging tube widths by a constant.

In particular in the unperturbed maps take the two continuations
from the [safe nine-word background $X$](../2026-12-23-short/README.md).
They embed in the three-word graph with the corresponding suffixes,
since $131$ alone rules out the three longer bans. Use any two fixed
allowed pasts in the strongly connected core to specify the states.
The arm dimension $d_X>.649110741755$. Each arm supports a
$d_X$-regular path law, by the [same pressure argument](../2026-12-28-double/loss.md#pressure-and-finite-multiplicity)
with one deterministic digit output per edge. Thus, conditioning its
product law on a ball of radius $R$ centered on the product, the
fraction within height $r$ of $\mathcal B$ is
$$
                O\big((r/R)^{2d_X-1-s}\big)
                        = O\big((r/R)^{.07822}\big).
$$
This measures instability in the **three-word** image. It leaves
open whether there is an interval in the nine-word image itself.
