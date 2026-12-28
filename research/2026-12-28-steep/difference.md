# Recombining the two arms of a single exact fiber

The row $q=31/7$ gives a compact set $K$ of **first arms**
of pairs of height exactly $q$ with these additional properties.
Here $S$ is the support of the variation of $d$ and
$\mathcal H^\tau_\infty$ is Hausdorff content.

1. $\dim_H K>.510$. Every recombination of one first arm with
   the second arm corresponding to another member has its
   strict maximum at the mark and
   $q+K-K\subset S\cap L_3\cap M_3$.
2. For some $\tau<1$ and $\eta>0$, as $r\downarrow0$,
   $$
    \mathcal H^\tau_\infty
       \left\{u\in[-r,r]:
       \dim_H\{(x,y)\in K^2:x-y=u\}\le 1/50\right\}
        \ll r^{\tau+\eta}.
   $$
   In particular the exceptions have length $O(r^{1+\eta})$.
   At every nonexceptional displacement this gives dimension
   above $1/50$ also for the exact central pairs at $q+u$.

This property concerns one fixed compact family. Here $q$
already lies in the [known interval](../2026-12-28-shorter/README.md).
The content bound does not assert interior for $K-K$.
We give details since the short-scale counting and smoothing
inputs are stronger than an almost-everywhere slice estimate.

## 1. Choice of the family

Use the finite paired family at $31/7$ in
[the lower construction](graphs.md#5-lower-consequences)
and its probability with exponent $D>.510$. Group symbols
in pairs so the first words have common even length.
Their maps are $A_i=F_{u_i}$, with attractor $\mathcal C$
and Bernoulli probability $\mu$. The estimate on cylinder
mass by a constant times length to power $D$ is unchanged.
Set $K=F_U(\mathcal C)$ using the first entrance followed
by a long **fixed common** code. The second arm for $x\in K$
is $q-3-x$. Choose the code so $\operatorname{diam}K$
is smaller than half the noncentral margin, with
$q+K-K\subset (4.082,4.52173)$. Thus independent infinite
codes give strict maxima by passage to the limit in the
finite exit condition. Consequently every such height
is a limit of maxima padded by 2s on both sides. They
belong to $S$ by the [padding criterion](../2026-12-28-components/refinement.md#results).
They are ternary. Repeating each finite word with long
2 padding also gives converging periodic values in
$L_3\cap M_3$, since the center converges and all other
heights have the uniform margin. Equivalently, to obtain
one Lagrange sequence directly, concatenate successively
longer approximants with 2s between them. Marker centers
converge to the indicated maximum and no other site
exceeds it. This proves the first assertion.

## 2. Initial mass on every interval of a power scale

We work on $[r,2r]$, using symmetry for the other side. Let
$d_K=\dim_H K$, $G_W=F_U A_W$ for a word $W$ of whole symbols.
Use distinct symbols $i,j$ and a fixed $m$ so large that
$A_i^m([0,1])$ and $A_j^m([0,1])$ lie in disjoint subintervals
of the interior of $J_4$. Choose the order so
$$
     \pi_W(x,y)=(G_W A_i^m(x)-G_W A_j^m(y))/r-1
$$
has positive difference before shifting. This order works for
all $W$ by parity. Take all $W$ with $\ell_{Uu_W}$ in a
fixed sufficiently broad band $[c r,C r]$. Each $\pi_W$ is a
sum of two maps with uniformly bounded second derivatives and
absolute first derivatives bounded above and away from zero.

By the [short logarithmic count](../2026-12-28-rational-growth/counts.md)
there are $O(r^{-d_K})$ such codes and, for some $\alpha_*>0$,
for $r^{\alpha_*}\le h=o(1)$, $t\in[0,1]$, $x,y\in[0,1]$,
$$
      \#\{W:|\pi_W(x,y)-t|<h/4\}\gg h r^{-d_K}.
$$
Indeed Sections 1–3 there apply with $X=A_i^m(x)$ and
$Y=A_j^m(y)$ directly. The formula for their difference
has factor $|X-Y|/((1+pX)(1+pY))$ uniformly positive and
smooth in $p$. The non-local integrability check uses only
the two distinct reversed periodic points of the equal-length
words. The suffix stopping and derivative counting are on the
first full code shift. No second shift or exit suffix is needed.

Define a finite measure on the disjoint union of the copies
of $\mathcal C^2$ indexed by these $W$, giving mass
$r^{d_K}\mu\times\mu$ to each copy. Its mass is bounded
uniformly in $r$. Let $p$ be the density of the sum of
their images by $\pi_W$. It exists by
[the uniform smoothing lemma](../2026-12-28-slices/renewal.md).
Its proof uses only a fixed Bernoulli system of analytic
even continued-fraction blocks with distinct equal-length
words, positive probabilities and the cylinder bound at
$D>1/2$. All hold here. Put
$N=\lfloor(\alpha_*/2)\log_2(1/r)\rfloor$.
Integrating the count at the center of each dyadic level-$N$
cell in $[0,1]$, with $h=2^{-N}$, gives
$$
                       P_N p\ge c_0>0
$$
on all of them, for $P_n$ the level-$n$ cell average.


## 3. Refining to exact slices

Fix $0<\zeta<2D-1-1/50$. Use the
[dyadic stopping proof](../2026-12-28-slices/compact.md)
on the disjoint union, with the following details on the
number of copies. At level $l$ partition each copy by
stopping each coordinate at interval length $b=2^{-l}$.
At $l=0$ keep one cell per copy. For an atom $A$ write
$w_A$ for its mass and $p_A$ for the density of its image.
The uniform smoothing and integral estimates there give
for some $\gamma,\alpha>0$ and $n\ge l$
$$
 \begin{aligned}
 \sum_{A\text{ at }l}\|P_n p_A-p_A\|_1
             &\ll 2^{-\gamma(n-l)}\sum_A w_A,\\
 \int (P_n p_A)^{1+\alpha}&\ll w_A^{1+\alpha}b^{-\alpha}.
 \end{aligned}
$$
The maps on each normalized pair of stopped intervals have
the same uniform derivative bounds after division by $b$.
The sums of masses are bounded independently of the number
of copies. In particular $w_A\ll r^{d_K} b^{2D}$.

At $n>N$ reject a dyadic cell if
$$
 \sum_{0\le l\le(n-1)/2}\sum_{A\text{ at }l}
              |P_n p_A-P_{n-1}p_A|>2^{-\lambda n}
$$
or, at $n=2l$ only, if
$$
 \sum_{A\text{ at }l} P_{2l}p_A
        \mathbf1_{\{P_{2l}p_A>w_A b^{-1-\zeta}\}}>2^{-\lambda l}.
$$
For sufficiently small fixed $\lambda>0$ the rejected
cells at level $n$ have total length $O(2^{-\kappa n})$
for some $\kappa>0$. Indeed the two left sides have
integrals $O(n2^{-\gamma(n-1)/2})$ and $O(2^{-\alpha\zeta l})$
by the displayed estimates. For any $\tau<1$ sufficiently
close to 1 the sum of $\tau$ powers of rejected lengths
is therefore $O(2^{-(\tau+\kappa-1)N})$. One may include
dyadic endpoints in the exceptions at zero content cost.

At each surviving address, the level averages of $p$ have
limit at least $c_0/2$ for large $N$. Restrict the original
measure to the inverse images of the address cells and
divide by their lengths. A weak subsequential limit on this
finite union of compact sets has that mass, is supported on
the exact slice, and on each atom $A$ has mass
$L_A=\lim_n P_n p_A$ at the given address. The atoms are
clopen and the averages converge by the first test.
For each $2l>N$, $\sum_A|L_A-P_{2l}p_A|\ll2^{-2\lambda l}$
on that partition. Discard atoms with $L_A>2P_{2l}p_A$
or $P_{2l}p_A>w_A b^{-1-\zeta}$, losing $O(2^{-\lambda l})$
in mass. Summing over all these $l$ leaves positive mass.
On the remaining set each atom has mass $O(b^{2D-1-\zeta})$.
Some copy has positive surviving mass. Inside it a ball of
radius $b$ meets boundedly many atoms by separation. This gives
slice dimension $\ge 2D-1-\zeta>1/50$ in that copy. The map
to $K^2$ is bi-Lipschitz for this fixed $W,r$, and the second
coordinate reflection giving the actual second arm is an
isometry.

Rescaling to $[r,2r]$ multiplies the content estimate by
$r^\tau$. Its exponent gains
$\eta=(\tau+\kappa-1)\alpha_*/2>0$. Sum over decreasing
dyadic annuli and reflect. The length estimate follows
by using intervals of diameter at most $2r$ in the cover.
