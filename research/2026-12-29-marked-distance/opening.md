
# A full interval with the sharp exponent and a remote ceiling

Take $q,\Gamma,A$ as in [the two-ended estimate](collar.md).
There are constants $c,C>0$ such that **for every** $p\in\Gamma$
and sufficiently small $D>0$, every
$$
                         |t-q|\le cD
$$
is realized as a central height with both arm fractions within $CD$
of $p$. The new words have the following further properties.

* Both arms agree with the original through stops at scales
  comparable to $D$.
* Up to cuts at scales still comparable to $D$, every noncentral
  height is $\le A-c\sqrt D$.
* Beyond the cuts every height is $\le b$, where we can use the
  [window bound](../2026-12-29-window/README.md)
  $b=4.31155236042604834\ldots$.

In particular if $Q_N$ is the larger of the two continuants at
length $N$, take $D=c'Q_N^{-2}$ with $c'$ sufficiently small.
The interval radius is then a constant times $Q_N^{-2}$, we
preserve the first $N$ digits on **both** arms and keep every
one of those competitors below $A-c''/Q_N$. The exponent 2
cannot be lowered uniformly, even if we remove all competitor
bounds. Take a paired path eventually following the binary loop
in [the proof of (1)](collar.md). Its continuants at equal
lengths are comparable since the two loop lengths agree and
the scales at paired steps are comparable. Both arm cylinders
at depth $N$ have diameter $O(Q_N^{-2})$ there.

The remote ceiling exceeds $q$. Thus the interval here concerns
the central observable. It does not prove interiority in either
spectrum. See [the strict version with exceptions](tuning.md).

## Inserting the two wings

Use exactly the two independent cuts of [the proof of (1)](collar.md),
ending in `22` with a run of at least 100 binary digits. Keep
everything through these cuts. Put $o=16$ with no additional
restriction pending in the window graph. Append independent
infinite paths from $o$, i.e. tails in $K_o$.

For each of these paths **all** heights in that appended part
are bounded by $b$, even though the prefixes need not be allowed
in the window graph. To see this, copy the last 50 digits through
the cut after the test entrance `111111` and use `1231` with
an allowed continuation on the other side of the test center.
In that copy, choose consecutive `11` before the last two digits.
Change one of these 1s to 2, or instead the other one, giving
two comparison pasts. In the inward direction the first
disagreements have opposite parity. The real inward fraction
at the cut is bracketed by the two test fractions by separation
of the first-digit images, and this persists at each later site
by monotonicity. Both comparisons can be followed by the identical
new path. Indeed from state 1 every binary continuation is
possible and `22` puts it at $o$, as checked in
[cycles.py](cycles.py). The noncentral estimate at the test
entrance applies to either comparison with any allowed opposite
continuation. This proves the bound beyond the cuts. Before them
use (1).

## The center

Write $U,V$ for the two fixed arms through the cuts. The center
on $K_o^2$ is
$$
                3+F_U(x)+F_V(y)
                  = T+a p_r(x)+b' p_s(y),\qquad
                |a|=\ell_U,\quad |b'|=\ell_V.
$$
Here $p_r(x)=x/(1+rx)$, $r,s\in[0,1]$, and
$|a|,|b'|\asymp D$. Continuing on the same two binary loops
gives a point with height exactly $q$. Neither periodic tail is
eventually alternating. By the
[binary interior criterion](../2026-12-29-fiber-cut/binary.md),
$q$ is a stable interior point for this projection of $K_o^2$.
This uses the [start from long histories](../2026-12-29-twos/argument.md)
and the full supplemental cover for the chosen graph.

The size in units of $D$ is uniform. Divide the centered function
by $D$. The coefficients and shapes range over a compact set
disjoint from the zero coefficients and only finitely many
tail pairs are used. For each parameter the level of the indicated
binary pair lies in a fixed open interval still covered for all
parameters in some neighborhood. Shrink the neighborhood so this
moving level stays in the middle half of that interval. A finite
subcover gives the desired radius, even with sufficiently small
perturbations of the normalized coefficients, shapes and constant.
Other heights are evaluated with the original digit maps.

## A Lipschitz error at the center

If one accepts the weaker remote bound $B=6\sqrt{1495}/53$,
the same sharp exponent and the same $A-c\sqrt D$ margin hold
for the central observable $3+x+y+e(x,y)$ on the **original**
arm fractions, where
$$
                 \|e\|_\infty\le c D,\qquad
                 \operatorname{Lip}(e)\le c.
$$
Indeed first take the binary-loop point before inserting new
tails. It is itself in $\Gamma$. Apply the earlier
[local mobility argument](../2026-12-28-boundary-fibers/applications.md#regularity-at-every-marked-point)
at this new point at scale $c_0D$, before the estimate there
for the first $N$ competitors. It realizes an interval of radius
$\gg c_0D$ with the stated type of errors and the bound $B$,
moving the arm fractions by $O(c_0D)$. For small fixed $c_0$
the move preserves all digits through the cuts on both arms
by the separation estimate. Hence (1) still applies. This
improves the earlier exponent 4 at the sharp secondary bound.
