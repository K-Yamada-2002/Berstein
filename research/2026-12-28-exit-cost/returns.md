# Which stationary components can be used with exits?

Here are details of the limiting argument. The two-sided
sequence below indexes **cuts in the rational graph**, not
the positions in a digit sequence. All references to (3)–(6)
are to [the samples](samples.md), and (7) to
[the length inequality](lengths.md).

## 1. Keep the future margins from the finite words

Choose one of the $M$ representatives uniformly, then a uniform
cut $0\le j<b$. As in the
[stationary entropy argument](../2026-12-28-rational-dimension/entropy.md)
record from this cut the whole string of observations, with
fixed padding outside the range. At each cut record

* the next graph edge $E_j$ and its conditional law $p_j$ in
  the uniform word sample given the prefix through the cut,
* the increment $A_j$ and the completed margin $d_{j+1}$,
* both **sample** margins $U_j,V_j$.

All coordinates range over compact spaces. A subsequential
weak limit $\mu$ is stationary since the two boundary errors
are $O(1/b)$. In the limit use $Z_0=0$, $Z_{j+1}-Z_j=A_j$;
$d_i$ is the margin recorded at cut $i-1$. Graph incidence,
the increment bounds in (4) and
$$
 U_j\le d_i e^{Z_j-Z_i}\quad(i\le j),\qquad
 V_j\le d_i e^{Z_i-Z_j}\quad(i>j)
$$
pass by finite closed tests. Write $\mathcal H(p)$ for Shannon
entropy in nats and $\bar H,\bar A$ for the invariant Birkhoff
averages of $\mathcal H(p_0),A_0$. By the chain rule, (4) and (6),
$$
   \int\bar H\,d\mu\ge(\alpha+s\theta)\int\bar A\,d\mu,\qquad
               c_0\le \bar A\le B\quad\text{a.s.}               \tag{8}
$$
Indeed the finite averages have integrals $\log M/b$
and $(L+o(L))/b$ respectively.

On $\{\bar H>0\}$ one has $U_0>0$ almost surely.
To check the only change from the cited argument, at all
sites $i\le b$ the height $b_i$ on the projected exact path
satisfies
$$
      d_i\le D_i:=q-b_i+C_2 r e^{z_i}
                         \le d_i+2C_2 r e^{z_i}.
$$
This uses common digits and inversion of the prefix, as in
[the projection estimate](../2026-12-28-rational-dimension/coordinates.md).
Replacing $d_i$ by $D_i$ in $U_j$ increases it by at most
$2C_2 r e^{z_j}\le 2C_2e^{-\sqrt L}$.
Thus for fixed $K$ and large $L$, $U_j<e^{-K}$ implies
the projected minimum is below $e^{-(K-1)}$.
Given the prefix, on this event the next
$\lfloor c_3(K-1)\rfloor$ edges have at most four possibilities
for small enough $c_3>0$ whenever they are available,
by [monotonicity on the exact line](../2026-12-28-rational-dimension/coordinates.md#2-earlier-constraints-almost-at-equality).
The proof by conditional information and the martingale
bound (9) in [the entropy argument](../2026-12-28-rational-dimension/entropy.md)
now applies unchanged. The conditional law in the limit uses
only the preceding edges and the laws through the current cut.
Neither of the margins is included in this conditioning.

In particular on $\{\bar H>0\}$ almost surely
$$
                       \inf_{i>0}d_i e^{Z_i}>0                 \tag{9}
$$
by the [positive frequency proof](../2026-12-28-rational-dimension/entropy.md#3-the-normalized-margin-to-the-future-is-also-positive)
applied to $U$. This **intrinsic** infimum uses only
fixed-index limits. We need not identify it with $V_0$.
Constraints whose index goes to infinity in the finite samples
can force $V_0=0$ even when (9) holds.

For $\tau\downarrow0$ avoiding atoms of the two margins,
pass (7) divided by $b$ to the limit, then use dominated
convergence. This yields
$$
 \int A_0\mathbf 1_{\{U_0>0,V_0=0\}}\,d\mu
   \le \int A_0\mathbf 1_{\{U_0=0\}}\,d\mu
                      +\theta\int A_0\,d\mu .                 \tag{10}
$$


## 2. An entrance and a possible exit

We claim almost surely
$$
      \bar H\le\delta\bar A,\qquad
      \bar H\le\delta_2\bar A\quad\text{on }\{V_0>0\}.           \tag{11}
$$
Here the second set need not be invariant. For either assertion
suppose we have a positive-measure set where
$\bar H>s_0\bar A$ for a fixed $s_0>0$, imposing $V_0>0$
in the second case. We construct a family of dimension $>s_0$,
with exits in the second case.

Use (9) and $U_0>0$ to select a positive-measure subset
where these quantities exceed $2\tau$ for a fixed $\tau>0$,
also requiring $V_0>2\tau$ in the second case. Thin the set
by the two strict entropy and scale tests (12) of the
[return argument](../2026-12-28-rational-dimension/returns.md),
then by a common vertex and $k$ edges on both sides of the
cut. Take $k$ large in terms of $\tau$ and distortion constants.
That argument, including the marginal likelihood bound, gives
for arbitrarily large $m>2k$ a list of different loops with
the same two arm lengths and both endpoint contexts. There
are at least $c_4 e^{(s_0\lambda+\epsilon)m}/(m+1)$ such words
for some fixed $\lambda,\epsilon,c_4>0$. Each occurs on a set
of positive measure with these tests at both ends and
$Z_m<\lambda m$.

Take finite representatives in a sufficiently large sample.
As in the return argument, use open tests with $m$ fixed.
At a start cut $l$ and end $l+m$ we obtain all the contexts,
$z_{l+m}-z_l<\lambda m$, $U_l,U_{l+m}>\tau$ and
$d_i e^{z_i-z_l}>\tau$ for $l<i\le l+m$. In the second case
require also $V_l>\tau$ as a **single observation**. These
tests give on the completion
$$
 \begin{aligned}
 d_i&\ge\tau e^{-(z_l-z_i)} &&(1\le i\le l),\\
 d_i&\ge\tau\max(e^{-(z_i-z_l)}, e^{-(z_{l+m}-z_i)})
                                &&(l<i\le l+m),\\
 d_i&\ge\tau e^{-(w_i-z_l)}     &&(i>l,\ \text{second case}).
 \end{aligned}                                                  \tag{12}
$$
All sites of the corresponding physical arms occur in this
list when the last line is included. There is no error to absorb
from projection here because the margins used in these tests
are the ones on the completion.

Choose one such representative to provide the fixed entrance
through its cut $l$. In the second case use that **same**
representative's two tails immediately after $l$ for the exits.
It already agrees with the required next $k$ edges. Inserting
any number of loops before those tails preserves this agreement
and the preceding $k$-edge contexts at every join, separately
on each arm. This holds also for no inserted loops.

## 3. All sites of independently chosen codes

On infinite common codes the marked equation is exact, by
the graph. At the entrance and at every loop site use the
[guard comparison](../2026-12-28-rational-dimension/closure.md#1-guard-comparison-at-each-join)
with the corresponding completed reference path. For each
term on the first two lines of (12) the total error is at
most $C_5 e^{-c_0 k}$ times the exponential or maximum shown.
For loop sites this uses the preceding digits to the left join
and the following digits to the right join on their own arm,
with the extra $k$ common edges beyond each join. For entrance
sites the inward change through the other arm uses that arm's
entrance and $k$ more common edges. These estimates hold also
for independent **finite** codes, possibly of different lengths,
when the exits follow.

For a site in an exit the outward fraction is unchanged.
The inward one agrees back to the join and through the $k$
preceding edges. The intervening word on the reference arm
has squared continuant comparable to $e^{w_i-z_l}$ up to
omission of the site digit, by the definition of $y_i$,
$|w_i-y_i|=O(1)$, balance at $l$ and the product estimates.
Reversal preserves the continuant. The extra $k$ edges
therefore give error at most $C_6 e^{-c_0 k}e^{-(w_i-z_l)}$,
even when $i>b$. Take $k$ so large beforehand that the two
error coefficients are below $\tau/2$.

For the infinite common codes the finitely many entrance and
reference loop sites give a uniform positive residual margin.
For finite independent codes with the infinite exits there
are also only finitely many exit sites before the eventual
twos. The twos themselves are below 4 under arbitrary
exteriors. Truncate both exits far enough into these twos
that all earlier sites lose less than half the common margin,
by contraction. This gives the
[required fixed endings](../2026-12-28-rational-growth/families.md#1-definition).
Finally distinct loops give distinct words in **each** arm
by the exact sum and deterministic reading. The minimum
derivative is $\ge e^{-\lambda m-O(1)}$ in each coordinate.
The [separated cylinder argument](../2026-12-28-rational-dimension/closure.md#2-dimension)
gives dimension $>s_0$ for sufficiently large $m$. This proves
(11) by taking a countable set of thresholds.


## 4. The final inequality

Normalize the measure $\bar A\,d\mu$ to a probability.
Write $p$ for its mass on $\{\bar H>\delta_2\bar A\}$ and $z$
for its mass on $\{\bar H=0\}$. These are disjoint invariant
sets, so in their masses we can equivalently use $A_0$
in place of $\bar A$. On the first set $U_0>0$ and $V_0=0$
almost surely, and $\{U_0=0\}$ is contained in the second
up to a null set. Thus (10) gives $p\le z+\theta$.
By (8) and (11),
$$
 \begin{aligned}
 \alpha+s\theta
   &\le\delta p+\delta_2(1-p-z)\\
   &=\tfrac{\delta}{2}(p+z)+\delta_2(1-p-z)
                         +\tfrac{\delta}{2}(p-z)\\
   &\le\max(\delta/2,\delta_2)+\tfrac{\delta}{2}\theta .
 \end{aligned}
$$
As $\delta\le s$, this implies $\alpha\le D$, proving (1).
A large constraint extending beyond the stop has its own
mass cost (5). Merely dropping that part of the forward
union in (7) would not justify this last step.
