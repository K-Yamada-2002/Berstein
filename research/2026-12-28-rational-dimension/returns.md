# Many returns to the same finite context

Fix $0<s_0<s$ in [(5)](coordinates.md). By [(8)](entropy.md)
there is a positive-measure set on which $\overline H>s_0\overline A$.
By (10) and (11) there are numbers $\lambda>0$, $\epsilon>0$,
$\tau>0$ and a measurable set of positive measure on which
$$
   \overline A<\lambda-\epsilon,\qquad
   \overline H>s_0\lambda+4\epsilon,\qquad
                    \min(U_0,V_0)>2\tau .                     \tag{12}
$$
This follows by a countable union over rational choices.

## 1. Returning words carry the required entropy

Fix an arbitrarily large integer $k$, whose size will depend on
$\tau$ and uniform digit estimates only. Restrict the set in (12)
to a single graph vertex at the cut and a fixed list of the $k$
edges before and the $k$ edges after the cut, keeping positive
measure. Call that subset $C$. Along arbitrarily large $m>2k$
we have
$$
                \mu(C\cap T^{-m}C)\ge\mu(C)^2/2 .
$$
Indeed the integral over $C$ of the Birkhoff limit of its
indicator is the integral of the square of that limit, at least
$\mu(C)^2$. We need no mixing.

Let $P_m$ be the marginal law of the word $E_0,\ldots,E_{m-1}$.
There is a useful likelihood inequality
$$
       \mathbb E_\mu\left[P_m(E_0,\ldots,E_{m-1})
                        \exp\left(\sum_{j=0}^{m-1}I_j\right)\right]
                         \le1.                                \tag{13}
$$
Factor the marginal probability as the product of conditional
probabilities $q_j(E_j)$ given the edges since 0. The conditional
expectation of $q_j(E_j)/p_j(E_j)$ given $\mathcal F_j$ is
$\sum_{e:p_j(e)>0}q_j(e)\le1$. The earlier ratios are measurable
there. Iteration proves (13).

By Birkhoff, (9) and (13) with Markov's inequality, outside a set
of measure tending to zero on $C$ we have
$$
        Z_m<\lambda m,\qquad
        -\log P_m(E_0,\ldots,E_{m-1})>(s_0\lambda+\epsilon)m .
$$
In fact the empirical entropy average is eventually greater
than $s_0\lambda+3\epsilon$ on $C$. The two remaining errors
cost at most $m\epsilon$ each with probability tending to 1.
Consequently for arbitrarily large $m$ there are at least
$$
              \tfrac14\mu(C)^2 e^{(s_0\lambda+\epsilon)m}
$$
different words on this part of $C\cap T^{-m}C$, each on a set
of positive measure. They are loops of length $m$. Keep a common
pair of lengths of the two digit strings, losing a factor at most
$m+1$. Both lengths tend uniformly to infinity by (3).
Denote the retained list by $\mathcal W$.

## 2. Getting back to real paths from the root

For each word of $\mathcal W$, the following **finite open** test
has positive $\mu$-measure. Require the word, both vertex and
$k$-edge contexts at both ends, and
$$
       Z_m<\lambda m,\qquad U_0,U_m>\tau,\qquad
                  D_i e^{Z_i}>\tau\quad(1\le i\le m).
$$
The test uses (11) at the start only through these $m$ inequalities.
The finite alphabet conditions are clopen. With $m$ fixed the
finite list therefore occurs in sufficiently large samples
in (5), with these strict tests, away from both ends of the
sample by at least $k$. To see this, the lower limit of each
sample probability is positive and at most $2k/n$ of the cuts
have insufficient exterior context for a fixed word, in addition
to $m/n$ for a possible overlap with the right end. We may use
different samples' representatives and positions for different words.

In a representative let $l$ be the start cut of the chosen word,
so it ends at $l+m$. Taking the original scale sufficiently small
that $C_1 e^{-\sqrt L}<\tau/2$, (4)–(6) now give
$$
 \begin{aligned}
 q-b_i &\ge(\tau/2)e^{-(z_l-z_i)}
                                      &&(1\le i\le l),\\
 q-b_i &\ge(\tau/2)\max\left\{
        e^{-(z_i-z_l)},e^{-(z_{l+m}-z_i)}\right\}
                                      &&(l<i\le l+m),\\
 z_{l+m}-z_l&<\lambda m. &&
 \end{aligned}                                                 \tag{14}
$$
For example, $C_1 r e^{z_i}$ costs at most
$(\tau/2)e^{-(z_{l+m}-z_i)}$ for every site in the block, which
is at most half of the larger allowed bound. For the first
line use $U_l$ rather than $U_{l+m}$. These inequalities refer to
the **exact-sum projected** path, including the effect of its
own actual exterior. The inequality on the entire entrance
will be used even if $l$ is very large relative to $m$.
