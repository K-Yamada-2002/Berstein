# Open words and the simple pole

Use [the notation for cuts](cuts.md), with ordinary block length
$b$ fixed sufficiently large for (3) and (9). Denote the ordinary
link including perturbations by $K_*$ and at zero perturbation
by $K$. For $j\ge2$ integrate $D_{[1,j]}$ over its interior
blocks to obtain a kernel $D_j$ on $L^2(\mu_b)$ with the two
end blocks as variables. Use the multiplier by $a_i$ as $D_1$.
Similarly define $R_j$ using $W$ instead of $D$. Let
$$
            D(z)=\sum_{j\ge1}z^j D_j,\qquad
            R(z)=\sum_{j\ge1}z^j R_j.
$$
The series for $D$ converges uniformly on $|z|\le2$, even
with the stated perturbations, by (9) and Cauchy–Schwarz
on the interior variables whose mass is at most $C^j$.
Equation (8) gives a formal identity
$$
       R(z)=(I-D(z)K_*)^{-1}D(z).                              \tag{13}
$$
For example, consecutive singleton terms are joined with a
single $K_*$, and an interior variable is integrated exactly
once. This explains the multiplier convention for $D_1$.

## 1. Location of the pole

At zero perturbation, $D(z)=zI+O(e^{-c b})$ on $|z|\le2$.
Use the splitting $K=\theta\Pi+S$ of
[the matrix proof](matrix.md). Choose $1<R_0<2$, $R_0\rho<1$,
independently of $b$. Then $I-zS$ has a uniformly bounded
inverse throughout $|z|\le R_0$. Put
$$
     L(z)=I-D(z)K_*+z\theta\Pi.
$$
At zero perturbation $L(z)=I-zS+O(e^{-cb})$. For sufficiently
large fixed $b$ and sufficiently small uniform complex
perturbations it remains invertible with bounded inverse
on this disk. In fact $D_1$ and $K_*$ vary by
$O(b(|\zeta|+|u|))$ in norm, and (9) controls the other terms.

Factoring out $L(z)$ leaves an identity minus a rank-one matrix
with determinant
$$
             g(z)=1-z\theta\,\operatorname{tr}(L(z)^{-1}\Pi).
$$
Here $(I-zS)^{-1}\Pi=\Pi$. Thus $g$ is uniformly close to
$1-z\theta$ and hence to $1-z$. There is just one zero $z_*$
in the disk, simple and near 1 by the argument principle. The
zero is holomorphic in the perturbations and positive at real
ones, by uniqueness and conjugation. The resolvent in (13)
has a rank-one principal part. Its coefficient in the convention
$1/(1-z/z_*)$, after multiplication by $D(z)$, is a rank-one
operator $Q$ close to $\Pi$. Indeed integrate on a fixed circle
about 1 inside $|z|<R_0$, comparing with $(I-zK)^{-1}zI$,
whose coefficient is $\theta^{-1}\Pi$. Therefore
$$
          R_j=z_*^{-j}Q+O(R_0^{-j})                            \tag{14}
$$
in operator norm, by Cauchy integration on $|z|=R_0$.
The estimates are uniform. At zero perturbation $z_*=1$
necessarily. The total mass $\langle1,R_j1\rangle$ is precisely
the mass of $\mathcal V_{jb}(t)$, bounded above and below by
(2). Either a zero coefficient in that scalar pairing or a pole
off 1 would contradict these bounds. In particular
$\langle1,Q1\rangle\ge1$. On a smaller perturbation disk the
pairing stays bounded away from zero.

At real perturbations the exponential rate of this open sum
per digit is thus $-b^{-1}\log z_*$. It equals the pressure of
the actual words with potential $\ell_w^s e^{u\Phi(w)}$ in
multiplicative notation. Indeed both word families are factorial
and the weight of a product is between fixed multiples of
the product of the weights by bounded distortion and the
bounded number of crossing windows. The rates exist by
subadditivity up to constants. For every fixed $l$, a length-$l$
factor sufficiently far from the ends of a passing word belongs
to the actual language by the compactness argument in
[the word estimates](../2026-12-28-absolutely/words.md#2-uniform-pressure-for-the-larger-family).
Block at this length inside the two bounded ends. The rate is
at most the length-$l$ log mass of actual words divided by $l$
plus $O(1/l)$. Take $l$ to infinity for the equality.

Consequently the branch
$$
                  P_t(s,u)=-\tfrac1b\log z_*                   \tag{15}
$$
is a bounded holomorphic continuation of the pressure on a
common polydisk, $P_t(s,0)=P_t(s)$ in the notation of the
[statement](README.md). Any other sufficiently large ordinary
length gives the same function by the identity theorem,
first in one variable and then the other.

## 2. Two ends of arbitrarily long open words

Return to zero perturbation. Take a first block of length $l\ge b$,
then $k$ ordinary blocks, and a last block of length $l'\ge b$.
Keep the two end blocks unintegrated. For $i\ge0$ write $A_i$
for the operator from an ordinary variable to the first block
defined by taking $D$ on the first block followed by $i$
ordinary blocks and then the link to one more ordinary variable.
Integrate the $i$ interior variables. Define $B_j$ in reversed
order of operations for the last block, including the link
from an ordinary variable. They have Hilbert–Schmidt norms
bounded by $C e^{-c b i}$ and $C e^{-c b j}$ respectively,
uniformly in $l,l'$. Indeed at $i=0$ there is a single link
and at $i=1$ the two-block $D$ vanishes. At $i\ge2$ apply (9)
and Cauchy–Schwarz. The same arguments apply at the last end.

In (8), separate the segments meeting the first and last blocks.
If there is a nonempty middle string the contribution is
$$
                 \sum_{i+j<k} A_i R_{k-i-j} B_j .
$$
The terms with one segment covering both ends, or with two
adjacent end segments, cost $O(e^{-c b k})$ in Hilbert–Schmidt
norm for large $k$. This follows from (9) on the whole or
from the two end bounds across a single bounded link, absorbing
the $k+1$ choices. By (14) the resulting kernel differs from
$$
                  \left(\sum_i A_i\right)Q
                  \left(\sum_j B_j\right)                      \tag{16}
$$
by $O(e^{-c' k})$ in Hilbert–Schmidt norm. In particular we
have this bound in $L^1$ on the two end variables with their
block measures, so arbitrary bounded **joint** tests of the
end blocks are allowed.

For any chosen $m$ project the first and reversed last blocks
to $m$ letters each. For each possible total length residue
modulo $b$ choose $m+b\le l,l'<m+2b$ to realize it.
The limit given by (16) along that residue is a product of
two measures up to a scalar, by the rank-one factorization.
The error is $O(e^{-c''(n-2m)})$ in total variation, decreasing
the exponent to account for the fixed $b$, and treating
$n-2m=O(b)$ by (2). Repeat with $b+1$ on a possibly smaller
common parameter range. Every residue modulo $b$ has an
infinite intersection with every residue modulo $b+1$.
Therefore the limiting measures are independent of residue.
They are positive with total mass $a_t$ between 1 and $C$
by (2), and compatible under projection as $m$ varies.
Reversal of the whole word gives equal marginals after
normalization. This proves the product assertion with one
probability $\kappa_t$, by consistency of the finite marginals.
Finally fixing a prefix $v$ costs at most
$C\ell_v^{s_0}$ by factoriality, submultiplicativity and (2)
on the remaining word. The bound passes to the limit.
