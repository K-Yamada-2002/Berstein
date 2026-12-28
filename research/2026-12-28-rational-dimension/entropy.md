# Conditional probabilities and the entrance constraint

Use the samples in [(5)](coordinates.md). Give the $M$ words equal
probabilities, with their chosen infinite representatives.
At cut $j$ of a sample, $a\le j<b$, record

* the **next** graph edge $E_j$, from cut $j$ to $j+1$,
* the conditional law $p_j$ of this edge given the prefix up to
  cut $j$, in this sample,
* $A_j=z_{j+1}-z_j$, $U_j$ as in (6) and the slack $D_{j+1}$
  of the next edge.

All coordinates range over fixed compact metric spaces. In particular
(4) is bounded by (5). Pad the records outside this segment by any
fixed values in the same spaces. Average their distributions viewed
from a uniform cut $j$ between $a$ and $b-1$. Take a weak subsequential
limit $\mu$ on the two-sided sequence of records. It is invariant
under the shift $T$ by the two end errors of size $1/n$.
Index the cut at the origin by 0. In this stationary notation
$D_i$ is the slack of the edge $E_{i-1}$. Write $Z_0=0$ and
$Z_{i+1}-Z_i=A_i$ for all integer $i$.

For every finite string the graph incidence, (3) for $Z$ and
$$
          U_j\le D_i e^{Z_j-Z_i}\qquad (i\le j)                 \tag{7}
$$
pass to $\mu$ almost surely. These are closed tests on finitely
many coordinates, with end errors tending to zero. For entropy
$\mathcal H(p)=-\sum_e p(e)\log p(e)$ use $0\log0=0$.
The entropy chain rule gives $\sum_{j=a}^{b-1}\mathbb E\mathcal H(p_j)
=\log M$. Thus, by (5),
$$
            \int\mathcal H(p_0)\,d\mu\ \ge\ s\int A_0\,d\mu ,
                 \qquad c\le\int A_0\,d\mu\le B.               \tag{8}
$$
Let $\overline H,\overline A$ be the Birkhoff averages of
$\mathcal H(p_0),A_0$ under $\mu$. They have the corresponding
integrals, and $c\le\overline A\le B$ almost surely by (3).

## 1. A conditional law that survives passage to the limit

For $\mu$ the conditional law of $E_j$ given
$$
        \mathcal F_j=\sigma(E_i:i<j,\ p_i:i\le j)
$$
is $p_j$. Indeed a bounded continuous test on finitely many of
these coordinates is known from the finite sample prefix at
the current cut. Multiplying by
$\mathbf 1_{\{E_j=e\}}-p_j(e)$ gives expectation zero except
for the vanishing end errors. Pass to the weak limit, then to all
bounded measurable tests by uniqueness of measures and the
monotone class theorem. The slack variables are deliberately
excluded from $\mathcal F_j$.

For both the sample and the limiting law, the quantities
$$
          I_j=-\log p_j(E_j),\qquad I_j-\mathcal H(p_j)
$$
are almost surely finite and the second quantities are martingale
differences. Their second moments are uniformly bounded since
$x\log^2 x$ is bounded on $[0,1]$. Orthogonality therefore gives
$$
 \Pr\left(\left|\sum_{j=k}^{k+m-1}(I_j-\mathcal H(p_j))\right|
                      \ge m\epsilon\right)\le C/(m\epsilon^2) \tag{9}
$$
for every complete block in either process.

## 2. The normalized margin to the past is positive

Fix $\epsilon>0$, take large $K$ and $m=\lfloor\alpha K\rfloor$
as in [the four possibilities estimate](coordinates.md#2-earlier-constraints-almost-at-equality).
At a sample cut $k$ with $m$ edges still available, condition on
the prefix. On $U_k<e^{-K}$ the next block is among at most
four choices. The conditional probability of a specified block
is $\exp(-\sum_{j=k}^{k+m-1} I_j)$ on that block. This formula
uses conditioning on the original prefix, before any restriction
on $U_k$. Hence the probability of $U_k<e^{-K}$ **and**
$\sum I_j\ge m\epsilon$ is at most $4e^{-m\epsilon}$.
By (9), averaging over cuts and taking the limit gives
$$
 \mu\left\{U_0<e^{-K},\
           \sum_{j=0}^{m-1}\mathcal H(p_j)>2m\epsilon\right\}
       \le 4e^{-m\epsilon}+C/(m\epsilon^2).
$$
For fixed $K$ the event is open in the record space, so the weak
limit inequality is in this direction. The incomplete final blocks
contribute at most $m/n$ before passage to the limit.
Let $K\to\infty$ along integers. On $\{U_0=0,\overline H>2\epsilon\}$
the indicated events occur eventually. Thus
$$
          U_0>0 \quad\text{almost surely on }\{\overline H>0\}.
                                                                    \tag{10}
$$

## 3. The normalized margin to the future is also positive

On this invariant set (10) holds at every integer cut on a common
full-measure subset. In particular $D_i>0$ for every $i$ by (7).
For almost every such sequence some $u>0$ has
$\{k\ge1:U_k\ge u\}$ of positive asymptotic density. Apply
Birkhoff to $u=1/l$ for all positive integers $l$. The limiting
frequencies increase to 1 on the invariant set by (10) and
integration there.

Fix $\rho>0$ small with $B\rho<c/2$. For every sufficiently large
$i$, some $k\in[i,(1+\rho)i]$ has $U_k\ge u$, by subtracting the
two asymptotic counts. By (7) and (3),
$$
          D_i e^{Z_i}\ \ge\ u e^{Z_i-(Z_k-Z_i)}
                    \ \ge\ u e^{ci-B-B\rho i}.
$$
Together with strict positivity for finitely many initial edges
this shows
$$
              V_0:=\inf_{i>0} D_i e^{Z_i}>0                   \tag{11}
$$
almost surely on $\{\overline H>0\}$. Again the conclusion holds
at every cut with the corresponding difference of $Z$ coordinates.

The two limits in this proof have distinct roles. The sample
length tends to infinity first at a fixed observation length.
Only then do we seek arbitrarily long return blocks in the
stationary process. This avoids assuming that a probability of
positive entropy on the graph is reachable from the prescribed
central letter with all earlier inequalities intact.
