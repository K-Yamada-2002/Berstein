# A simultaneous cut on all active branches

Use the graphs and charts of the [strict recurrence](../2026-12-28-projective/cover.md).
Write $K_i$ for the fractional tails read from state $i$.
A past shape $r$ at $i$ is the fractional continued fraction of a
left-infinite path ending there, newest digit first. Appending $d$
changes the shape to $1/(d+r)$. Put $p_r(x)=x/(1+rx)$.

## 1. Domain of the check

Consider an equation
$$
                 A p_r(z)+B p_s(w)=h,\qquad AB\ne0,
$$
with a contact in $K_i\times K_j$ and legal past shapes. Use
$X=C_i(z),Y=\varepsilon C_j(w)$ with $\varepsilon=\operatorname{sign}(AB)$.
On multiplying by a nonzero scalar and translating the target, write
$$
             \alpha p_k(X)+\beta p_l(Y)=Z,\qquad
             \alpha,\beta>0,\quad\alpha+\beta=1.
$$
Here $k=(dr-c)/(a-br)$ using the entries of $C_i$,
and $l$ is the analogous expression times $\varepsilon$.
This follows by substituting $(dX-b)/(a-cX)$. The entries after
clearing denominators are
$$
 P=\alpha-kZ,\quad Q=\beta-lZ,\quad G=Pl+Qk+Zkl,
                 \qquad PX+QY+GXY=Z .
$$
Write $D=P+Q$. Use the order $P\ge Q$, exchanging the states and
multiplying $G,Z$ by $\varepsilon$ when swapping. At equality use
either order. Substitution into the cleared equation gives the
same entries as recomputing from the new physical arms, up to a
positive common scalar with the sign convention of the strict
recurrence. Indeed each raw denominator $1+rz$ transforms to a
positive multiple of $1+r'z'$ after clearing the digit denominator.
The chart denominators on the physical domains are positive as
well. The factor $-1$ on reading one digit on the first side
restores positivity of its coefficient before clearing.

[Bounds](bounds.py) use the following rational inequalities.
Write $\rho_i=R_i/2^{32}$ with the radius list of the strict table.

* The two ends of $C_i(K_i)$ are within $10^{-9}$ of $-1/2,1/2$
  respectively. Every one-digit part has span greater than $.041$
  in the parent chart.
* $|k|<.015$ and $|k|<.991\rho_i$, and similarly for $l$.
  For the shapes one iterates all incoming edges simultaneously,
  and for the future one uses all outgoing edges. Since a digit
  reverses order, the lower extreme is the minimum of the images
  of the upper extremes and conversely. Both endpoints are enclosed
  separately, starting from $[0,1]$, rounding out to multiples of
  $2^{-56}$ at each of 75 steps. The child span uses inner bounds
  on these extrema. The two endpoint tests on each shape interval
  suffice by monotonicity and the positive denominator.

Let $W_1,W_2$ be the spans of the two summands, with their absolute
coefficients included. Assume
$$
                 \min(W_1,W_2)\ \ge\ .032\max(W_1,W_2).          \tag{1}
$$
In the new normalization each span divided by its coefficient
$\alpha$ or $\beta$ is between $.999$ and $1.001$. Use the identity
$p_k(v)-p_k(u)=(v-u)/((1+ku)(1+kv))$ at the two extreme points.
We have $|Z|<.505$, $.984<D<1.016$. Thus
$\min(\alpha,\beta)>.0308$ by (1) and $P/D,Q/D>.018$.
Also
$$
 |G|\le .991(P\rho_j+Q\rho_i)+.505|kl|
       < P\rho_j+Q\rho_i.
$$
Indeed $|kl|\le .015(P|l|+Q|k|)/D$, with
$.991(1+.505\cdot.015/.984)<1$. Since all radii are below $.02$,
both partials of the cleared left side are positive on
$[-.5000001,.5000001]^2$. There is a diagonal zero $(t,t)$
strictly inside this square. Our normalized configuration satisfies
$$
 .018<Q/D<.500001,\qquad |G|<P\rho_j+Q\rho_i,\qquad
 Z=Dt+Gt^2,\quad |t|<.5000001.                               \tag{2}
$$

To split, read one digit in the first arm. The choice $P\ge Q$
gives $\alpha-\beta\ge-2\cdot.015\cdot.505$ and $W_1>W_2/1.05$.
The span in a child is at least $.038 W_1$, by the single-digit
chart estimate and $p'_k(X)=(1+kX)^{-2}$. It is at most $W_1$.
Hence (1) is preserved, including for a forced digit. At the lower
ratio where the **second** span is smaller, one just uses that
restriction cannot increase the first span.

## 2. Claim certified

Consider the tree of a nonempty collection of contacts. In each
current rectangle choose the above order, read a first digit,
and keep precisely the children meeting this collection.
Write $e=0,1$ for $\varepsilon=1,-1$. Give a node the integer
potential $V(i,j,e)$ below. All state numbers start at zero.

| Condition | $V$ |
|:--|--:|
| $e=0,\quad i,j\in\{1,5,7,9\}$ |118|
| $e=0,\quad i,j\in\{0,8\}$ |102|
| Otherwise |100|

Start with cost 1. A branch reading $d$ at the first state multiplies
cost by
$$
                      (d+r)^{-11/50} V_{\rm new}/V_{\rm old}.
$$
The potential is the same in either order. Its ratios telescope.

**Claim.** Suppose (1) holds at the root and no visited contact
node, including the root, belongs to an original closed cell of
the strict recurrence. It suffices to assume this through 53
individual expansions on any run of the rule below. There is a
cut covering all contacts, strictly below the root, at total cost
at most $.999990903961$. No branch of the cut needs more than
53 digits in total.

In [check.py](check.py) use units $S=10^{12}$. For $r_i^-$ the
lower bound on past shape, take the least integer
$c$ with $(c/S)^{50}(d+r_i^-)^{11}\ge1$. Replacing a current
cost $w$ in units by $\lceil wcV_{\rm new}/(SV_{\rm old})\rceil$
is an upper bound. Every single child of the root costs at most
$964335757490$ units. At a fork, until the sum is below $S$,
expand the most costly live node, breaking ties by earliest
insertion, with siblings in digit order.

## 3. Simultaneous, including boundary configurations

[Regions](regions.py) works in one common parent space of
coefficients. The base polytope is the closure in (2), constructed
by its eight vertices as in the [cell proof](../2026-12-28-projective/cover.md).
The four entries at any prefix are linear forms in these same
four parent entries. Their matrix is invertible. Reading one digit
uses the exact cleared substitution with the other digit word
empty and sign reversed. Both child orders are offered.
At each node clip by the six closed bounds in (2) on its entries.
These force $D>0$, since $D=0$ would force all four entries to
vanish. The extreme values of $Q/D$ therefore occur at vertices.

For each intersected angle strip of the table keep the complementary
height bands, taking their closures. Below its first angle retain
the entire piece. The last strip is extended to $.500001$.
In the canonical half $Q/D\le1/2$ the removed cells are original
cells. Outside this half we need only a sufficiently small
neighborhood of a given nonaccepted canonical point on the seam.
The extended bands are a finite closed family and still miss this
point. Only the displayed order needs testing. Ignoring some other
possible entrances enlarges the cases.

Every nonempty subset of allowed digits is tested with each choice
of child orders. For a given choice impose the restrictions for
**all** these children on the same piece, then continue refining
the simultaneous list. No conditions are required on omitted
digits. A dead case only means that these simultaneous requirements
are impossible. The tests of the largest cost and the stopping
rule depend on the discrete choices alone.

For clarity, lower-dimensional fragments can be discarded here.
In any putative unaccounted run, freeze its finite choices and
orders, including arbitrary allowed tie choices. Every chosen
contact configuration satisfies (2) strictly and is outside the
closed removed cells. The same holds in a neighborhood, for all
these choices together. Perturb the four root coefficients within
it to avoid all finitely many cutting planes. These planes are
proper by invertibility, and no condition requires tie comparisons
to persist after perturbation. The perturbed point need not itself
come from any physical contacts. It survives in full-dimensional
pieces at every required test, so the combinatorial run is accounted
for. In particular if it had more than 53 expansions we could
apply this argument just to the first 53. A run stops as soon as
the cost is small enough.

The [output](result.json) counts 3,899 first-fork pieces and
366,347 cases, including 41,506 terminal cuts. There were at most
12 simultaneous live nodes. Assertion limits are separate from
the observed maxima. Hitting a limit cannot prove the claim.
