# Renewal before choosing the tails

Fix the notation of [the statement](README.md). For a finite word
$U$ let $F_U$ be the composition of $F_i(x)=1/(i+x)$ in reading order.
Write $\ell_U=Q_U^{-2}$ for the inverse square continuant, and
$\rho_U=F_{U^{\rm rev}}(0)$. On $[0,1]$ we have
$$
 |F_U'(x)|=\ell_U/(1+\rho_U x)^2,\qquad
 \tfrac14\ell_U\ell_W\le\ell_{UW}\le\ell_U\ell_W .
$$

We construct two families $\mathcal F_r^-,\mathcal F_r^+$ of
outward prefix pairs $(U,V)$ around a digit 3. The minus sign
indicates a relaxed outer test and the plus sign a safe inner test.
For both define
$$
 G_{UV}(x,z)=\frac{\sigma}{r}(3+F_U(x)+F_V(z)-q)-1 .
$$
The following facts hold with constants fixed once for all small $r$.

1. Both families have size $O(r^{-\delta})$ and
   $\ell_U,\ell_V\asymp r$. In each variable the scaled function
   has first derivative bounded in absolute value above and away
   from zero and bounded second derivative. Its values are bounded.
2. In $X_{q+3r}$ every marked site with height within $3r$ of $q$
   has digit 3 and arms beginning with some pair from $\mathcal F_r^-$.
   Conversely for every pair in $\mathcal F_r^+$ all noncentral
   sites **of the finite block** $U^{\rm rev}\,3\,V$ have height
   below $4.099131$ for arbitrary ternary exteriors.
3. Fix a sufficiently small $\alpha>0$. For
   $r^\alpha\le\theta=o(1)$, $1/2\le1+y\le3$, any fixed $B>0$
   and **each** $x,z\in[1/5,1]$,
   $$
    \begin{aligned}
     \#\{(U,V)\in\mathcal F_r^-:|G_{UV}(x,z)-y|\le B\theta\}
       &\ll_B\theta r^{-\delta},\\
     \#\{(U,V)\in\mathcal F_r^+:|G_{UV}(x,z)-y|\le B\theta\}
       &\gg_B\theta r^{-\delta}.                         \tag{2}
    \end{aligned}
   $$
   In the first inequality one can allow all $x,z\in[0,1]$.
   Neither estimate imposes any compatibility condition on the
   two arguments. The *same* prefix families will work at every
   finer resolution in the rest of the proof.

## Choosing the families

We use the [exact reconstruction and proximity bound](../../theory/verified/sharp-pressure-410.md)
and [Sections 1–2 of the short-window proof](../../theory/verified/short-window-410.md).
Read an accepted entry pair to the next state reading left. Continue
on the primitive 956-state graph $\mathcal B$ decorated with three
digits of left lookahead, emitting one left digit per step. At paired
stops the scales are uniformly comparable by the denominator ratio
bound. There are finitely many entries and terminal states.

For the outer family take all such exact prefixes $(A,B')$ with
$\ell_A$ in a fixed band $[c_-r,C_-r]$ and set $U=A,V=B'$.
In fact the proximity theorem places near-height arms within $O(r)$
of an exact pair. In that pair stop after the first left digit with
$\ell_A\le Kr$, including the intervening right digits up to the next
state reading left. Both prefix scales are comparable to $Kr$ with
constants independent of $K$. The ternary one-letter hulls in the
invariant interval of the exact reconstruction are strictly separated.
A first differing digit within either prefix would cost at least a
constant times $Kr$ in that arm. Thus a large fixed $K$ works, and
we choose the band to include all these stops. A digit 4 is impossible
near this level since both arms contribute at least $1/5$ on the
alphabet up to 4. Digits at most 2 have height below 4.

For the inner family use only the entry and terminal state
$$
 P_0=12(12221)^3,\quad Q_0=21(22112)^3,\quad o=(94,122).
$$
Take any intervening path from $o$ to $o$ with paired prefixes
$(A,B')$ including the entry and $\ell_A\in[c_+r,C_+r]$,
using a sufficiently broad fixed band as specified below. For the
return loops with outputs
$$
 E=1222112221,\quad E'=2211222112,\qquad
 H=122112212221,\quad H'=221221122112
$$
set $U=AE^3,\ V=B'(H')^3$. Each side separately continues an
accepted path. Both appendices are binary with at least 30 letters.
Thus every noncentral 3 sees its certified radius-seven window from
a legal arm or accepted central seam. This proves the arbitrary
exterior bound in part 2, using the uniform window and mixed-entry
checks. At 1 or 2 the trivial bound suffices.

The exact pairs form an Ahlfors $\delta$-regular set in arm
coordinates. Hence $O(r^{-\delta})$ balls of radius $r$ suffice
for them. In a ball each arm has boundedly many prefixes of scale
comparable to $r$. Indeed incomparable prefixes separate by at least
a constant times $r$, and nested ones in this scale range have
bounded depth difference by continuant growth. The appended words
are fixed, so the same count holds after appending. Alternatively
one may use the Gibbs masses of stopped cylinders in the finite
graph. Every pair before appending extends to exact equality.
Consequently $G_{UV}=O(1)$ on the full square, and the derivative
claims follow from the displayed identities. This proves parts 1–2.

## Logarithmic count with fixed arguments

Use $X=x,Z'=z$ in the outer case and
$X=F_{E^3}(x),Z'=F_{(H')^3}(z)$ in the inner case. With
$D(t)=11/10-t$, the terminal transformation
$T=F_{B'}^{-1}D F_A$ belongs to a finite list. Write
$T^{-1}=\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)$
projectively, using the fixed representatives. Direct subtraction gives
$$
 \begin{aligned}
 3+F_U(x)+F_V(z)-q
   &=(-1)^{|A|}\ell_A\,\Psi(\rho_A),\\
 \Psi(p)&=\frac{X(cZ'+d)-aZ'-b}
              {(1+pX)\big(p(aZ'+b)+cZ'+d\big)}.             \tag{3}
 \end{aligned}
$$
The second denominator factor at $\rho_A$ is uniformly separated from
zero even on $0\le Z'\le1$. The bottom row of $M_A T^{-1}$ is a
fixed-list nonzero scalar times the bottom row of $D M_{B'}$,
by the determinant identity ($M$ denotes a CF matrix). Divide by
$Q_A$ and use comparability of $Q_{B'}$ and $Q_A$. This also proves
(3) through poles of $T^{-1}$ and a uniform local Lipschitz bound
for $\Psi$ near the required $\rho_A$.

At $o$ one has $T^{-1}(z)=(9-4z)/(8z+7)\in[0,1]$ for
$1/5\le z\le1$. By the loop identity
$T^{-1} F_{(H')^3}=F_{H^3}T^{-1}$ and strict cylinder separation of
$F_{E^3}([0,1]), F_{H^3}([0,1])$ checked in the synchronous proof,
$\Psi$ in the inner case has fixed sign and magnitude bounded above
and away from zero for all $0\le p\le1$. We choose the band
$[c_+r,C_+r]$ to include every scale in
$[\tfrac12|\xi/\Psi(p)|,2|\xi/\Psi(p)|]$ for all these arguments
and $\xi=\sigma r(1+y)$. In the outer case, whenever the desired
window is hit, $|\Psi(\rho_A)|\asymp1$ by (3) and the chosen band.

Write $A=P_*vZ$ with $P_*$ its fixed entry. Starting at the terminal
state, take the shortest reverse suffix path $Z$ of the graph part
with $\ell_Z\le c_2\theta$, where $c_2>0$ is small and fixed.
Here and below path letters in a continuant refer to the left
output. This stop exists within the graph part since $r=o(\theta)$,
and $\ell_Z\asymp\theta$. With the decorated terminal state fixed,
$$
               \sum_Z \ell_Z^\delta\asymp1 .
$$
Indeed the past cylinders partition all pasts at that state, have
conditional Gibbs masses comparable to $\ell_Z^\delta$ at pressure
zero, and reversal preserves the continuant. The estimate counts
paths with their states. For a survivor argument $z_0$ of the
terminal state let $t_*=F_Z(z_0)$, a survivor at the initial state
of $Z$. We have
$$
 |\rho_A-\rho_Z|\le\ell_Z,\quad
 \big|\log\ell_A-\log(\ell_Z |F_{P_*v}'(t_*)|)\big|\le2\ell_Z.
$$
The identity for the second scale uses $F_Z(0)$ in place of $t_*$,
and the log derivative has derivative bounded by 2.

Fix the entry, terminal, $Z$ and parity. In the outer case for
any hit, $|\Psi(\rho_Z)|\asymp1$ and
$$
 \left|-\log|F_{P_*v}'(t_*)|-
        \log\big(\ell_Z|\Psi(\rho_Z)/\xi|\big)\right|\le B_1\theta .
                                                               \tag{4}
$$
Suffixes with an undefined or too small coefficient can be ignored
in this upper bound. In the inner case take the parity giving the
correct sign in (3). For sufficiently small fixed $B_1$ depending
on $B$, then sufficiently small $c_2$, (4) suffices for a hit and
automatically puts the scale inside the chosen band. This follows
from the preceding errors and $|\xi|/r\le3$. In the lower count
the order of these choices does not change the prefix families.

In (4) the logarithmic center is $L=\log(\theta/r)+O(1)$.
Use the uniform logarithmic counting bound of
[Section 2](../../theory/verified/short-window-410.md#2-high-frequency-transfer-and-a-uniform-short-logarithmic-counting-window)
for paths of the prescribed parity from the entry state to the
start of $Z$, evaluated at $t_*$. Its hypotheses hold for any
fixed positive multiple of $\theta$ as width if
$0<\alpha<\beta/(1+\beta)$, since then $e^{-\beta L}=o(\theta)$.
Thus the count per suffix is comparable to
$\theta(\ell_Z/r)^\delta$. Sum over the suffixes. The finite entry
and terminal factors are harmless and there is bounded multiplicity
over digit pairs. From a given entry, the two emitted words determine
the path by its active stream and digit. The terminal lookahead
fixes all remaining decorations, and the shortest reverse stop is
unique. This proves (2).
