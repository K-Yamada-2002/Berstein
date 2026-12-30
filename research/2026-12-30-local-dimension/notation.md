# Heights, centered arms and graph notation

We use the classical spectra, with all positive integer digits allowed.
For a bilateral sequence $w$ write
$$
 x=[0;w_{-1},w_{-2},\ldots],\qquad y=[0;w_1,w_2,\ldots],
 \qquad h_0=w_0+x+y,\quad h_i=h_0\circ\sigma^i,\quad H=\sup_i h_i.
$$
Write $X_t=\{H\le t\}$, $M=\{H(w):H(w)<\infty\}$, and
$L$ for the finite limsups of the Perron
heights of one-sided expansions with finite backward arm. Thus
$G(t)=\{\alpha\in(0,1)\setminus\mathbb Q:\lambda(\alpha)=t\}$.
These are the usual continued-fraction descriptions. Limsups along
a bilateral path give the same value after dropping a fixed left ray.

For a set $U$ of positive reals define two sets of **centered triples**
with the discrete metric on the central digit and the max metric on
$(x,y)$.

* $Z_M(U)$ uses all words with $h_0=H\in U$.
* $Z_L(U)$ additionally requires that $w$ be a two-sided limit of
  windows going to infinity in an expansion $\alpha\in G(H)$.
  Thus the central heights along those windows tend to the limsup.
  This is a condition on the entire word. We do not require the
  single word to return to its own center.

Write $Z_M^*,Z_L^*$ if also $h_0>\sup_{i\ne0}h_i$. A strict witness
need not exist at a particular height. Put $T^*(U)=h_0(Z_T^*(U))$
for $T=M,L$. The digit can be kept as a separate coordinate because
any bounded range uses only finitely many possible central digits.
The corresponding projected unions in the $(x,y)$ plane have the
same dimensions, by finite stability. In fact $h_0(Z_T(U))=T\cap U$.
Shift to sites approaching the supremum or limsup and take a limit
on the bounded alphabet. In the limsup case all sufficiently late
digits are bounded and every fixed shifted height of the limit is
at most that limsup.

All dimensions of empty sets are taken to be zero. By local dimension
of $T$ at $t$ we mean
$$
     \delta_T(t)=\lim_{\eta\downarrow0}
             \dim_H(T\cap(t-\eta,t+\eta)).
$$
For $Z_T$ we likewise take dimensions of $Z_T((t-\eta,t+\eta))$.
The localization variable is height, **not** distance to one chosen
pair of arms. Other dimensions use the same convention.

## Finite graphs

Take a subshift of finite type $Y$ on a finite digit alphabet.
Use a graph on sufficiently long centered blocks, edges given by
one-place shifts satisfying the local rules, and discard vertices
off all bilateral paths. Read the central digit. Every label
sequence determines its path. Vertex choices on a fixed finite word
are bounded independently of word length, since only bounded boundary
information is missing. At a fixed vertex the two halves can be
chosen independently. We can enlarge block length as needed. A
component always means a strongly connected component containing a
cycle unless explicitly called acyclic.

Define $M_Y$ by taking $H$ on $Y$, and $L_Y$ by taking the right
limsup on paths in $Y$. Define $Z_{M,Y}$ using words in $Y$, and
$Z_{L,Y}$ using limits along such right rays. Their height images are
$M_Y,L_Y$ as above, with the same conventions for restrictions and
strict maxima. In particular $L_Y\subset M_Y$. The ray eventually
stays inside one component. Every two-sided limit of its late windows
is in that component.

For each component $C$ put
$$
 d_C=\dim_H\{[0;w_1,w_2,\ldots]:w\text{ stays in }C\},\qquad
 p_C=\max_{w\text{ in }C} h_0(w),\qquad
 s_C=
 \begin{cases}
 p_C & C\text{ a simple cycle},\\
 -\infty & C\text{ branching}.
 \end{cases}
$$
Branching means not a simple cycle. For $C\leadsto D$ allowing
$C=D$, take
$$
   p_{CD}=\sup\{H(w):w\text{ starts in }C\text{ and ends in }D\}.
$$
The two ends refer to all sufficiently negative and sufficiently
positive positions. The supremum is the maximum of $h_0$ over the
closed graph between $C$ and $D$. Every finite path there extends
to a bilateral path with those ends. In particular
$p_{CC}=p_C$, $p_{CD}\ge\max(p_C,p_D)$.

For fixed finite graphs all $p$'s are computable by extremizing
the two arms at each vertex. One can keep the set of possible
current vertices after each chosen digit and the parity of the
position. Alternating order gives the optimal next digit from
the available ones admitting infinite continuation. The state
and parity eventually repeat. The resulting arm is quadratic
irrational, and the sum has degree at most four. See also
[the two thresholds and countability test](../2026-12-29-countable/graphs.md).

## Dimension facts used below

For a finite digit word $v$ write $Q(v)$ for its continuant,
$\ell(v)=Q(v)^{-2}$. We use
$$
 Q(uv)\in[Q(u)Q(v),2Q(u)Q(v)],\qquad Q(v)=Q(v^{\rm rev}).
$$
On a bounded alphabet a CF cylinder has diameter at most $\ell(v)$.
Two tails first differing just after $v$ are separated by at least
$c\ell(v)$ for a fixed $c>0$. Indeed one-digit images of the
compact hull of all allowed tails are separated, and
$F_v=F_{v_1}\circ\cdots\circ F_{v_m}$, $F_j(x)=1/(j+x)$, has
absolute derivative between $\ell(v)/4$ and $\ell(v)$ on $[0,1]$.
At the first stopping below a given scale, $\ell$ is comparable
to that scale. To decrease the scale by a factor $u\ge1$ takes
at most $O(1+\log u)$ digits by Fibonacci growth.

We use [the word sums and loop approximation](../2026-12-28-components/support.md#1-dimension-facts)
and [the count by continuant](../2026-12-28-conjugates/rates.md#1-counting-words-by-continuant).
In either reading direction, for $s>d_C$,
$$
   \sum_{m\ge0}\sum_{v\in\mathcal W_m(C)}\ell(v)^s<\infty.       \tag{1}
$$
Here $\mathcal W_m$ consists of words of length $m$. Conversely
for branching $C$ and arbitrarily large $r$ there are
$\exp((2d_C+o(1))r)$ different loop words, of a common length
and at a common vertex, with $\log Q$ between $r$ and $r+O(1)$.
To prescribe the vertex append bounded connecting paths, allowing
a bounded shift of this range. Distinct words can be kept distinct
by taking the same connectors throughout a family. Loop labels
are taken on a half-open time interval. Positive dimension is
equivalent to branching. A simple cycle has a finite projection.
Two different loops of a common length with different labels give
a positive lower bound by independent concatenation. The centered
block convention ensures distinct labels for distinct loops with
fixed endpoints, by extending them with the same exterior paths.
