# Two elementary tests of the simple-end condition

Here the graphs are imposed subshifts on $1,2,3$. They are
not presentations of a classical sublevel. Positive inclusions
pass to the classical spectra. Exclusions in these graphs are
only relative. Use [the finite formula](finite.md) with $a=4.1$.

## A simple end can force the supremum

Require that every 3 be followed by `13`. The only cyclic
components are the full binary shift and the period `13`.
There are paths from the former to the latter. Every path
visiting 3 has a periodic right end of maximum $\sqrt{21}$,
which is also the maximum on the full ternary shift. Indeed
the largest arm is $[0;\overline{13}]=(\sqrt{21}-3)/2$ by
alternating order. Thus $M_Y$ above the cut is a singleton
despite free binary pasts, and at equality the two arms are
both forced. In (2) the pair of different components fails
the strict test at its simple end.

## A finite crossing can free one entire arm

Now require that each 3 be followed by 3 or by `1133`, and
each `33` by 3. The components are the full binary shift and
the period 3. Apart from these two components, the left ray
is binary, then we see $3^\infty$ or $3113^\infty$.
Write $K_2$ for the binary CF set, whose hull is
$[(\sqrt3-1)/2,\sqrt3-1]$ by alternating order, and
$z=(\sqrt{13}-3)/2=[0;\overline3]$. The direct entrance gives
at most $3+\sqrt3-1+z<4.1$ at the first 3. In the second case
the height at the first 3 is
$$
                    3+\frac{1+z}{2+z}+x,\qquad x\in K_2 .
$$
All later 3s have height at most $3+2/3+z<4$, since their
inward arms start with `11` or 3. A binary position has
height below 4. If $x$ begins with 2 the displayed height
is below 4, and if it begins with 1 it is between
$4.14309172327896$ and $4.29779226165822$.

Thus $M_Y$ above the cut is exactly
$$
                 3+\frac{1+z}{2+z}+F_1(K_2)
$$
with all maxima strict at the first 3, and $L_Y$ there is
empty. This is a bi-Lipschitz image of $K_2$, in agreement
with the eligible pair in (2). All these values also belong
to the [classical set $R$](target.md), by making the left end
eventually 2 farther out. These observations say nothing
about whether the same values have other realizations in
the classical $L$.

## Checks and scope

30 December 2026 UTC. Base `442cd4f374b579f0eb48222303e4796027df8729`,
upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` unchanged.
A decimal evaluation of the second example was used in preparing
the bounds. [audit.py](audit.py) checks them independently by
integer square roots at denominator $10^{24}$ and rational
arithmetic. It checks the two recorded maxima of the previous
pressure proof, all 18 range endpoints and the rational margins
in (17). The older result and its checker are pinned by hash.
It does not rerun the pressure search or certify the analytical
proofs. From the repository root, the following completed with
exit 0, .02 user and .02 system CPU seconds under the stated cap.

```sh
(ulimit -t 4
 /usr/bin/time -p python3 -BS research/2026-12-30-local-dimension/audit.py)
```

```text
costs 999999994 999998794 adjusted upper bound 1999999988/1999999991
exponents 799999999/20000000000 1599999999/40000000000
crossing between 4.14309172327896 and 4.29779226165822
```

The graph and limit results use the two external projection
inputs identified in [products.md](products.md#dimensions-and-external-inputs)
only for the lower bound on dimensions of height images with
two free arms. The [target conclusions](target.md) also use the
prior recorded pressure and support bounds, and the [low-block
conclusions](returns.md) use the earlier parity result.
The next question is whether the required one-ended approximations
exist throughout $J$, or at least on a dense subset. The formulas
give no positive minimum on the unknown levels.

## Independent rerun of the inherited costs

In addition to the small audit above, we rebuilt the inherited
checker using Apple Clang 21.0.0. Its entire output agreed
byte for byte, exit 0. CPU seconds were .35+.34 to build and
60.15+.33 to execute. A first build attempt using `g++-14`
without an SDK selection failed in the host C library headers
(.16+.13 under a 10-second limit). No result relies on that
attempt.

```sh
set -eo pipefail
sb=research/2026-12-28-split-bounds
odw=work/dim-local
mkdir -p "$odw"
(ulimit -t 10
 /usr/bin/time -p clang++ -std=c++17 -O3 -Wall -Wextra "$sb/check.cpp" -o "$odw/pressure")
(ulimit -t 108
 /usr/bin/time -p "$odw/pressure" >"$odw/replayed")
diff -u "$sb/result.txt" "$odw/replayed"
```
