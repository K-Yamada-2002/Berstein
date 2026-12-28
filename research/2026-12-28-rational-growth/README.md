# Growth and density at rational heights with returning arms

28 December 2026 UTC. Base `cff86b7c4d2080bfe60e7ea1be09bd0535c4792c`.
Analytical proof proposal. We give an all-width estimate for a
general class of heights, including every center in the
[uniform rational approximation](../2026-12-28-traces/README.md).

Work on $I=(4.082,4.52173)$. Put $X_t=\{H\le t\}$,
$H=\sup_i h_i$ for the Perron heights. Use $d(t)$ for the
dimension of the fractional projection of one arm of this
shift, and $S$ for the support of its variation. Let
$$
 D_q=\{(x,y):h_0=a_0+x+y=q,\ H=q\},\qquad
          \delta=\dim_H D_q,\quad s=d(q).
$$
Both arms are read outwards. The underlying alphabet consists
of all positive digits, so four letters suffice here. Take
the dimension of the empty set as zero.

## The two exponents

For a rational $q\in I$ let $\delta_2\le\delta$ be the
supremum of dimensions of [finite paired families with exits](families.md)
in $D_q$, zero if none occur. The exits attach finite
endings at a common height strictly below $q$ and allow
arbitrary further digits from the four-letter alphabet.
In fact $\delta_2$ is the common Hausdorff and packing
dimension of the exact pairs approximable by words eventually
all 2 in both directions with a uniform margin off the mark.
It admits [a proof by finite graphs](padded.md) and is lower
semicomputable. We prove the following results.

* For **every rational** $q\in I$ and every $\epsilon>0$,
  $$
       d(q+r)-d(q-r)\ll_\epsilon r^{2s-\delta-\epsilon}.
  $$
  In particular $d'(q)=0$ if $\delta<2s-1$.
* If $\delta_2>0$, both increments $d(q+r)-d(q)$ and
  $d(q)-d(q-r)$ are $\gg_\epsilon r^{2s-\delta_2+\epsilon}$.
  In this case $q$ is a point of density one of $S\subset L\subset M$
  with a power saving, even in Hausdorff content as specified below.
* For rational $q$ in the conjectured interval the following
  sufficient conditions imply $\delta_2=\delta$. Then if
  $\delta>0$ both increments are $r^{2s-\delta+o(1)}$.

| Range | Sufficient condition |
|---|---|
| $[4.1,4.127328]$, the [14,526 closed bands](../2026-12-28-bands/bands.txt), and $(4.216371,B_1]$ | none |
| Other points in $[4.1,4.49]$ | $\delta>0.06$ |
| $(4.49,4.52]$ | $\delta>0.08$ |

Here $B_1=4.324137906377829448\ldots$. The [proof of the thresholds](families.md#3-when-all-the-dimension-can-exit)
uses graphs with caps **below** the specified rational.
There is no assumption about connectivity of $X_q$ itself.
In particular if a rational in the conjectured interval
has a finite strictly positive derivative, then
$\delta=2s-1$ and the power density conclusion holds.

## Every width simultaneously

Write $x=q+\sigma r(1+y)$ with $0\le y\le1$ and $\sigma=\pm1$.
Fix $\epsilon>0$. Outside an exceptional set of $y$ of
$\tau$-dimensional Hausdorff content $O(r^\eta)$,
for some $\tau<1,\eta>0$, one has simultaneously
for every $a\le x\le b$ with $0<w=b-a\le r$
$$
   r^{2s-\delta_2-1+\epsilon}
       \ll \frac{d(b)-d(a)}{w}
       \ll r^{2s-\delta-1-\epsilon}.                            \tag{1}
$$
Here and in (2) use only the upper bound if $\delta_2=0$.
The lower bound works more generally for any **one** finite
paired family, replacing $\delta_2$ by its dimension and
omitting $\epsilon$ on that side.

Let $\mathcal A_{a,b}$ be the arm pairs in $X_b$ with
$h_0\in[a,b]$. Let $\mathcal P_{a,b}$ consist of those
coming from a periodic word with its unique maximum in a
least period at zero and strictly in $(a,b)$. For the
covering number in the maximum metric, on the same good set
$$
  r^{-\delta_2+\epsilon}
    \ll \frac{N_w(\mathcal P_{a,b})}{(w/r)^{1-2d(x)}}
    \le \frac{N_w(\mathcal A_{a,b})}{(w/r)^{1-2d(x)}}
    \ll r^{-\delta-\epsilon}.                                 \tag{2}
$$
Again one fixed family gives its own lower exponent. Constants,
saving and threshold for $r$ may depend on $q,\epsilon$ and
the family. No lower cutoff on $w$ occurs. Sharper results for
[4.1](../2026-12-28-scales/README.md) and
[4.3](../2026-12-28-rational-variation/README.md) use more structure. Here the two
exponents can differ in the estimates and we give no exact
density profile or constant.

## Proof

1. [Families, exits and their dimensions](families.md)
2. [Counting safe prefixes with a prescribed scale and sign](counts.md)
3. [Fixed widths and the all-width inequalities](widths.md)
4. [Intrinsic characterization and rationality](padded.md)
5. [Consequences, trace examples and checks](applications.md)

The [analytical inputs on smoothing and variation](../2026-12-28-absolutely/README.md)
are proposals in this draft. The implied rates are qualitative.
No positive-length interval is added to the registry.
