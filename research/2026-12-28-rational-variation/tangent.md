# The common coefficient at 43/10

We give the verification needed to apply the
[two-sided limit argument](../2026-12-28-tangent/README.md).
This part uses its analytical inputs including the ceiling
comparison, open end laws, smoothing and renewal. Equation
numbers below refer to that argument. In particular the
power bound for the error in variation does not follow
from the finite graph inequalities alone.

## 1. Renewal hypotheses

Use the [decorated map](fiber.md#2-synchronous-representation)
on the disjoint state intervals. It is real analytic on
each interval, expanding, primitive and Markov. Take the
positive $C^1$ roof $\log|\mathscr T'|$ and the transfer
operator on these intervals, with inverse branches from
the incoming edges. Its zero is $\delta$ by the cylinder
pressure argument. This transfer acts in the expanding
map coordinates, separately from the elementary operator
used for the numerical sign tests.

The [two nine-letter returns](increments.md#constructing-markers)
to $o$ have their reversed left cylinders separated
by at least $22693/21894306$ on the ambient interval.
Thus their backward periodic itineraries have distinct
reverse continued fractions $p_1,p_2$. Each has inverse
branches defined over the full state interval. The
difference between the two limiting roof differences
for present arguments $z,z'$ has derivative in $z$
$$
       \frac{2(p_1-p_2)}{(1+p_1 z)(1+p_2 z)}\ne0 .
$$
Indeed a past word $v$ contributes
$2\log((1+p_v z)/(1+p_v z'))$, where
$p_v=F_{v^{\rm rev}}(0)$. This verifies non-local
integrability for [Naud, Definition 2.1 and Theorem 2.3](https://numdam.org/item/10.1016/j.ansens.2004.11.002.pdf#page=6).
All hypotheses of the
[logarithmic window argument, Section 2](../../theory/verified/short-window-410.md#2-high-frequency-transfer-and-a-uniform-short-logarithmic-counting-window)
hold. In particular its resolvent proof uses only these
properties, finite entry choices and the uniform derivative
and distortion estimates for digit words. It gives a
polynomial strip bound apart from the single simple pole
at $\delta$ for the transform with length parity $e$,
$$
        \mathcal L_z^e (1-\mathcal L_z^2)^{-1} f_{P_*,z}.
$$
The residue is the same for $e=0,1$ because the real
eigenprojection has eigenvalue one. Hence the
[smoothed count (9)](../2026-12-28-tangent/renewal.md#2-the-residue-with-parity-prescribed)
holds for every decorated start and end, either parity,
every fixed left entry $P_*$ and all terminal survivors.

## 2. Stopping, transfer of weights and safety

Use $b=q+4r$, $s_b=d(b)$ and the measures $M_r,N_r$ of
[the one-ceiling reduction](../2026-12-28-tangent/reduction.md),
with $q,s,P,\delta$ as here. Its (3) follows from
[the two-sided bounds](increments.md) and the ceiling
comparison, since $2s_b-P\ge\delta>0$. For small $r$
all the digit words concerned are ternary, including
the support of the open end laws by the minimum tests.

Take the 24-edge entrances followed through right steps
as above. Include all possible initial decorations.
In (4) use $T=F_V^{-1}\circ(13/10-\cdot)\circ F_U$,
with its inverse represented by the adjugate in the
determinant normalization of [the graph](fiber.md#1-exact-guards).
Indeed $M_U T^{-1}$ in these representatives is
$\pm\left(\begin{smallmatrix}-10&13\\0&10\end{smallmatrix}\right)M_V$
by the projective identity and determinants. The bottom-row
bound now uses $2K_0=10.4$. Hence the cleared formulas
for $\Gamma,\Psi$ in (4) hold without any change,
including the divisor 10, with uniform bounds through
poles of the inverse. Their derivative and nonvanishing
denominator estimates are uniform for $x,z\in[0,1]$.
In particular the scaled height is
$Z_r=(-1)^{|U|}(\ell_U/r)\Psi(p_U,x,z)$.

Use the same smooth cutoff $\Omega(\ell_U/r,p_U)$, and
test the next **four** left digits at the terminal state.
Proximity and matched scales show that all the needed
prefixes through the first stop at $\ell_U\le Kr$ are
forced. The four extra digits have scale at least $16^{-4}$
times the left prefix scale, so one fixed sufficiently
large $K$ suffices. The initial 24-edge rule and advances
to the next left state are deterministic on any two
given streams. The next four digits recover the entire
decoration along a path, including its end. Consequently
there is just one matching path at each relevant left
length and the cutoff telescopes exactly to one.
The path count is $O(r^{-\delta})$ by regularity.
[The two independent tails formula](../2026-12-28-ceiling/arms.md)
therefore yields (5) with all noncentral constraints.

For either of the [two safety truncations](../2026-12-28-tangent/guards.md)
test the last **eight** positions in each outward prefix
and the first $l$ in each exterior. All other prefix
positions already pass. This uses the entrance cap on
the near positions and radius-eight legal windows farther
from the center. With fixed paths the minima can use all
of the prefixes extended by $2l$ exterior letters. With
varying paths use just the radius-$l$ windows at the
tested sites, compared to $q$. For $l\ge16$ they fit into
the last $2l$ digits before and the first $2l$ digits
after each cut for the varying-path choice
$l=\lfloor10^{-4}\log(1/r)\rfloor$. At most seven fixed
letters intervene on an outward test in a prefix.
Consequently the same tail concentration and remote
failure estimates give (6) with $D=11/20$ since
$s_b\ge s>5/8$. All changing-law and truncation errors
there remain positive powers of $r$ for Lipschitz tests.

## 3. Comparison and limit

For two scales differing by at most a factor two use
the same $l$ and a final suffix $Z$ of **$9l$** left
steps. These fit after every entry, since $16^{-|U|}
\le\ell_U\ll r$. They emit at least $3l-1$ right digits
by the three-letter run bound. Thus both varying-path
tests are fixed by $Z$ and the exterior words. We have
$\ell_Z\le2^{1-9l}$ and
$\log(\ell_Z/r)\ge0.9\log(1/r)$ for small $r$ by
$\ell_Z\ge16^{-9l}$. The [suffix replacement](../2026-12-28-tangent/renewal.md#1-separate-a-suffix-of-the-path)
has error $O(2^{-9l})$ times the Lipschitz norm, using
$\sum_Z\ell_Z^\delta\ll1$ on the primitive graph and
the same scale-band count. Its (8) is unchanged. Apply
(9) above to the intervening paths. The residue is independent
of scale, and reversing the sign of the test interchanges
the two equal parity factors. This gives the two comparisons
(7) with a power error.

The [uniform smoothing argument](../2026-12-28-tangent/smooth.md)
uses (3), (5), (6), and the uniform derivative bounds on
the two separate summands of $Z_r$. These bounds follow
from $\ell_U,\ell_V\asymp r$ on the support of the cutoff.
The four-letter lookahead is fixed by the $2l$-digit
prefixes in its high-frequency step. Thus its (10)
holds also here without a restriction comparing frequency
and scale. Now [the identification and convergence proof](../2026-12-28-tangent/limit.md)
uses just (7), (10), uniform local mass, $P>1$ and a lower
increment of order $r^P$, all established above. This
gives the claimed common positive coefficient, power
remainder in $L^p$ and its (14) for all increments outside
a set $E_r\subset[-1,1]$ with
$\mathcal H^\tau_\infty(E_r)=O(r^\kappa)$ for some $\tau<1$,
$\kappa>0$. The [coefficient formula](../2026-12-28-tangent/coefficient.md)
also applies, using the new decorated graph, entries,
eight past positions, four-digit test, and $9l$ suffixes.
The proof there needs both pasts infinite, which follows
from the run bounds.

In particular, in scaled coordinates on $1/2\le|u|\le1$
every point outside $E_r$ has $d'(q+ru)>0$ for small $r$.
Such points belong to the [pressure support](../2026-12-28-components/README.md)
$S\subset L\subset M$. Sum the scaled exceptional covers
for $r,r/2,\ldots$ and rescale to $[-1,1]$. The total cost
is $O(\sum_{k\ge0}2^{-k\tau}(2^{-k}r)^\kappa)=O(r^\kappa)$.
The point 0 itself corresponds to a point of $S$ by
the two-sided bounds. In physical coordinates the length
of $[q-r,q+r]\setminus S$ is therefore $O(r^{1+\kappa})$,
reducing $\kappa$ if necessary. This leaves open the
vanishing of that length on a whole neighborhood.
