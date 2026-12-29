# Recognizing a countable part of the Markov spectrum

We use the classical Markov and Lagrange spectra on the whole
positive integer alphabet. The question $M'=M''$ is discussed
in [Erazo, Jeffreys and Moreira, Section 2.3](https://arxiv.org/pdf/2405.20581#page=11).
Their theorem on good intervals is not an assumption here.
In particular we impose no interpolation condition or numerical
lower bound on the height.

For a bilateral digit word $w$ use
$$
 h_i(w)=w_i+[0;w_{i-1},w_{i-2},\ldots]+[0;w_{i+1},w_{i+2},\ldots],
 \qquad H(w)=\sup_i h_i(w).
$$
Write $X_b=\{H\le b\}$. At bounded heights one has a finite
alphabet. The site functions are continuous there, with error
at most $C2^{-k}$ when the $k$ digits on either side and the site
digit are fixed. This follows from $|F'_v|\le Q_v^{-2}$ on $[0,1]$
for the continued-fraction prefix $v$ with continuant $Q_v$,
and $Q_v\ge 2^{(|v|-1)/2}$. Every finite Markov value has
a centered witness $h_0=H$ by shifting to near-maximal sites
and using compactness. The same argument shows that $M$ is closed.

## The two thresholds

Let $0<a<b$ with $b\notin M$. We will consider $M\cap(a,b)$.
A finite forbidden-word graph $Y$ presents $X_b$ exactly, and
$\max_{X_b} H<b$ when $X_b$ is nonempty. Here and below the
maximum over a compact shift means the maximum of the continuous
site function $h_0$ on it, since shifts are allowed.

For example take digits at most $\lfloor b\rfloor$. Allow a
block of length $2k+1$ if a rational lower bound on the middle
height using $k$ digits and exterior $[0,1]$ is at most $b$.
All of $X_b$ is present and every word admitted by these blocks
has $H\le b+C2^{-k}$. For large $k$ the gap at $b$ gives
equality of the shifts. One can certify the graph without
knowing a gap size, by checking that its maximum is strictly
below $b$. It is also possible to give any finite forbidden
list which excludes only words forced to exceed $b$ and to
check the maximum in the same way.

We use an overlap graph, with vertices long centered blocks
and edges given by unit shifts. Take a large enough block size
to retain the forbidden list and assume that every vertex is
on a bilateral path. Larger block recodings are allowed.
Thus a vertex determines a site digit, arms on the two sides of a
vertex can be chosen independently, and a bilateral label sequence
determines its path. In particular a simple cyclic component has
a single periodic word up to shift. A cyclic component means a
strongly connected component with a cycle, and **branching** means
cyclic and not a simple cycle. The first and last components
of a bilateral path are cyclic, even for a path which stays in
one component. "First" refers to the direction from past to future.

For each cyclic component $C$ put
$$
                  p_C=\max_{w\text{ in }C}H(w).
$$
For each ordered pair $C,D$ of cyclic components with $D$
reachable from $C$ (including equality), put
$$
 p_{CD}=\sup\{H(w): w\text{ has first component }C
                          \text{ and last component }D\}.
$$

These numbers are exactly computable. For $p_{CD}$ take the
vertices reachable from $C$ and able to reach $D$, with all
edges between them. Every finite path there extends to one with
the specified first and last components. Maximizing $h_0$ on
this compact graph therefore gives $p_{CD}$, whether or not
the supremum is attained with those ends. The same graph
restricted to $C$ gives $p_C=p_{CC}$. At each vertex maximize each
fraction separately. Favor the smaller digit at odd positions and
the larger at even ones, starting with 1. Retain the set of next
vertices for that digit with infinite extension. A repeated set
and parity gives an eventually periodic expansion. All comparisons
are between real algebraic numbers of degree at most four or with
the input thresholds. Use rational or algebraic inputs for a
finite test.

## The test

**Proposition.** $M\cap(a,b)$ is countable if and only if
$$
\begin{split}
      p_C &\le a &&\text{for each branching }C,\\
      p_{CD} &\le \max(a,p_C,p_D)
           &&\text{if at least one end is branching}.             \tag{1}
\end{split}
$$
When either inequality fails, $M\cap(a,b)$ contains a bi-Lipschitz
image of a positive-dimensional continued-fraction Cantor set.
When (1) holds, $L\cap(a,b)$ is finite.

We give details, including why a maximum from an end of a
connecting path does not produce a false positive.

### Two variable loops below a component maximum

In a branching component choose a vertex with two different
outgoing edges within the component. Return to the vertex on each
branch, first stopping at the vertex. The two loops can be made
of the same length by taking powers. Their concatenations in either
time direction give positive-dimensional sets of arm values.
In the forward direction, distinct first edges append distinct
digits. With centered labels there is just a fixed delay at a fixed
vertex. Equivalently take the two equal-length distinct return words
of centered labels, appending a common loop first if necessary
so that the length exceeds twice the vertex radius. Different paths
between the fixed endpoints then give different label words by
overlap. The reverse direction uses the reversed graph. At a
first difference the digit intervals have a positive gap on
the bounded alphabet, and a common prefix of length $n$ contracts
distances by at most an exponential factor in the lower-bound
sense, $|F_v(x)-F_v(y)|\ge c^{-n-1}|x-y|$ for a fixed $c>1$.
Equal probability on the two loop choices proves positive dimension.

We can arrange a common strict upper bound $p_*<p_C$ on the
maxima of all bilateral loop concatenations. Indeed the set of
words in $C$ with $h_0=p_C$ is finite, each with eventually
periodic arms by the preceding maximization. They have only
a bounded number of distinct subwords of any given length
wholly in their periodic ends, and $O(n)$ length-$n$ subwords
in all. The two free loops give exponentially many words.
Choose a word missing from all these maximizing words. Append a
common closed path containing the chosen word to each loop.
The compact shift consisting of concatenations and their shifts
has the chosen word at bounded spacings. No member maximizes at
the origin. Maximizing there proves the strict upper bound.

### Moving a tail

If $p_C>a$ with $C$ branching, fix a long central block from
a maximizing path in $C$, forcing
$h_0>\max(a,p_*)+\delta$ for some $\delta>0$. Join both ends
to these new loops within $C$. Fix one of the two infinite
exteriors and allow unrestricted loop choices on the other.
All sufficiently remote sites have height below the forced
central bound, uniformly by the window estimate and $p_*$.

If the second inequality fails, fix a path with the specified
ends having a site above $\max(a,p_C,p_D)+\delta$. Retain a
finite middle forcing that inequality with a smaller positive
margin and extending into both end components. Vary the infinite
tail within the branching end, with two free loops there.
The other end is fixed. Again the remote heights are uniformly
below the forced bound, now by $p_C,p_D$ and the window estimate.

In either case the supremum is the maximum of finitely many
site functions. Fix enough initial loops on the variable side
to put the remaining choices beyond all these sites. In the coordinate of the varying tail, taken
past this finite middle, each is a fractional-linear function
of nonzero derivative. Two distinct such functions can switch
order at only finitely many points. On a small loop cylinder
avoiding these points the maximum is bi-Lipschitz. All values
are in $(a,b)$ by the choice of $Y$. This proves necessity
and the dimension claim.

### Countability

Assume (1). For paths with one branching end and $H>a$,
the other end must be a simple cycle of maximum above $a$.
That periodic end forces $H\ge p_{\rm cycle}$ by taking a
limit along it. The second bound in (1) gives equality.
All paths with two simple ends are eventually periodic
on both sides, giving only countably many words. Finally,
the positive end of any bilateral path lies eventually in
one component. To use this for $L$, take a one-sided expansion
with limsup in $(a,b)$. Its sufficiently late windows obey
the graph tests for $Y$, using the strict gap to $b$ and
the vanishing error of truncating the past. In detail, on the
tail the digits can be restricted to $\lfloor b\rfloor$ and
a forbidden block forces a site above $b$ even with the finite
past exterior, which belongs to $[0,1]$. Equivalently any
forbidden block occurring infinitely often would occur in a
bilateral limit with $H<b$. A branching component on the
eventual path gives limsup at most $a$ by (1). A simple one
gives a fixed periodic maximum. This proves finiteness.

## Local consequence

If a point has a neighborhood in which $M$ is countable,
choose $a,b$ about the point inside it, with $b\notin M$.
After shrinking, (1) holds. On the other hand, if every
neighborhood meets $M$ uncountably, **each** contains a
positive-dimensional Cantor set in $M$. Indeed, if some
subinterval is contained in $M$, this follows directly.
Otherwise choose gaps on both sides of the point within
the neighborhood, and use the failed test. No uniform positive
lower bound on the dimensions is asserted.
