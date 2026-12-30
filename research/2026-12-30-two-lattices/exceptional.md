# The size of a possible failure set for two lattices

Use the [ordered pair test](orbits.md). Even if **only binary
paths** are allowed, there exists $\eta>0$ such that
$$
      \dim_H \{g\in\mathrm{PGL}_2(\mathbb R):
                        g{\cal P}\cap{\cal P}=\varnothing\}
                             \le 3-\eta.                        \tag{5}
$$
This includes the same estimate for cp35 and nine, since both
admit the whole binary shift. No lower bound on the size of an
open set of successes follows from (5).

## Local quantitative estimates

Work in a sufficiently small relatively compact neighborhood
of the identity, in $G_0=\mathrm{SL}_2(\mathbb R)$, using a
smooth metric. Take a fixed [binary block system](../2026-12-28-slices/binary.md)
with attractor $K$ and a Bernoulli law as in
[the derivative selection lemma](../2026-12-29-zooms/stops.md).
Write $K_1=K,K_2=J K$ and
$$
                 A_i=\{g:g K_i\cap K_i\ne\varnothing\}.
$$
Both are closed. For some $\epsilon>0$ and small $r,w>0$,
with volume denoting Haar volume, we have
$$
 \begin{split}
  |B(I,r)\setminus A_i| &\ll r^{3+\epsilon},\\
  |\{g\in V: w\le \operatorname{dist}(g,A_i)\le2w\}|
       &\ll w^\epsilon,                                         \tag{6}
 \end{split}
$$
where $V$ is a fixed small ball. The second estimate holds with
any fixed positive constants in place of 1 and 2. The set in
it needs at most $O(w^{-3+\epsilon})$ balls of radius $w$,
by disjoint packing at a sufficiently small multiple of $w$
and the same bound on a slightly larger chart.

It suffices to prove this for $A_1$ since conjugation by $J$
is smooth. Use local coordinates $g(x)=h+a x/(1+b x)$,
$(h,a,b)$ near $(0,1,0)$. With $a,b$ fixed the good parameters
$h$ form
$$
                       P_{a,b}=K-a p_b(K).
$$
Distance to $P_{a,b}$ is comparable with distance to $A_1$,
uniformly in a smaller chart. Moving $h$ suffices for one
direction. Conversely a nearby contact gives witnesses in
$K^2$, and evaluation at that pair is uniformly Lipschitz
in all three parameters.

Use the [two auxiliary bounds (1),(2)](../2026-12-29-zooms/copies.md#two-auxiliary-bounds)
with the same $K$. The maps $x$ and $-a p_b(x)$ have uniformly
bounded first and second derivatives and absolute first derivatives
bounded below. The perturbation $(g(x)-x)/r$ has bounded
Lipschitz and supremum norms in $B(I,Cr)$. By (1) there every
$h$ lies within $O(r^{1+\kappa})$ of $P_{a,b}$. In a box of
side $Cr$ this bounds all complementary lengths in its vertical
interval by $O(r^{1+\kappa})$, including those at the ends.
Their $s_0$ powers sum to $O(r^{s_0})$ for some $s_0<1$ by (2).
Thus the bad length is $O(r^{1+\kappa(1-s_0)})$. Integration in
$a,b$ proves the first estimate. For the second use a slightly
larger fixed vertical interval. At most $O(w^{-s_0})$ complementary
intervals can contribute, and each contributes $O(w)$ even if
it is much longer. The Jacobians are bounded. Take
$\epsilon=\min(1,\kappa)(1-s_0)$.

## Escaping both contacts

Put $\Gamma_0=\mathrm{SL}_2(\mathbb Z)$, $X=G_0/\Gamma_0$, with
invariant probability $\nu$ and quotient of a right-invariant
Riemannian metric. Shrink $V$ so it is an injective chart in
$X$. A closed ball strictly inside $V$ centered at $I$ cuts
$A_1\cap A_2$ in a compact set $A$ of positive measure by (6).
Its points give simultaneous contacts since the two binary
tails are independent. A class $g\Gamma_0$ giving a failure
avoids $A$ under **every** left translation by $\Gamma_0$.

Fix a symmetric finite generating set for $\Gamma_0$ containing
the identity. Let $P$ be the averaging operator on $X$.
There is $b>0$ such that
$$
                   \|P^n 1_A-\nu(A)\|_2^2\ll e^{-bn}.
$$
Indeed $G_0$ is connected simple up to finite center and has no
compact factor. Its representation on $L^2_0(X)$ has no almost
invariant vectors by the lattice result recalled on p. 7 of
[Bekka and Guivarc'h](https://arxiv.org/pdf/math/0508195#page=7).
Use [Shalom's Theorem C in the form stated immediately after their Corollary 10](https://arxiv.org/pdf/math/0508195#page=6).
The support is not contained in any closed amenable subgroup,
since $\Gamma_0$ is a closed nonamenable subgroup.
In particular one uses the nonamenable-support version, not
a hypothesis of topological density in $G_0$. The spectral radius
on $L^2_0$ is less than one. The estimate concerns the pointwise
finite average with respect to the chosen representatives.
Consequently the set avoiding $A$ up to word length $n$ has
measure $O(e^{-bn})$.

## Passing from measure to dimension

The number of words of length at most $n$ and the Lipschitz
constants of their left actions and inverses are bounded by
$e^{Cn}$ with some $C>0$ (enlarge $C$ if needed). For the latter
use the adjoint matrices and the right-invariant metric.
Fix a compact region of starting classes, and set
$h=e^{-a n}$ with $a>C$ to be chosen.

* Suppose a word of length at most $n$ enters the smaller
  concentric chart halfway between the closed ball and $V$,
  with $0<\operatorname{dist}(\cdot,A_i)\le h$ for at least
  one $i$. Split this range into dyadic layers of sizes
  $w=2^{-k}h$ for $k\ge0$. Pull back the covers in (6).
  For $s=3-\delta$, $0<\delta<\epsilon$, the total $s$-cost
  is at most
  $$
             C' e^{(1+s)Cn}\sum_{k\ge0} w^{\epsilon-\delta}
            \ll e^{(1+s)Cn-a(\epsilon-\delta)n}.
  $$
* For every remaining failure, each word reaching that chart
  misses at least one of the two closed contact sets by more
  than $h$. All other words stay a fixed distance from $A$.
  Thus the ball about the starting class of radius
  $r_n=c h e^{-Cn}$, for small fixed $c$, also avoids $A$
  up to length $n$. Disjoint balls of this size have volume
  bounded below by a constant times $r_n^3$ in the chosen
  compact region. A maximal disjoint packing and the preceding
  measure estimate give an $s$-cost at doubled radii of
  $O(e^{-bn+(a+C)\delta n})$.

Choose $a> \max(C,8C/\epsilon)$, then $\delta$ sufficiently small
and positive. Both costs go to zero and the largest diameters go
to zero. A compact exhaustion and lifting in countably many
charts give (5) for the positive component. Multiplication by
an integral reflection handles the other component.

This is an analytic argument using the stated renewal, slice
and spectral-gap inputs. It is compatible with a residual null
set of failures. If (H) fails on either of the two graphs then
its failure set in (5) is residual by the closed-set
decomposition in [the orbit proof](orbits.md).
