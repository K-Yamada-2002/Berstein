# Finite defects, return words, and local uniformity

2026-12-26. Analytical statements for a continuous height on a finite
alphabet; no numerical interval or gap claim. In particular these apply
to the Perron height on the two-sided continued-fraction shift.

## 1. A return-word criterion without a fixed positive margin

Let $A$ be a finite alphabet, $\Sigma=A^{\mathbb Z}$, $\sigma$ the shift,
and $f:\Sigma\to\mathbb R$ continuous. Put

$$
M_f=\{\sup_{j\in\mathbb Z}f(\sigma^j z):z\in\Sigma\},\qquad
L_f=\{\limsup_{j\to+\infty}f(\sigma^j z):z\in\Sigma\}.
$$

For a nonempty subshift $X\subset\Sigma$, write $b_X=\max_X f$.
A one-sided word is admitted by $X$ if every one of its finite factors
belongs to the language of $X$.

**Proposition.** Suppose $z\in\Sigma$, $x=f(z)=\sup_j f(\sigma^j z)$,
and $X$ is a transitive subshift with $b_X\le x$. If there is an integer
$N\ge0$ such that both one-sided tails $z_{(-\infty,-N]}$ and
$z_{[N,\infty)}$ are admitted by $X$, then $x\in M_f\cap L_f$.
In particular the argument does not require $b_X<x$ or a uniform bound
on the lengths of the connecting words.

**Proof.** Use the language characterization of transitivity: for any
two finite words $u,v$ in the language of $X$, there is a possibly empty
finite bridge $c$ such that $ucv$ belongs to that language. Choose an
increasing sequence $n_i>N$, tending to infinity. Copy the finite word
$z_{[-n_i,n_i]}$ for each $i\ge1$. Between its right end and the next
copy's left end, choose a bridge according to transitivity of $X$,
using the entire right tail buffer $z_{[N,n_i]}$ and the next left
tail buffer $z_{[-n_{i+1},-N]}$ as $u,v$. Concatenate the copies and
bridges in order to form the nonnegative part of a new sequence $w$;
its negative coordinates can be filled arbitrarily in $A$.

Fix $r\ge1$. For all sufficiently late positions, every radius-$r$
centered word in $w$ belongs either to a copied block of $z$, or to a
word $ucv$ in the language of $X$. Indeed both adjacent buffers have
length at least $2r+1$ at sufficiently late junctions; a word that
contacts either end of a bridge is then wholly contained in the
associated $ucv$. The centers of the copies tend to infinity and agree
with $z$ on radii tending to infinity. Let
$\omega_f(r)=\sup\{|f(a)-f(b)|:a_{[-r,r]}=b_{[-r,r]}\}$, which tends
to zero by uniform continuity on the compact shift. All sufficiently
late heights in $w$ are at most $\max(x,b_X)+\omega_f(r)=x+\omega_f(r)$,
whereas the copy centers have heights tending to $x$. Taking the
limsup, then $r\to\infty$, gives exactly $x$.

Membership in $M_f$ follows directly from the assumed maximum of $z$.
This proves the proposition. $\square$

The proof only uses the existence of the indicated bridges for the chosen consecutive
arbitrarily long buffers, not full transitivity. Thus a return test in a finite
background automaton can be localized to the particular incoming and
outgoing tail states. The result is an implication for the **full**
ambient shift; if one wants the new sequence to satisfy additional
constraints on its whole orbit, those constraints must also be checked
at junctions.

### Why separate low tails are not sufficient

On the full binary shift define $f(z)=1$ when $z_0z_1=01$, $f(z)=2$
when $z_0z_1=10$, and $f(z)=0$ otherwise. The word with a single
$0\to1$ transition has maximum 1 and both constant tails of height 0.
But a sequence with infinitely many occurrences of 01 in the forward
direction also has infinitely many occurrences of 10. Consequently
$1\in M_f\setminus L_f$. The issue is the absence of a safe return,
not the choice of a strict positive margin.

### Continued-fraction specialization

For a finite subset $A$ of the positive integers and the Perron height
$f(z)=[z_0;z_1,z_2,\ldots]+[0;z_{-1},z_{-2},\ldots]$, the continuity
assumption holds by uniform cylinder contraction. Any such returned
height belongs to the restricted spectra and hence to both classical
spectra. The [equality-case Hazel splice](../../research/2026-12-25-digit-four-guard/endpoint-corollary.md)
is a concrete implementation using a common all-2 padding state. This
proposition explains why arbitrarily long legal bridges are enough;
it does not establish the existence of arms or a closed covering table.

## 2. Compactness upgrades pointwise finite-defect witnesses locally

For the same full shift and continuous height, call a real number $x$
a strict finite-defect value if there is $z$ with maximum $x$ and

$$
\limsup_{|j|\to\infty} f(\sigma^j z)<x.
$$

The maximum is attained: sufficiently remote heights are bounded
strictly below $x$, and only finitely many other heights remain. Shift
the attaining position to zero. This is a pointwise condition on a
witness, not a claim that $x$ is isolated in either spectrum.

**Proposition (local uniformity).** Suppose a nondegenerate interval
$I$ consists of strict finite-defect values. In every nonempty open
subinterval of $I$, for every prescribed central word radius $s$, there
is a nondegenerate closed subinterval $J'$ with the following property.
There are common rationals $t,\delta$ with $\delta>0$, a common integer
$N\ge s$, and a common word $v$ of length $2s+1$, such that each
$x\in J'$ has a maximizing witness $z$ satisfying

$$
f(z)=x=\sup_j f(\sigma^jz),\quad x\ge t+\delta,\quad
f(\sigma^jz)\le t\quad(|j|>N),\quad z_{[-s,s]}=v.
$$

**Proof.** For each rational $t$ and positive rational $\delta$, $N\ge s$ and word $v$, take the set of sequences satisfying
these conditions with $x=f(z)$. It is compact: the cylinder is closed,
each height is continuous, and the inequalities $f(\sigma^jz)\le f(z)$
and, outside $[-N,N]$, $f(\sigma^jz)\le t$ are intersections of closed
conditions. Its image by $f$ is compact in $\mathbb R$. These countably
many images cover $I$, because each strict finite-defect witness admits
a rational $t$ strictly between its remote limsup and its maximum,
a positive rational $\delta$ with $t+\delta\le x$, and a sufficiently
large $N$. Fix a nondegenerate closed interval inside the given open
subinterval of $I$. The Baire category theorem applied to its
intersection with the compact images implies that one image contains
a relatively open subset of that closed interval, hence a
nondegenerate closed subinterval $J'$ as asserted. $\square$

The same argument works with an additional requirement of returnability:
if each point admits the same strict finite-defect witness with both tails in the language of
some transitive background from a **countable** family $\{X_i\}$ and
$b_{X_i}\le x$, add the index $i$ to the countable cover and require
the appropriate tails to be admitted by $X_i$, enlarging $N$ to cover both requirements. The additional conditions
are closed: each finite factor of each tail must belong to the fixed
language, and $b_{X_i}\le f(z)$. Baire then also fixes a single $X_i$
on the subinterval, and the return-word proposition gives membership in
$L_f$. If no strict-defect hypothesis is imposed, the analogous
countable compact cover still works with just the finite central
word and the admitted tails, omitting $t,\delta$ and the strict remote
height condition.

This local uniformity reduces a **pointwise** finite-defect conjecture
to a dense supply of uniform subintervals; it cannot prove that the
pointwise hypothesis holds throughout a given interval. It does not
imply that the same finite-defect data work everywhere in $I$, that
one fixed forbidden-word system covers all of $I$, or that the
method used in this repository is complete.
