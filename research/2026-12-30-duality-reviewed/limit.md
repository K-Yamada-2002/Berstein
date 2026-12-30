# One number from a single addition problem

Use an ordinary symmetric language of
[the one-test theorem](balance.md#one-test-for-a-symmetric-language).
Write $K_i$ for tails, $R_i$ for realizable pasts. Let $b(S)$
denote longest component length and $S^\delta$ the closed
$\delta$-neighborhood as in [the tangent test](width.md).
The sign in the finite experiment may be chosen once and for
all. For example one need only use addition.

Start both arms at the state $o$ after all twos. For an integer
$N\ge2$ take **all** paths $U$ stopped when the continuant
$q_U$ first reaches or exceeds $N$. Denote the cylinder value set
by $E_U=F_U K_i$, where $i$ is its end state. For either sign define
$$
       m_\pm(N,\delta)=
       \min_{U,V} N^2 b\big((E_U\pm E_V)^{\delta/N^2}\big).
                                                               \tag{11}
$$
The normalization here is by the original scale $N^{-2}$,
not the diameter of one cylinder.

**Theorem.** For any $\delta_N\to0$ with $\delta_N\ge 2/N^2$ for
all large $N$, both numbers in (11) converge to the same limit
$$
 b_*=\inf b\big(a\,p_r(K_i)+e\,b\,p_s(K_j)\big),                \tag{12}
$$
where $i,j$ run over all vertices, $r\in R_i,\ s\in R_j$,
$r^2\le a\le1,\ s^2\le b\le1,\ e=\pm1$. In (12) $b$ inside
the argument is a scalar. The infimum need not be treated as
a minimum. In particular this formula holds along $N=2^n$
with $\delta_N=1/N$ eventually. At each $N$ it only asks about
components at finite precision.

We have $b_*>0$ **if and only if (H) holds**. In the affirmative
case even (11) at zero padding is bounded away from zero, uniformly
over $N$. In the negative case the limit is zero for every choice
$\delta_N\downarrow0$, including zero.

## Lower comparison

Write $c_U$ for the previous continuant, and $u=N/q_U$.
Up to translation, $N^2 E_U$ equals
$\det[U]\,u^2p_{c_U/q_U}(K_i)$ by
[(9)](width.md#basic-scales). Use the all-2 past $\rho=\sqrt2-1$
at the start and read $U$ to get a realizable past $r$ at $i$.
Formula (4) of [the duality proof](balance.md) gives
$$
 |r-c_U/q_U|\le q_U^{-2},\qquad
 q_U r\le c_U+q_U^{-1}< N .
$$
The last strict inequality uses integrality, including that of
$N$. Thus the desired coefficient $u^2$ is allowed at $r$.
Changing the shape moves all points by at most $1/N^2$ on this
scale since $|\partial_r p_r(x)|\le1$. Carry out the same
operation on $V$, and if needed reflect both sets. The expansion
by $\delta_N$ includes the resulting member of (12), giving
$m_\pm(N,\delta_N)\ge b_*$.

## Approximation of any of the limiting parameters

First impose the strict inequalities $r^2<a<1,\ s^2<b<1$.
The following construction works for **every sufficiently large
integer** $N$ with any fixed tolerance. We can realize simultaneously
$$
    c_U/q_U\approx r,\qquad q_U/N\approx 1/\sqrt a ,
$$
with either prescribed determinant sign and end state $i$.
Take a fixed final path into $i$ long enough to force the shape
at the end, using the prescribed infinite past backwards. Prepend
a connector from $o$ to the 1 loop, repetitions of that loop, a
connector to the 2 loop, repetitions there, then a fixed connector
to the final path. Fix the parity of one repetition count and
make the other even. The denominator is asymptotic to
$C\lambda_1^{2m}\lambda_2^{2l}$ with $C>0$ by the positive
matrix calculation in [the proof of (3)](balance.md#transport-on-actual-paths).
The net argument of (6) there lets the two counts be arbitrarily
large while achieving the required relative tolerance for
all sufficiently large $N$. Now the strict inequalities force
$c_U<N<q_U$ for small enough tolerance, so this really is a
stopped word. Do the same independently for $V$, using the
two signs so that (11), up to reflection, approaches the sign $e$
in (12). For boundary coefficients take interior ones approaching
them and then a diagonal choice of tolerances and thresholds.
For each fixed target this gives an approximating pair for
every sufficiently large $N$ with errors tending to zero.

After translation and possible reflection the compact sums enlarged
by $\delta_N$ in the scaled coordinates converge to the chosen sum
in (12). Longest component length is upper semicontinuous in
Hausdorff distance by taking limits of intervals. Consequently
the upper limit of (11) is at most (12), even for $\delta_N=0$.
This proves the limit assertion and the extra conclusion when
$b_*=0$.

## Equivalence

If (H) holds, the real transport proof gives a uniform positive
lower bound for $b$ in (12) by compactness, including if shapes
are allowed to range over the whole of $[0,1]$ and the two
positive coefficients belong to $[1/16,1]$. This also bounds
(11) at zero padding since $q_U\le4N$.

If $b_*>0$, set $a=4/5$ and take $b$ close to $4/5$. These
coefficients are allowed at **all** realizable shapes, since
$r,s\le4/5$. Dividing by $a$ gives a nondegenerate interval
for each pair of realizable shapes and every ratio close to 1,
possibly changing that interval at each triple. The nonmeagre
version of the one-test theorem gives (H).

The same proof shows that any fixed vertex pair with
$r,s$ in a nonempty relatively open product of past sets and
$a,b$ in nondegenerate open subintervals of $(16/25,1)$, with
just one sign, gives an equivalent positivity test in (12).
The set of ratios contains an open interval. In particular if
(H) fails one can take an actual empty-interior target there.

## Narrowest individual member in cp35

At one vertex let $x<y$ be the endpoints of its tail hull.
The minimum of $a(p_r(y)-p_r(x))$ is attained at $a=r^2$
and at the **smallest** possible past $r$. Indeed
$$
        r^2(p_r(y)-p_r(x))=
               \frac{r}{1+ry}\frac{r}{1+rx}(y-x)
$$
is increasing. Each minimum past exists. The
[integer enclosures](https://github.com/K-Yamada-2002/Berstein/blob/7e71e208e583f62939ff9da9588a8bcbe26754d9/research/2026-12-30-duality/forced.py) give, over all 128 vertices,
a unique narrowest choice of vertex, state 100 in
[the suffix numbering used here](https://github.com/K-Yamada-2002/Berstein/blob/7e71e208e583f62939ff9da9588a8bcbe26754d9/research/2026-12-29-diagonal/threshold.py).
It forces `13` on entry before reaching 54. The diameter lies
in $[0.0007221092900790,0.0007221092900794]$. All others have
diameter at least $0.0015148776972060$. This is a minimum of
**one** hull, without optimizing the component length after addition.

Write $Y=r^2p_r(K_{100})$ for this choice. The last row at
each sign in [the calculation](critical.txt) implies
$$
 \begin{aligned}
  b((Y+Y)^{2^{-29}})&\in[0.000324453104,0.000324453105],\\
  b((Y-Y)^{2^{-29}})&\in[0.000363627078,0.000363627079].
 \end{aligned}
$$
Consequently $0\le b_*\le0.000324453105$ without any assumption
on (H). These upper bounds use a **single** limiting pair.
A positive lower bound for the expanded set at one nonzero
resolution gives none for the unexpanded set.
