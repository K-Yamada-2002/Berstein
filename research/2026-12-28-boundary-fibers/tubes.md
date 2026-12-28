# Uniform cuts in small rectangles

## Setting and claim

The digit maps on the two sides may be independently varied in a
small $C^{1+\gamma}$ neighborhood of $F_d(z)=1/(d+z)$ on
$J_*=[6/25,41/50]$, with $0<\gamma\le1$ fixed. Denote them
by $g_d$ on the respective sides. They reverse orientation, map
strictly into $J_*$ and have absolute derivatives in
$[\mu,\theta]\subset(0,1)$. Use the same three forbidden words
and their ten states. Write $K_i^g$ for the resulting coded sets.
Let $f$ be a $C^1$ function on $J_*^2$ with both partials everywhere
nonzero. A compact family of such functions is allowed.

There are constants $c>0$, $C<\infty$, $R_0>0$ such that for every
$K=K_i^g\times K_j^g$, $0<r\le R\le R_0$, and ball $D$ of radius
$R$ in the maximum norm, we have the following alternative.
Use $s=.2199999$. Write $h=f+E$ where the Lipschitz seminorm of $E$
is sufficiently small. Then at every height $t$, at least one of
the following holds.

1. For every error function $b$ on $J_*^2$ with
   $\|b\|_\infty\le cr$ and $\operatorname{Lip}(b)\le c$,
   there is a point of $K\cap C D$ with $h+b=t$.
   Here $C D$ is the concentric ball of radius $CR$.
2. In the original ball
   $$
      N_r\{p\in D\cap K: |h(p)-t|\le r\}\le C(R/r)^s .        \tag{3}
   $$

The variation allowed in the digit maps depends on the data.
There is no claim that the constants have usable sizes.
$N_r$ uses balls of radius $r$. In particular every height missing
from the interior of $h(K)$ satisfies (3), since constant errors
are permitted. For instability one can even require a perturbation
of the function, arbitrarily small in supremum norm and Lipschitz
seminorm, that makes the height disappear.

## 1. The scale and the equation at a prefix

Let $U$ be a prefix with raw matrix $F_U$ and bottom row $(c_U,d_U)$.
Use $r_U=c_U/d_U$, $z_*=1/2$ and define
$$
           L_U=\sqrt{|g'_U(z_*)|}\,(1+r_U z_*),
           \qquad \Delta(U,V)=L_U L_V .
$$
At the reference maps $L_U=1/d_U$. Write $I_U=g_U(K_i^g)$
using the terminal state of $U$. Uniformly over all prefixes,
$\operatorname{diam} I_U\asymp L_U^2$. As the maps converge to
the reference maps,
$$
 g_U(z)=g_U(z_*)+\operatorname{sign}(g_U')L_U^2
              (p_{r_U}(z)-p_{r_U}(z_*))+o(L_U^2)
                      \quad\text{in } C^1(J_*).                \tag{4}
$$
This is the [uniform distortion comparison](../2026-12-28-projective/stability.md#uniform-distortion-comparison).
In log derivative ratios the terms with at least $n$ letters
remaining have sum $O(\theta^{n\gamma})$. The last $n$ terms
converge uniformly, and the raw normalized map is exactly the
displayed expression. In particular
$$
                      L_{Ud}/L_U=(d+r_U)^{-1}+o(1)
$$
uniformly by the chain rule. The spans are comparable since
the ten coded sets converge in Hausdorff distance to fixed compact
sets of positive diameter. Whenever $|U|\to\infty$, any limit of
$r_U$ at a fixed state is a legal past shape, by compactness of
the reversed paths and contraction.

In a local window use coefficients $\lambda_1,\lambda_2$ equal to
the two signed partial derivatives of $f$ at one fixed nearby
point. Keep them fixed throughout its descent. Call a rectangle
balanced when the two numbers
$$
              W_1=|\lambda_1|\operatorname{diam}I_U,\qquad
              W_2=|\lambda_2|\operatorname{diam}I_V
$$
satisfy (1) of the [finite lemma](finite.md). There
$\Delta\asymp W_1\asymp W_2$. Replace $h(g_U(z),g_V(w))-t$
by the expression exact at $(z_*,z_*)$, plus the two nonconstant
terms in (4) multiplied by the corresponding $\lambda$.
Call this rational expression the model. Its error is
$o(L_U^2+L_V^2)$ when the window shrinks, the digit maps tend to
the original ones and $\operatorname{Lip}(E)\to0$. This holds
also when the fixed reference point is within $O(R)$ of the
rectangle and its full raw chart domain has diameter $O(R)$.
Use uniform continuity of the gradients and (4).
Adding $b$ in the claim changes the constant term by at most $cr$
and increases the Lipschitz error by at most $c$.

## 2. An entrance survives through infinite descent

Suppose a sequence of balanced rectangles shrinks as just described.
Assume their normalized models in the signed charts tend to an
original closed cell, in the sense that the limiting equation belongs
to that cell. The equations are taken up to nonzero scalar. If
$r/\Delta\to0$ and $c\to0$, then eventually **every** allowed
$b$ yields a genuine contact at $t$ within the corresponding
rectangle.

Here are details to handle later steps of the recurrence. Recalculate
the model for $h+b$ after each legal move. At the initial step it is
in the enlarged cell for all sufficiently late members of the
sequence. In an enlarged cell $|\det M|/\|M\|^2$ of the cleared
matrix is bounded below. As in the
[replacement argument](../2026-12-28-projective/stability.md#replacing-the-equation-at-every-step),
the determinant magnitude is comparable to $L_U^2 L_V^2$,
and the norm to $L_U^2+L_V^2$ plus the absolute constant value
at the base point. Thus the spans are comparable, with possibly
different fixed constants from (1), and the constant value is
$O(L_U^2+L_V^2)$.

Choose a strict table move into an original cell for the current
model. Its pullback under the reference digits and the recalculated
model have coefficient discrepancy $o(L_U^2+L_V^2)$ after matching
the scalar. Indeed (4) holds uniformly for all further prefixes,
the finite move uses maps uniformly close to the reference ones,
and clearing produces the same denominators up to bounded factors
by $r_{Ud}=1/(d+r_U)$. Four corner values determine the polynomial.
The norm of the exact pullback is bounded below by a fixed positive
multiple of the old norm, since the move list is finite and all
substitutions are invertible. Compact containment in the enlarged
cells therefore gives the next enlarged membership. All estimates
hold for every subsequent step with the same tolerance. At least
one length tends to infinity, hence so do both by comparability.
The base values tend to zero, giving a solution by continuity.
The same reasoning works after a bounded number of arbitrary
prefix moves if the model **there** tends to an original cell.

## 3. Cost contraction without an entrance

Assume conclusion 1 fails, so one particular allowed error misses
$t$ throughout the window. Keep rectangles meeting the unperturbed
tube $|h-t|\le r$. At each balanced rectangle use the model
orientation of the [finite lemma](finite.md), with the order
$P\ge Q$. For a sufficiently small common tolerance and
$\Delta\ge K_0r$ with $K_0$ sufficiently large, there is a cut of
these active descendants at depths 1 through 53 such that all
are balanced and
$$
       \sum_{\rm cut} \Delta_{\rm child}^s V_{\rm child}
                \le \Delta_{\rm parent}^s V_{\rm parent}.       \tag{4a}
$$
The sign in $V$ uses the two partial signs and the current
orientation of each arm. In particular the sign flips at each
single-digit substitution.

To prove the assertion by contradiction, take tolerances (including
$c$), window radii and $r/\Delta$ tending to zero. Normalize the
model by the scale and take limits, passing to subsequences also
for the finite tree of active choices to depth 53. The model has
bounded constant term after scaling, by a point of the tube.
Both prefix lengths tend to infinity. Its limit has the physical
form in the finite lemma, with (1). Every active descendant has
a limiting exact contact since its two scales are bounded below
by fixed positive multiples of the original scales at bounded
depth. All these models are pullbacks of the **same** limiting
equation by (4) or by the replacement calculation. Orders have
subsequences limiting to allowed orders, even on ties.

Balance holds also before passage to the limit for sufficiently
late members. Indeed at each step from a balanced node, the first
span exceeds the second divided by $1.05$ in the limit, and all
child fractions exceed $.038$ in the limit. The smaller bound
$.032$ leaves room since $.038/1.05>.032$. In the opposite case
the unchanged span is smaller and the exact inclusion of sets
preserves the ratio. Induction through the finite choices justifies
these comparisons.

No active limiting model can belong to an original cell, by
Section 2 and the missing height for the chosen error. Take the
finite cut for this collection. Equivalently use one limiting
point for each retained path of length 53. For the actual sets
the same cut covers all active points, since the choices were
frozen before taking limits. Its limiting cost at exponent $.22$
is at most $.999990903961$, in units of the parent cost. Changing
the exponent to $s$ increases this by a factor at most
$4^{53/10^7}$, since $d+r_U\le4$ in the limit.
The product is strictly below 1 (use $\log 4<1.4$ and
$e^x\le(1-x)^{-1}$ for $0<x<1$). By continuity this proves
(4a) for all sufficiently late members, a contradiction.
This argument gives a uniform choice of the constants in the
claim. It uses no convergence rate for the individual gradients.

## 4. Localization and termination

If $D$ meets $K$, choose the fixed gradient there. Stop each
initial arm independently when its weighted span first falls
below $R$. At small $R$ the prefixes immediately before stopping
are uniformly long. The one-letter ratio then exceeds $.035$ by
(4) and the same chart estimate, so the two stopped arms are
balanced. The full raw domains of stopped prefixes have length
$O(R)$ by bounded distortion, and the coded hulls have length
comparable to $R$. The stopped hulls are pairwise disjoint on
each side, since the first-level images of $J_*$ are disjoint,
also for small perturbations. Hence only boundedly many rectangles
meet $D$, and their full domains lie in $CD$ for a fixed $C$.

From each active one iterate (4a) while $\Delta\ge K_0r$.
Along each surviving path the sum of the two prefix lengths
strictly increases and the product of derivative scales decays
exponentially up to a constant, by contraction. Each final scale
is comparable to $r$ with constants depending on $K_0$ and the
53-digit bound, also if the initial rectangle was already small
enough. The corresponding diameters are $O(r)$. The potentials
are between 100 and 118. Summing (4a) thus gives (3), increasing
$C$ if needed. If enlarging $C$ makes conclusion 1 true there is
nothing more to show.
