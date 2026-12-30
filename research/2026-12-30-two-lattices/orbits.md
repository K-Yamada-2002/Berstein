# A simultaneous problem without prescribed cuts

Put $\Gamma=\mathrm{PGL}_2(\mathbb Z)$, $G=\mathrm{PGL}_2(\mathbb R)$,
acting on the projective line. Here $\Gamma$ uses only unimodular
matrices. For two distinct endpoints use
$$
 m(x,y)=\sup_{\gamma\in\Gamma}|\gamma x-\gamma y|
       =\sup_{(p,q)=1}\frac{|x-y|}{|(p-qx)(p-qy)|}.              \tag{1}
$$
A rational endpoint gives infinity. This height is unchanged by
$\Gamma$, and geometrically half of it is the supremum of the
Euclidean apex heights of the corresponding translates of the
hyperbolic geodesic.

At a cut of a bilateral word use the ordered pair
$$
 x=[0;a_1,a_2,\ldots],\qquad y=Jr=-1/r,\quad
 r=[0;a_0,a_{-1},\ldots].
$$
If all Perron heights are at most $T>4$, then $m(x,y)\le T$.
Indeed if a primitive vector in (1) violated this, $q\ne0$ and the
distance of $p/q$ to the nearer endpoint would be less than
$2/(Tq^2)$, since the farther distance is at least $|x-y|/2$.
Apply Legendre on that side, using $-p/q-a_0$ for the past.
The [convergent identity](../2026-12-28-forms/criterion.md)
gives the same violation at a digit. It does not require the
given cut to be a maximum. Conversely translating the cut just
applies unimodular changes to both endpoints.

## Equivalence for the transfer question

Take one of the [two graphs](../2026-12-30-chambers/README.md),
cp35 or nine. Write $K_i$ for its space of forward fractions at $i$
and $R_i$ for the backward ones (all realizable past shapes).
Let
$$
 {\cal P}=\bigcup_{\gamma\in\Gamma,i}\gamma(K_i\times J R_i),
 \qquad S=\{g\in G:g{\cal P}\cap{\cal P}\ne\varnothing\}.
$$
Actions on endpoint pairs are diagonal. The two coordinates at
a vertex are independent. Call $g$ rational if a real scalar
multiple of a representative is integral, and use for it the
absolute determinant $n$ of a primitive integral representative.

The following are equivalent.

1. The [transfer hypothesis (H)](../2026-12-28-boundary-fibers/criterion.md).
2. $S$ contains a neighborhood of the identity.
3. $S$ contains every irrational projectivity and every rational
   one with sufficiently large $n$.
4. $S$ is nonmeagre, even just somewhere in $G$.

For 1 to 2 let $o$ be the all-2 state and $C=F_{2^k} K_o$ with
$F_d(x)=1/(d+x)$ and $k$ larger than the maximum ban length.
Then $C$ lies in both $K_o$ and $R_o$ by
[reversal with the inserted 2's](../2026-12-30-duality/balance.md#one-test-for-a-symmetric-language).
Indeed the blocks of 2's on the two sides keep any ban meeting
an outer arm from extending to the opposite arm.
Under (H) every sufficiently small perturbation of the identity
makes $K_o$ meet its image, by the
[dimension criterion](../2026-12-28-boundary-fibers/criterion.md).
By conjugating the perturbation, this holds also for $C$ and for
$J C$. Thus we may choose the endpoints independently.

To see 2 to 3, use invariance on **both** sides by $\Gamma$.
Every irrational double orbit is dense. For positive determinant
normalize in $\mathrm{SL}_2(\mathbb R)$ and act by
$\mathrm{SL}_2(\mathbb Z)$ on the right coset space. An infinite
orbit is dense by [Benoist and Quint, Corollary 1.2(b)](https://annals.math.princeton.edu/wp-content/uploads/annals-v174-n2-p08-p.pdf#page=2).
The integral group is Zariski dense by its two unipotent groups.
A finite orbit requires the matrix to be proportional to a
rational one, by the [two integral powers argument](../2026-12-30-lattices/lattice.md).
Use a reflection for negative determinant.

In the rational case elementary integer row and column operations
(Smith normal form) give exactly one double orbit per $n$, including
$z\mapsto nz$. Put
$$
 s=\lceil 2\sqrt n\rceil,\quad D=\sqrt{s^2-4n},\quad
 a=\lfloor (s-\lfloor D\rfloor)/2\rfloor,\quad
 d=s-a,\quad b=ad-n,\qquad M=\begin{pmatrix}a&b\\1&d\end{pmatrix}. \tag{2}
$$
Here $D<\sqrt{2s}$, $\Delta=d-a$ has $|\Delta-D|\le1$,
and $4|b|\le 2\sqrt{2s}+1$. Thus $M/\sqrt n$ tends to the
identity and has the required class. Statement 3 implies 4 since
the omitted set is countable.

Finally $S$ is a countable union of double translates of
$$
 A_{ij}=\{g:g K_i\cap K_j\ne\varnothing,\quad
                g J R_i\cap J R_j\ne\varnothing\}.
$$
These are closed in $G$ by compactness of the endpoint sets and
continuity on the projective line. If 4 holds some $A_{ij}$ has
interior. Take $g_0$ inside, and $r\in R_i,s\in R_j$ with
$g_0 Jr=Js$. For $p_t(x)=x/(1+tx)$, $p_s g_0 p_r^{-1}$
fixes infinity and thus equals $z\mapsto h+u z$, $u\ne0$.
Vary $r,s,h,u$ independently. Every nearby map
$p_{s'}^{-1}(h'+u' p_{r'})$ still has a forward contact, so
$p_{s'}(K_j)-u'p_{r'}(K_i)$ contains a common neighborhood of
$h$ throughout a real neighborhood of the other three parameters.
This proves (H). A single forward contact somewhere with no
past information would not by itself justify this last inference.

The only graph properties used beyond the cited criterion
are the matching of arms at a vertex and a common cylinder
for both orientations. In particular the same equivalence
holds for the full two-digit system. It does **not** suffice
in 4 to have full Haar measure, as the [dimension estimate](exceptional.md)
makes especially relevant here.
