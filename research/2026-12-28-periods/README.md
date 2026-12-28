# Exponential convergence for the height sublevels

28 December 2026 UTC. Proposal based on `3fe543edb39a189293b68fd0aa4f3702b45d13bb`.

Fix an integer $A\ge4$. Uniformly for $t\in[A,A+1]$, let
$X_t$ be the two-sided continued fraction shift on digits
$1,\ldots,A$ with all Perron heights at most $t$. Write $d(t)$
for the Hausdorff dimension of the fractional tail projection.
For digits $a_i$ use
$$
 h_i=a_i+[0;a_{i-1},a_{i-2},\ldots]+[0;a_{i+1},a_{i+2},\ldots].
$$
Use $F_w$, the scale $\ell_w=Q_w^{-2}$ and the set $\mathcal V_n(t)$
from the [word estimates](../2026-12-28-absolutely/words.md).
The test for $\mathcal V_n$ uses the **minimum at each site**
over independently chosen exterior tails, with both ends of the
full word taken into account.

For $w$ of length $n$ put $H(w)=\max_i h_i(\bar w)$ for the
bi-infinite periodic extension, and
$\lambda(w)=-\log|F_w'([0;\bar w])|$.
Let $P_t(s)$ be the usual word pressure of $X_t$ with weights
$\ell_w^s$. Its zero is $d(t)$.

## Results

There exist positive constants $\epsilon,c,C$ depending only on $A$
with the following properties.

1. The pressure has a bounded holomorphic continuation to
   $|s-d(t)|<\epsilon$. On that disk, counting **all** words with
   their starting points and with no primitivity filter,
   $$
    e^{-n P_t(s)}
        \sum_{|w|=n,\ H(w)\le t} e^{-s\lambda(w)}
                    =1+O(e^{-cn}).                              \tag{1}
   $$
   In particular the sum at $s=d(t)$ tends to 1 exponentially
   for every integer length. The same assertion holds with a
   sufficiently small complex perturbation by the cyclic sum
   of a fixed finite-window observable, using the correspondingly
   perturbed pressure. The constants may then depend on the window.
2. Use the finite measure on $\mathcal V_n(t)$ with mass
   $\ell_w^{d(t)}$ and read $m$ digits inward from each end.
   Its projection to this pair of words differs in total variation
   from
   $$
                   a_t\,\kappa_t^{(m)}\otimes\kappa_t^{(m)}
   $$
   by at most $C e^{-c(n-2m)}$ for $0\le2m\le n$.
   Here $1\le a_t\le C$ and $\kappa_t$ is one probability on
   infinite one-sided words, superscript $(m)$ denoting the
   first $m$ digits. In particular each cylinder has
   $\kappa_t([v])\le C\ell_v^{d(t)}$.
3. For the periodic sum at the zero, projection onto any $m$
   successive digits has total variation distance at most
   $C e^{-c(n-m)}$ from the corresponding marginal of an invariant
   probability $\omega_t$ on $X_t$. It is the unique equilibrium
   measure at this exponent. The function
   $$
        B(t)=-P_t'(d(t))
          =\lim_{n\to\infty}\frac1n
               \sum_{|w|=n,\ H(w)\le t}\lambda(w)e^{-d(t)\lambda(w)}
   $$
   is positive and Hölder continuous on $[A,A+1]$.
   The limit has a uniform exponential error. The equilibrium
   measure is exponentially $\beta$-mixing, uniformly in $t$.
   On any interval where $d$ is constant the equilibrium measure
   and the analytic pressure germs above are constant as well.

In particular these estimates apply all the way through the
Berstein interval on one alphabet, including levels where the
allowed shift lacks a finite presentation. They give a
normalization and quantitative decoupling for studying dimension
increments. Alone they cannot rule out an interval on which
$d$ is constant.

## Proof

1. [A uniform leading mode of the two-block matrix](matrix.md)
2. [Corrections to separating a word across cuts](cuts.md)
3. [A convergent renewal series for open words](open.md)
4. [Closing the chain and varying the period](cycles.md)
5. [Consequences for equilibrium, continuity and variation](limits.md)
6. [Uniform mixing for arbitrary separated strings](mixing.md)
7. [Prior proposals, source inputs, checks and remaining questions](replay.md)

The two-block determinant method is taken from the [earlier
periodic-sum proposal](https://github.com/K-Yamada-2002/Berstein/blob/c44a2df4b09d279c50dedd4b72c3fb8ed66b6523/research/2026-12-25-revisable/periodic/blocks.md).
The new ingredient for the rate is to keep the ordinary block
length fixed. We retain corrections of **all** lengths, proving
exponential summability by the simultaneous cost of failures on
disjoint subwords. This permits holomorphic perturbation and an
exponential error in the digit length.
