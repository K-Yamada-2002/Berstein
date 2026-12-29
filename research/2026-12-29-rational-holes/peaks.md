# Many forced digits near a strict fiber

Use the circle, signs and components of the [width theorem](README.md),
with $4.1\le t\le4.32$. Take any irredundant finite cover of
the circle by components of $U$ and $t-U$, at finite or infinite
order. Write $n_i$ for their representative denominators in cyclic
order. Call $i$ a peak if $n_{i-1},n_{i+1}\le n_i$, including ties.
This definition concerns denominators only. At each such index, on
undoing a reflection if needed, we have representatives of
denominators $a\le b$ on the two sides, the second extending the
first by a digit 3 and possibly further digits. In particular
$b\ge3a$. The first expansion can use the alternative ending in 1.

## A local criterion

Assume that points $x_j$ in an arc of length $L<1/4$ satisfy
$$
        x_j\notin U,\qquad x'_j\notin t-U,\qquad
        |x_j-x'_j|\le h .
$$
Allow the pairs to have either orientation, using one lift of
the arc and including the mates in the arc. Use an increasing list
of $x_j$ with consecutive spacing $\ge4h>0$. Then there is an
absolute $C$ such that if the list has more than
$$
                      C(1+\log(L/h))
$$
points, this arc contains **three consecutive entire components
with the middle one a peak**. In particular
$$
             n_i\ge b\ge 3a,\qquad a>\sqrt{0.42/L}.             \tag{5}
$$

To prove this, first consider any three consecutive components
with monotone denominators. Let the two outside denominators be
$a\le b$, the middle one $m$. With $r=a/b$ and determinant $d$
as in the [width theorem](README.md), the outer representatives
can be separated by at most the sum of the two facing radii and the
entire middle length, using appropriate lifts. If the same-color
components were the very same this would give a two-component cover,
which is impossible. Hence
$$
             dr<0.266+0.255r^2+0.499(a/m)^2 .
$$
For $d\ge2$ this rules out $r\ge0.79$. For $d=1$ the parent
bound gives $r<0.79$ directly. In a monotone portion, reading
from the small denominators, each two steps therefore increase
the denominator by a factor $>1/0.79$.

Restrict to the components meeting the arc, traversed in order.
If a boundary meets two, keep both. For clarity one can use
the periodic lift of the chain: a component of length $<1/2$
cannot meet two different copies of the arc. Apart from at most
two components at each end, all are contained in the arc.
The $x_j,x'_j$ in each pair belong exclusively to opposite
colors. Thus a component containing an $x_j$ cannot contain
a different $x_k$ with $|k-j|\ge2$, because it would contain
a mate in between. In fact any one component contains at most
two of the listed $x_j$.

Suppose no such triple exists. On the consecutive sublist of
entire components, the denominators decrease then increase,
allowing one equality at the bottom (a switch from increasing
to decreasing, or any other equality, gives a weak local
maximum in the interior). Split into at most two monotone
portions. Every component has length $>0.42/n^2$ by its own
forbidden interval. In each portion the first denominator read
from the smaller end is therefore $>\sqrt{0.42/L}$. The sum of
lengths from index $2k$ onwards, starting at 0 in that direction,
is bounded by
$$
         \frac{2\cdot0.499}{0.42(1-0.79^2)}L\,0.79^{2k}.
$$
For $k=O(1+\log(L/h))$ this is $<h$, so the remaining connected
tail has at most one listed point. Counting the initial components
and the bounded number of end components proves the criterion.

## Uniformly in the position on a rational fiber

Let $q=4.1$ or $4.3$. Write $E$ for the first coordinates of
the [full marked fiber](../2026-12-29-tangencies/pasts.md)
$\Gamma_q$ with $q=3+x+y$. This set is Ahlfors $\delta$-regular,
$$
 \begin{array}{c|cc}
 q&4.1&4.3\\ \hline
 \delta\text{ (strict lower bound)}&0.24449384479379&0.316859440881258 .
 \end{array}
$$
The projection is isometric in the maximum norm. Alternatively
take $q=4.31$ and the first coordinates $E$ of the
[187-pair construction](../2026-12-29-thresholds/middle.md).
In the latter case $E$ carries a probability with the ball upper
bound $C r^\delta$ for some $\delta>0.13$. At each of its points,
at all small scales $L$ and $0<h\ll L$, there are at least
$c(L/h)^\delta$ points of $E$ within $L/4$ separated by $4h$.
Indeed stop first at a prefix of diameter at most $L/4$ and
comparable to $L$ on the index coding. The tail has the same
separated iterated system, and the projective map from it to
this prefix has derivative comparable to $L$. Apply the probability
upper bound there to a maximal packing. The same local packing
conclusion is immediate from regularity in the first two cases.

In all cases there is a common strict upper bound $q-\eta$ for
the noncentral heights of the specified pairs. For $t$ sufficiently
close to $q$, both $x$ and $y$ then avoid $U$, even at infinite
order. In fact, if e.g. $x$ fell in a removed interval with
center $p/n$, then $p/n$ would be a convergent. For
$u=|x-p/n|<1/(2n^2)$ this would give $n^2 u(t\mp u)<1$
whereas the [height identity](../2026-12-28-forms/criterion.md)
gives $n^2u(q\mp u)\ge q/(q-\eta)>1$. For small $|t-q|$ this
is impossible. Thus $x'=x+t-q=t-y$ modulo 1 avoids $t-U$.

Put $h=|t-q|>0$. Choose a sufficiently large constant $D$
so that $cD^\delta>C(1+\log D)$. For every $x\in E$ use an arc
of length $L=Dh$ centered at $x$. The local criterion gives (5)
inside each of these arcs. Taking a separated family of arcs
by the probability upper bound proves the following.

**Conclusion.** In the stated range, if $t\notin M$ and $t$ is
sufficiently close to $q$, every such cover has at least
$c'|t-q|^{-\delta}$ pairwise disjoint triples forcing the digit
3, with all three denominators $\gg |t-q|^{-1/2}$. The locations
can be required within $O(|t-q|)$ of the fiber and include a triple
within that distance of **every** point of $E$. In particular
both a finite-order certificate and a cover at infinite order
must exhibit this growth. No bound on the largest denominator
relative to $|t-q|^{-1/2}$ from above is asserted. The conclusion
concerns a hypothetical omission from $M$, not just an omission
from $L$.
