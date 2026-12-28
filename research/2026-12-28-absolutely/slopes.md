# Concentration of derivatives at finite length

We use the [word bounds](words.md), with $D=11/20$ and
$c=\lceil\log_2 C_A\rceil$, and fix
$$
        \beta=(10000 c)^{-1},\qquad R=2^n.
$$
For $l\ge n/(2c)$, $1\le H\le R^{2\beta}$ and any $z\in[0,1]$,
the **positive** distribution of
$$
                -\log|F_p'(z)|=2\log Q_p+2\log(1+r_p z)
$$
over $p\in\mathcal V_l(t)$ with weights $w_t(p)$ gives mass
$\le C/H$ to every interval of length $1/H$, uniformly also in $t$.
The same estimate applies to signed slopes $F'_p(z)/\delta$ in
a fixed absolute range $0<c_1\le|F'_p(z)|/\delta\le c_2$ for
any $\delta>0$, by taking logs on each sign.

This is the finite paired oscillation argument of
[PR 132, oscillation.md](https://github.com/K-Yamada-2002/Berstein/blob/c171e27885395a2f070b958e0f447074af4b316b/research/2026-12-25-revisable/periodic/oscillation.md).
We include the proof for the larger word sets, the varying terminal
argument and our scale parameters. The estimate does not assume
a spectral gap for a transfer operator.

Split a word of length $l$ into $64$ successive triples of blocks
$U_i V_i W_i$ of nearly equal lengths (the 192 lengths differ by
at most 1). Each length is at least $m=\lfloor l/192\rfloor$,
which is $\ge n/(500c)$ for large $n$. For an **upper bound
on interval mass**, dominate by the distribution obtained by
choosing all blocks independently in their respective minimum-test
families with product weights. This uses factoriality and the
upper product bound. The independent distribution has bounded
mass by (1). We only apply Fourier cancellation to that distribution.

Expand $2\log Q_p$ by the continuant product identity, one block at
a time. In a join of a prefix ending in $B$ to the next block $E$,
replace the reversed prefix value by $r_B$, with error $O(2^{-m})$.
Do the same at the last block for the terminal term. The total
error is $O(2^{-m})$. After fixing the $W_i$, the resulting sum
has a constant term and 64 independent terms of the form
$$
       f_i(U_i)+g_i(V_i)+2\log(1+r_{U_i} x_{V_i}).
$$
For $1\le|\tau|\le H$, each term's characteristic function
(using unnormalized weights) is $O(|\tau|^{-1/40})$.

Indeed absorb the two separate phases into complex measures on
$r_{U_i}$ and $x_{V_i}$. Their total variations satisfy (2) of
the word bounds. Smooth each at scale $\Delta=|\tau|^{-1-1/40}$
by a compactly supported smooth probability kernel, for $|\tau|$
large. We have $\Delta\ge2^{1-m}$. The error in the integral of
$\exp(2i\tau\log(1+xy))$ is $O(|\tau|\Delta)$ by the mean value
bound. Each smoothed measure has density with $L^1$ norm $O(1)$,
supremum $O(\Delta^{D-1})$ and $L^2$ norm $O(\Delta^{(D-1)/2})$.
The oscillatory kernel with smooth cutoff equal to 1 on a small
neighborhood of $[0,1]^2$, supported in $(-.1,1.1)^2$, has
$L^2$ operator norm $O(|\tau|^{-1/2})$. In fact the phase
difference in its product with the adjoint has $y$-derivative
$$
             \frac{2(x-x')}{(1+xy)(1+x'y)}.
$$
Two integrations by parts, or the trivial bound near the diagonal,
give $O((1+|\tau|\,|x-x'|)^{-2})$ for the product kernel.
Integrate in either variable and use the Schur bound. Hence the
smoothed expression is $O(|\tau|^{-1/2}\Delta^{D-1})$,
with $1/2-(1+1/40)(1-D)=.03875>1/40$.

Multiply over the 64 pairs and sum the fixed blocks by (1).
The approximate expression has Fourier transform bounded by
$C(1+|\tau|)^{-64/40}$ up to $H$. Its integral in absolute
value on that frequency interval is bounded. The discarded
phase-variable error is $O(2^{-m})=o(1/H)$ uniformly as $n$
grows, so just enlarge the test interval by a constant factor.
A constant times $(\sin(x/2)/(x/2))^2$ majorizes the unit
interval centered at zero and has transform supported on $[-1,1]$
with the angular frequency convention. Rescale and use Fourier
inversion on a bounded number of intervals of length $1/H$.
This gives the claimed $C/H$. Bounded $n$ is absorbed by (1).


## An extra smooth map

For any $C^2$ map $f$ on $[0,1]$ with absolute derivative bounded
above and below by fixed positive constants and with bounded
second derivative, the estimate applies also to
$(f\circ F_p)'(z)/\delta$. Indeed the additional log term
$-\log|f'(F_p(z))|$ differs by $O(2^{-m})$ from
$-\log|f'(x_{U_1})|$, a function only of the first block.
This changes just one of the unit-modulus factors in the proof.
Uniformity allows arbitrary translations of $f$.
