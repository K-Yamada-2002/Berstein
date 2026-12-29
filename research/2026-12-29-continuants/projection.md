# A projection estimate for continuants in a graph

We use the following matrix notation and read positive digits in
their written order, outermost first.

$$
 [W]=\prod_{h\text{ in }W}\begin{pmatrix}0&1\\1&h\end{pmatrix}
     =\begin{pmatrix}a_W&b_W\\c_W&d_W\end{pmatrix},
 \qquad F_W(z)=[W]\cdot z,\qquad q_W=d_W .
$$

Reversing the word transposes the matrix. The graph is finite,
strongly connected, with one digit on each edge and at most one
outgoing edge per digit at each vertex. The proofs also work for
edges labelled by words if the set of digit labels of paths has
bounded multiplicity, including across path lengths. One can
equivalently expand the edges into single-digit paths in this case.
Bounds below can depend on the graph, the digit bound and the
fixed vector. Write $0<d<1$ for the dimension of the continued
fractions. Put

$$
 \kappa=\max(d,1/2),\qquad
 z(d)=\frac{2d}{1+\kappa}.
$$

## Estimate

Fix a column $v=(a,b)^{\mathsf T}$ of positive integers.
We may include a fixed right word in $v$. For every $\xi>0$
there is a $\sigma_0>0$ with the following property.
Let $G$ be large, let $r\in[0,1]$, and take any collection of paths
with $q_W\asymp G$, numbering at least $G^{2d-\sigma_0}$.
Use every path once. Then
$$
                \{(r,1)[W]v:W\text{ in the collection}\}
                                                        \tag{1}
$$
contains at least $G^{z(d)-\xi}$ elements. More precisely these
can be taken separated by $G^{(1-\kappa)/(1+\kappa)}$.
Constants implicit in $\asymp$ are fixed independently of $G,r$.
The depth threshold is uniform in $r$.

For $r=0$ and $v=(1,h)^{\mathsf T}$ this counts distinct
denominators after appending digit $h$. We prove an estimate for
dense subcollections so that prescribed narrow windows or
multiplicity conditions can be imposed before projecting.
As background, [Bourgain and Kontorovich, `9](https://arxiv.org/pdf/1107.3776#page=46)
obtain a gain over the exponent $d$ for the alphabet problem with
$d>1/2$ using additive relations. The input used here is the
different projection theorem specified below.

## Counts on the path tree

Fix the bound $A$ on the digits. A finite word has the usual
cylinder obtained by applying $F_W$ to $[0,1]$, of length
between $1/(2q_W^2)$ and $1/q_W^2$. Cylinders of incomparable
digit words have disjoint interiors. Also
$$
 q_U q_V\le q_{UV}\le2q_Uq_V,\qquad q_{Wh}\le (1+A)q_W.
$$
There is a probability on the paths out of each state giving
each initial path $U$ mass comparable to $q_U^{-2d}$. The same
holds in the reversed graph. This follows from the
[bounded distortion and pressure argument](../2026-12-29-diagonal/operator.md#graphs-and-measures).
For clarity, the bounded multiplicity assumed here suffices in both
orientations. In the original deterministic graph a given word has
at most one path per starting state. Reversal preserves the total
number. With expanded word edges, specifying the initial and final
fragments costs only a bounded factor. Reversal also preserves the
pressure sums by transposition.

Here is an alternative direct justification for the use of pressure.
For $s\ge0$ sum $q_U^{-2s}$ over all paths of length $j$ to get $Z_j$.
$Z_{i+j}\le Z_i Z_j$, and $Z_{i+j}\ge c_s Z_i Z_j$ by inserting
bounded connectors, then discarding as many last edges as inserted
and using bounded multiplicity of this operation. Constants can
depend on $s$. Therefore $Z_j$ is comparable to the $j$-th power
of its exponential rate. The same comparison holds when the
starting state is fixed, by one bounded connector. The rate is
continuous and strictly decreasing by the uniform exponential
bounds for continuants, and equals 1 at a unique positive exponent
when the entropy is positive. At that exponent take a limit of
probabilities on long paths weighted by $q_U^{-2s}$. The comparisons
give the stated cylinder bounds with $s$ in place of $d$.
Stopping at $q_U\ge h^{-1/2}$ shows the resulting measure on
values is Ahlfors regular of exponent $s$. In fact the stopped
cylinders have length comparable to $h$, and only boundedly many
meet an interval of length $h$, by bounded label multiplicity and
bounded nesting depth in this size range. A slightly finer stop
gives the lower bound at a point. Thus $s=d$.

In particular, in either orientation, paths with $q_U\asymp X$
number $O(X^{2d})$. Those whose cylinders meet an interval of
length $\rho\ge X^{-2}$ number
$$
                          O((\rho X^2)^d).                    \tag{2}
$$
Indeed their infinite extensions all lie in a fixed enlargement
of that interval and the corresponding events on the path space
have bounded overlap. These bounds hold summing over the
finitely many starting states.

## A planar bound down to the lattice scale

Consider the points
$$
              p_A=(( [A]v)_2,([A]v)_1)/(C N),\qquad q_A\asymp N,
$$
where $C$ is a fixed large constant placing them in $[0,1]^2$.
Here and below an index 1 or 2 indicates a row. The number
of paths giving points in a ball of radius $\rho\le1$ satisfies
$$
                         O(1+(\rho N)^{2d}).                  \tag{3}
$$
This is stronger than just counting the possible directions.
For $\rho<1/N$, bounded multiplicity on the lattice suffices.
Indeed $F_A(a/b)$ is rational, with a fixed finite tail.
It has at most two regular finite expansions, after writing
$a/b$ with its possible integer part absorbed into the last digit
of $A$. Equivalently append a fixed nonempty expansion of the
tail with this convention, and use uniqueness up to a terminal 1.
The number of paths per digit string is bounded.

Take $1/N\le\rho\le1$. The directions $F_A(a/b)$ lie in an interval
of length $O(\rho)$, since the first point coordinate is bounded
below. They are within $O(N^{-2})$ of their cylinders even when
$a/b>1$. Split $A=UV$ when $q_U$ first reaches $C_1 N\sqrt\rho$.
Take $C_1$ a sufficiently large fixed constant. The case of $\rho$
bounded below by a fixed constant costs only the global bound,
so we may assume this stop always exists. By (2), at most
$O((N\rho)^{2d})$ prefixes $U$ occur.

For a fixed $U$ the two integral coordinates of $[V]v$ have size
$O(1/(C_1\sqrt\rho))$. The condition on the first point coordinate
puts
$$
                  (c_U/q_U,1)[V]v
$$
in an interval of length $O(\sqrt\rho/C_1)$. The ratio $c_U/q_U$
is the reversed continued fraction of $U$. For every integer
$0<k<q_U$ the distance of $k c_U/q_U$ from the integers is
$\gg 1/k$, uniformly, by the bounded partial quotients up to the
last convergent (the merged last digit is at most $1+A$).
For example, choose consecutive convergents with denominators
$q_j\le k<q_{j+1}$. Best approximation gives the lower bound
$1/(q_j+q_{j+1})$ or larger, also for a rational last target.
Since $N\rho\ge1$, taking $C_1$ large ensures differences of
first coordinates of the integer columns have size less than
$q_U$. Thus distinct columns give values separated by
$\gg\sqrt\rho$, including when the first coordinates agree.
There are only boundedly many such columns. The lattice
multiplicity observation applied to $V$ finishes (3).

## Distribution of directions at all scales

Choose the prefix $B$ of $W$ when its continuant first reaches $M$.
Let $\delta$ be dyadic with $M^{-2}\le\delta<2M^{-2}$.
For all possible such prefixes (before restricting the collection)
take the dyadic $\delta$-intervals containing
$$
               \theta_B=\frac{c_B+r a_B}{d_B+r b_B}=F_{B^*}(r).
$$
Here $B^*$ denotes reversal. Omit $\theta_B=1$ if necessary.
For large $M$ every ratio is in the interior of $(0,1)$.
Call the resulting family $\Theta$. Each interval is used by
$O(1)$ paths by (2) in reverse. Hence $|\Theta|\asymp M^{2d}$
by the cylinder probability bounds for the forward stop.

We check the spread-out hypothesis of
[Cohen, Shmerkin, Wang and Zakharov, Definition 1.5](https://arxiv.org/pdf/2610.13682#page=5)
in the plane, with a fixed sufficiently small $\beta>0$.
Thus for any subfamily $\mathcal J\subset\Theta$ whose points
each have at least $s$ singular dyadic scales relative to
$\mathcal J$, we require
$$
                      |\mathcal J|\le C 2^{-\beta s}|\Theta|. \tag{4}
$$
Singular at scale $h\in[\delta,1]$ means the intersection
of the union of $\mathcal J$ with the $h$-ball about the point
is contained in an interval of radius $\beta h$.

Pick a representative path $B$ for each interval in $\mathcal J$.
On the reversed path space take the union $\mathcal E$ of the
initial-path events for these $B^*$. Give each initial vertex
a fixed positive weight. The probability of $\mathcal E$ is
$\gg |\mathcal J|\delta^d$ by bounded overlap. Its values lie
within $\delta$ of representatives $\theta_B$ because the
corresponding cylinders have diameter at most $\delta$.

At level $j$ stop the reversed paths at continuant at least
$4\cdot 2^{j/2}$. These nested partitions have cylinder diameter
at most $2^{-j}/16$ and probability comparable to $2^{-jd}$.
If a representative is singular at $h=2^{-j}$ with
$\delta\le\beta h$, the level-$j$ cylinder of **each** of
its lifted paths in $\mathcal E$ has all its $\mathcal E$ values
within an interval of radius $2\beta h$. Indeed every such value
is within $\delta$ of a selected representative at distance
less than $h$ from the first. Take a fixed $k$ with
$2^{-k}\le\beta$. The level-$(j+k)$ descendants meeting
$\mathcal E$ then have total conditional probability at most
$C_0\beta^d$ by the Ahlfors upper bound, since their full
cylinders enlarge that interval by at most $\beta h$.
$C_0$ does not depend on $\beta$. Choose $\beta$ so this
is at most $1/2$ and $\beta\le 1/k$, taking
$k=\lceil\log_2(1/\beta)\rceil$.

On each residue class of $j$ modulo $k$, deterministic pruning
therefore leaves mass at most $2^{-l}$ for surviving paths that
pass at least $l$ such cylinders. To see this, stop at the
first cylinder with this small retained fraction, keep only
its descendants meeting $\mathcal E$ at the next level in
the residue class, and repeat from those descendants. First
stops are disjoint at each iteration. Each lifted path has
at least $s-O_\beta(1)$ eligible scales, so one of the $k$
classes gives $l\ge(s-O_\beta(1))/k$. The union bound proves
(4) by the probability lower bound. The proof uses no separation
of the actual representatives beyond the cylinder estimates.

## Projecting a dense set of words

Set
$$
        N=G^{1/(1+\kappa)},\qquad M=G/N=N^\kappa,\qquad
        t=\min(2d,1).
$$
Write $W=BA$, stopping $B$ as above, so that $q_A\asymp N$.
We have
$$
        \delta\asymp M^{-2},\qquad
        \delta^{-t}\asymp N^{2d}=G^{z(d)},\qquad
        G\delta\asymp G^{(1-\kappa)/(1+\kappa)} .
$$
Use all points $p_A$ in a sufficiently large fixed continuant
annulus containing the possible suffixes. By including a stop
from each state we may assume $\asymp N^{2d}$ paths are present.
At scale $\delta\lesssim 1/N$ these points still occupy
$\asymp N^{2d}$ dyadic squares by (3). At all radii
$\rho\in[\delta,1]$ they occupy at most $O(\rho^t N^{2d})$
such squares per ball by (3) and $\delta^t N^{2d}\asymp1$.

Apply [Cohen et al., Theorem 1.7](https://arxiv.org/pdf/2610.13682#page=6)
with ambient dimension 2, target dimension 1, spread parameter
$\beta$ and Frostman exponent $t$. For any sufficiently small
fixed $\eta>0$ there is $\epsilon>0$ such that, except in at most
$\delta^\epsilon|\Theta|$ direction intervals, projection
$(x,y)\mapsto x+\theta y$ of **every** subset occupying at least
a $\delta^\epsilon$ proportion of the squares occupies at least
$\delta^{-t+\eta}$ intervals. The constant in (4) and the
Frostman constant are absorbed by $\delta^{-\epsilon}$. We may
change a slope within its interval at a bounded cost in the last
covering number, since $|y|\le1$.

The exceptional directions can account for at most
$O(\delta^\epsilon G^{2d})$ paths by bounded prefix multiplicity
and the upper count on suffixes. The same estimate holds for
all prefixes with fewer than $C_2\delta^\epsilon N^{2d}$
paths in the original collection, for any fixed $C_2$.
Take $\sigma_0<2\kappa\epsilon/(1+\kappa)$, with $C_2$ large
enough to absorb the bounded multiplicity per square. There
is a remaining prefix. For it,
$$
              (r,1)[BA]v=C N(d_B+r b_B)
                           \big((p_A)_1+\theta_B(p_A)_2\big).
$$
The factor outside the parentheses is comparable to $G$.
Select a separated subfamily of the projected points, discarding
only a bounded factor to ensure the stated separation in (1).
Take $\eta$ small enough in terms of $\xi$. This proves the
estimate. $\square$
