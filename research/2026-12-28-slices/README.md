# Gap counts, power density and the dimensions of marked fibers

28 December 2026. Base `e5b865a7d7460e6ad0ab802131e46a21d47df002`,
upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` unchanged.
The results here are about **points of the spectra**. They do not
rule out a gap in the proposed Berstein interval.

Use the classical spectra, $I=(4.082,4.52173)$ and any compact
subinterval $J$ of $I$, in particular $J=[4.1,4.52]$. For a bilateral
digit sequence $a$ put
$$
 x=[0;a_{-1},a_{-2},\ldots],\qquad y=[0;a_1,a_2,\ldots],
 \qquad h_0=a_0+x+y,
$$
with $h_i$ given by shifting. Put $H=\sup_i h_i$, $X_t=\{H\le t\}$
and let $d(t)$ be the Hausdorff dimension of the one-sided
continued-fraction projection of $X_t$. Write $S$ for the set where
$d$ is nonconstant in every neighborhood. On $I$,
$S\subset L\subset M$ by the [principal component argument](../2026-12-28-components/support.md).
Take the following fibers in the plane, using either the maximum
or Euclidean norm.
$$
 F_t=\{(x,y): h_0=H=t\},\qquad
 F_t^{*}=\{(x,y): h_0=t>\sup_{i\ne0}h_i\}.
$$
The center digit is allowed to vary. The strict inequality in the
second definition requires a **uniform gap to all other sites of that
word**. It need not be uniform over that fiber.

## Number and total length of gaps

For $E=L,M$ or $S$, let $U$ range over the complementary
intervals of $E$ in $J$. There exists $\eta>0$ such that
$$
    \#\{U:|U|\ge r\}=O(r^{-1+\eta}),\qquad
                    \sum_{|U|\le r}|U|=O(r^\eta).
$$
In particular $\sum_U |U|^{1-\eta'}<\infty$ for $0<\eta'<\eta$.
The [single-scale proof](gaps.md) controls the number of cells
with substantial missing measure at **each** resolution.
It also gives exponential convergence in measure of finite
outer graph tests as the window radius grows. The exponents are
existential and do not yet give numerical improvements to the
[explicit gap bounds](../2026-12-28-mesh/README.md).

## Density and slices

1. For some $\kappa>0$ and $s<1$, except for a subset of $J\cap M$
   of Hausdorff dimension at most $s$, one has
   $$
   |[t-r,t+r]\setminus S|=O_t(r^{1+\kappa})\qquad(r\downarrow0).
   $$
   In particular the same is true with $L$ or $M$ in place of $S$.
   The assertion concerns **all sufficiently small scales**.
2. For every $\epsilon>0$, outside a subset of $J\cap M$ of Hausdorff
   dimension strictly below 1,
   $$
   2d(t)-1-\epsilon\ \le\ \dim_H F_t^{*}\ \le\
   \overline{\dim}_{B} F_t\ \le\ 2d(t)-1+\epsilon.
   $$
   Thus for Lebesgue almost every $t\in J\cap M$, both fibers have
   Hausdorff, packing and box dimensions **exactly $2d(t)-1$**.
   The exceptional dimension bound may depend on $\epsilon$.
3. More precisely, at a fixed positive tolerance, up to an exceptional
   set of Hausdorff dimension strictly below 1, $J\cap M$ is covered
   by countably many compact subsets of $S$ on which the **lower**
   bound in 2 holds everywhere. Each compact set $K$ has positive
   measure and in its convex hull its complementary intervals $U$
   satisfy
   $$
                      \sum_U |U|^{s_0}<\infty
   $$
   for a common $s_0<1$. At the typical points of 1, one can use
   a single such $K$ in place of $S$ (with exponents chosen for
   the tolerance). Each $K$ can use a fixed central word, two fixed
   lists of allowed blocks, and a uniform positive gap at all
   noncentral positions.

For the [eventually binary subfamily](binary.md), the almost-everywhere
Hausdorff and packing dimensions are $2\dim_H C_2-1$, with $C_2$
the full binary continued-fraction Cantor set. This subfamily
is nonempty off a set of Markov values of dimension less than one.
The same counting argument gives a uniform power bound on the
number of gaps of smooth sums $f(C_2)+g(C_2)$ with bounded
distortion as specified there.

The last conclusion about a fixed $K$ is local to each such point.
It implies power density even for the heights with the stated large
strict fibers. The upper bound in 2 also holds for the number of
$r$-boxes meeting the two-arm projection of
$\{t-r\le h_0\le H\le t+r\}$, in the sense of the upper exponent as
$r\downarrow0$. It permits both heights and ceilings to vary.

A positive-measure set with summable powers of gap lengths can still
have empty interior. These results neither classify an individual
height such as $4.1$ nor prove that $M$ has full measure in $J$.
In particular the exceptional set in 1 is **inside** $M$. The gap
estimates above do not determine whether $J\setminus M$ is empty.

## Structure of the proof

* [Two movable tails and a fixed maximum](marked.md). At a stopping
  scale either both arms have strict interpolations or the number of
  possibilities drops. After interpolation one of boundedly many
  positions can be made the unique maximum on a product of cylinders.
  The two free tails can come from a finite subsystem with dimension
  close to $d(t)$. This also proves the upper bound in 2.
* [Uniform smoothing](renewal.md). The law of a normalized height
  has an integrable density with a power modulus under translations
  in $L^1$. We need the same bound again after restricting both arms
  to comparable cylinders and rescaling.
* [A compact set of good slices](compact.md). Choose intervals by
  the first failure of dyadic inequalities. The rejected intervals
  are small in a sum of powers strictly below one. On the remaining
  set, the measures obtained by restricting to a height interval
  and dividing by its width have limits on cylinders. Their large
  concentrations can be discarded at a summable cost.
* [Counting restarts](tree.md). Each successful double interpolation
  gives a chance to use the preceding compact set. To bound the
  dimension of the points missing all these sets, charge a failed
  attempt by the **whole time up to its first failure**, including
  all interpolation scales skipped in the meantime. Then sum over
  the stopping intervals. This step permits a uniform loss in
  dimension even if an attempt fails very late.

[Sources and checks](checks.md). No assumption of absolute continuity
of the arm-dimension Stieltjes measure, or of a continuous density for
a Cantor convolution, is used.
