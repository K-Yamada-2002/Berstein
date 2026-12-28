# Counting pairs of arms down to every width

Fix the setting of [the statement](README.md), $x=\pi(y)$.
For a window $[a,b]$ of width $w$ containing $x$, let
$\mathcal A_{a,b}$ be all pairs of outward fractional arms of
sequences in $X_b$ with a designated site of height in $[a,b]$.
Let $\mathcal P_{a,b}$ be the subset obtained from periodic
witnesses having a unique maximum in one least period at that
site, strictly in $(a,b)$. Let $N_w$ denote covering number
by balls of radius $w$ in the max norm.

After enlarging the exceptional cover of [the all-width proof](scales.md),
still with $\tau<1,\eta>0$ and cost $O(r^\eta)$ in normalized
coordinates, one has simultaneously for **every** such window
of width $0<w\le r$
$$
 N_w(\mathcal P_{a,b})\asymp N_w(\mathcal A_{a,b})
           \asymp r^{-\delta}(w/r)^{1-2d(x)} .                 \tag{12}
$$
Note the exponent $d(x)$ at the moving base point. Replacing
it by $s$ would lose uniformity when $w$ is arbitrarily small.

## Lower bound

For $w=4r\epsilon_N$, $N\ge n_0$ and $x$ an endpoint, the
proof of [(6)](pressure.md) gives a supply of markers of total
weight $\gg r^P\epsilon_N$ at exponent $d(a)$. Repeat each
periodically. In a radius-$w$ ball there are boundedly many
choices of the two prefix words $(U,V)$ in the inner family,
since $w\le r$ and the ternary prefixes have scales comparable
to $r$. For any such choice all remaining terminal arguments
in an arm lie in an interval of length $O(\epsilon_N)$ after
undoing its prefix. Replacing them by the finite word values
shifts them by $O(2^{-16N})$. The interval mass estimate gives
an upper bound on the total marker weight in the ball
$$
                  \ll r^{2s}\epsilon_N^{2d(a)}.
$$
This argument counts recipes, so no additional distinctness
of the periodic tails is assumed. Dividing proves the lower bound
since $\epsilon_N^{d(a)-d(x)}\asymp1$ by Hölder continuity at
distance $O(r\epsilon_N)$.

## Upper bound

Use the outer family at $r$. Choose a large fixed $K$ so that
cutting off each residual arm at its first scale $\le\epsilon_N/K$
changes the full scaled output by at most $\epsilon_N$ in total.
Indeed each derivative of $G_{UV}$ is bounded by a fixed constant.
Each individual full cylinder has diameter at most $w$.
For a sequence in $\mathcal A_{a,b}$ the two cut residual words
pass the $--$ test at $b$. Their scales are in
$[\epsilon_N/(25K),\epsilon_N/K]$. Choose the cutoff $\chi$ in
[the scale estimate](bands.md) at least 1 over the log ratios
of this band to $\epsilon_N$.

Let $C_{n,N}(z,u)$ have exactly the definition of $B^-_{n,M}$
in [the pressure proof](pressure.md), replacing both measures
by $\lambda_{u,N}$ from the scale estimate. Use $\phi^-$
supported on $[-5,5]$. For $N\ge n_0$ and
$$
         |z-y|\le2\epsilon_N,\qquad |u-x|\le4r\epsilon_N
$$
we claim $C_{N,N}(z,u)\ll1$ outside the enlarged cover.
Indeed put $n_*=\max(n_0,\lfloor N/(32c)\rfloor)$ with $c=5$
as in that estimate. If $n_*=n_0$, the prefix count (2) and
bounded masses give $C_{n_*,N}(z,u)\ll1$. If $n_*>n_0$,
each residual word in the band has at least $16n_*$ digits
for large $N$. Truncate to those first $16n_*$ digits. For
each truncation the total weight is bounded by a constant
times its own weight by the scale sum bound applied to the
remaining band. Every truncated word passes $--$ at $u$,
and this changes the output by $O(2^{-16n_*})$ in scaled
coordinates. Consequently
$$
         C_{n_*,N}(z,u)\ll B^-_{n_*-1,16n_*}(z,u)\ll1 .
$$
The first inequality uses the majorant on $[-4,4]$ at the
doubled width. The second is exactly the coarse comparison
and telescoping in [the all-width proof](scales.md), eligible
for the present $z,u$ even when they do not specify a midpoint
and endpoint.

For $n_*<n\le N$ apply (10) to the differences between
$C_{n,N}$ and $C_{n-1,N}$, with
$\psi=\phi^--(\phi^-)_{1/2}$. Here $n\le N\le64cn$.
Sum over the prefix pairs as for (7). This gives cell
suprema of $L^1$ norm $O(2^{-\gamma_1 n})$, simultaneously
for all such $N$. Discard cells exceeding $(n-n_0)^{-2}$.
The same count as after (8) pays $O(r^{\eta'})$ in content
of some exponent $\tau'<1$. Take the larger content exponent
and smaller power saving for the combined exceptional cover.
Telescoping proves the claim.

In an endpoint window $w=4r\epsilon_N$, take $z$ corresponding
to its midpoint and $u=b$. Every pair of cut words described
above is counted by the kernel since $2\epsilon_N+\epsilon_N
\le4\epsilon_N$. Thus the number of prefix and residual word
choices is at most
$$
          C\,r^{-\delta}\epsilon_N^{1-2d(u)} C_{N,N}(z,u).
$$
Each gives at most one ball of the required radius. Again
$\epsilon_N^{d(u)-d(x)}\asymp1$. The estimate works also for
a window adjacent to $x$ tested under a larger cap $u$ within
$4r\epsilon_N$ of $x$, provided the marked height lies in
the window.

## All windows

For $w\le4r\epsilon_{n_0}$ upper bound both sides of $x$ by
adjacent dyadic endpoint windows of the next larger or equal
width with cap $u=b$. For the lower bound use a dyadic window
inside the longer side, of width at least $w/4$. Changing
covering radius by a bounded factor changes the counts by at
most a bounded factor in the plane. For the larger widths use
[the short-window theorem](../../theory/verified/short-window-410.md),
expanding the window slightly for the upper bound if the
left endpoint is included. Its outer radius is comparable to
$r$ and $|\log(w/r)|=O(\log(1/r))$, which permits the replacement
of $s$ by $d(x)$. This proves (12).

In particular the exact marked fiber at a good $x$ has
upper box dimension at most $2d(x)-1$, with finite upper
Minkowski content in this dimension. The periodic lower
bound counts a shrinking **neighborhood** of the fiber and
does not itself prove a lower bound on the exact fiber.
