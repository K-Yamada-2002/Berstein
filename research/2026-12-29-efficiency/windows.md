# Counting all returns of cost at most $C/R$

Use [the conditions and notation of the matrix calculation](forms.md).
For either sign let $t=q\pm R$. Fix a point $z_0\in\Gamma_q$,
$0\le\theta<1$, $H_0=R^\theta$, $a=R/H_0$. Count all returns
with
$$
    D\le C/R,\qquad |r-t|\le R a^\beta,\qquad
      \|(x,y)-z_0\|_\infty\le C' H_0                            \tag{1}
$$
for fixed $C,C'>0$. There is a $\beta_0>0$ such that, for
$0<\beta<\beta_0$, the count is
$$
                        O(a^{-\delta+\beta}).                    \tag{2}
$$
The bound is uniform in $z_0$ and uses either orientation of
the pair. The same count with $O(a^{-\delta})$ holds throughout
$R/2\le |r-q|\le2R$ with the same locality and cost cuts.
For the latter assertion count possible $X$ of scale $\asymp R$
in a ball of radius $O(H_0)$ in the first projection of
$\Gamma_q$ by Ahlfors regularity, proximity and bounded local
overlap. Then use the finite choices in (2) of the matrix
calculation. We prove the extra saving for (1).

## Stopping at both ends

Start with $X$ there. A mark $(x',y')\in\Gamma_q$ satisfies
$|x-x'|=O(R)$ with $x$ beginning with $X$. Hence $X$ agrees
with $x'$ except possibly for a bounded number of terminal digits.
Indeed separation at the first disagreement is at least a
constant times the scale of the common prefix. If this is
$O(R)$ only boundedly many more digits fit in $X$.

Use the [paired graph and deterministic reading of stream 1](../2026-12-29-tangencies/pasts.md#reading-one-stream)
for $x'$. Place $L$ at the start of $X$, reading at least the
finite entrance and stopping as soon as $\ell_L\le H_0$ after
including it. Thus $\ell_L\asymp H_0$ by finiteness and bounded
digit ratios. There are only boundedly many such $L$ by (1)
and separation. Next take $W$ at the end of $X$ with
$d_W\ge a^{-\beta/2}$ for the first time reading backwards.
It exists and leaves a long middle word $A$ since $\beta<1$
and $d_X\asymp R^{-1/2}$. Thus
$$
  X=L A W,\qquad d_W\asymp a^{-\beta/2},\qquad
                  \ell_A\asymp a^{1-\beta}.
$$

Up to the bounded terminal exception, all digits after $L$
can be read in the deterministic graph. To see this even if
the paired vertex at $L$ was not the chosen singleton, prepend
a fixed paired path from the singleton to that vertex. The
resulting stream 1 has a lift from the singleton, so its
substring is readable from some vertex of the deterministic
graph. Each start has $O(a^{-\beta\delta})$ possible words
of the scale of $W$, by the cylinder estimates for this finite
primitive graph. Including or deleting a bounded number of
last digits changes the constants only. Fix $W$ and a start
and end vertex for $A$. For $a$ small, $\tau=F_W(0)$ belongs
to the outgoing interval of its first digit at the end vertex.
Indeed that digit belongs to the matched portion and the
remaining long finite tail lies in the invariant interval.

## Reduction to one renewal time

Write $v_W=c_W/d_W$. As $X^*$ begins with $W^*$,
$c_X/d_X=v_W+O(a^\beta)$. The quadratic factor in (2) of
the matrix calculation is bounded above and below by positive
constants for every contributing word. Thus replacing it by
$L_Z(v_W)$ costs a relative $O(a^\beta)$, uniformly over the
finite set of forms. By the chain rule,
$$
        d_X^{-2}
           = |F'_L(F_A(\tau))|\, |F'_A(\tau)|/d_W^2.
$$
As $D=|mg|/(10R)\,(1+O(a^\beta))$, with
$T=\log(1/(a d_W^2))$ and $t_A(\tau,\tau)=-\log |F'_A(\tau)|$,
we obtain
$$
   \left|t_A(\tau,\tau)-T-
   \log\frac{|mg|\,|F'_L(F_A(\tau))|}
                 {10H_0 L_Z(v_W)}\right|\ll a^\beta .
$$
The logarithm as a function of $F_A(\tau)$ has bounded value
and first derivative independent of $L$.

Apply [the renewal estimate (2)](../2026-12-29-diagonal/operator.md#the-two-argument-operator)
on this single-digit primitive graph to the diagonal arguments
$(\tau,\tau)$. Use a smooth bump at the indicated logarithm, of
width a sufficiently large constant times $a^\beta$, at least
one on the required range and with compact support. Its time
integral is $O(a^\beta)$ and its mixed norm in that estimate
is $O(a^{-(N_0+1)\beta})$ with $N_0$ the prescribed number
of time derivatives. The error is
$O(a^{\eta'(1-\beta)-(N_0+1)\beta})$, smaller than $a^\beta$
upon decreasing $\beta_0$ once. Every contributing weight
$|F'_A(\tau)|^\delta$ is comparable to $a^{(1-\beta)\delta}$.
This gives $O(a^{-(1-\beta)\delta+\beta})$ choices. Summing
over $W$ and the bounded other choices gives (2).

## Sharpness

With $\theta=0$ we can take $C'=1$ and include all marks.
The [Farey constructions](../2026-12-29-heights/windows.md#farey-neighbors-at-41-and-43)
supply $a^{-\delta+\beta+o(1)}$ distinct rational heights in
(1), after decreasing $\beta_0$ if needed. They have
$D=N=1/(10|r-q|)$, so any fixed $C>1/10$ works. For $\theta>0$
the local lower bound there gives the same exponent with a
sufficiently large fixed $C'$. Orientation in that construction
can exchange the two arms to put the complement on the prescribed
side. If locality is measured on ordered marks, allow either
orientation in matching $z_0$. This costs at most two in the
upper bound. Thus the exponent in (2) is sharp even for
**distinct heights**, and even if one imposes the extra
noncentral and exit conditions of that construction.

For a fixed small $R$, there are instead $\asymp R^{-1+\beta}$
arithmetic Farey neighbors in the unrestricted window
$|r-(q\pm R)|\le R^{1+\beta}$. Indeed solve
$10k-pN=\pm1$ in one residue class of $N$ modulo 10. Its
allowed interval has length comparable to $R^{-1+\beta}$.
This count does not impose any dynamical condition.
