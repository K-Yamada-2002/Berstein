# A sign certificate at exponent one half

Use $X_t$ for the two-sided digit sequences with every Perron
height at most $t$. The projection on one arm, by digits after a
cut, has dimension $d(t)$. For the comparison with ordinary
Lagrange sublevels see [the dimension argument](../2026-12-30-moving/heights.md).
We only need the continuant criterion, [recalled here](../2026-12-28-components/support.md#1-dimension-facts).
All caps below are in $(3,7/2)$.

## Two inclusions of languages

For the outer approximation, any sequence in $X_t$ has digits
at most 3. A 3 has two neighboring fractions at least $1/4$
and hence is impossible. With digits 1 and 2 the interval
$J=[3660,7321]/10000$ is invariant under both
$F_a(x)=1/(a+x)$, so all tails lie in it by contraction.
For every proposed ban $w$ there is a position labelled 2
with
$$
         2+\min F_u(J)+\min F_v(J)>t ,
$$
where $u,v$ read the other digits to the left and right
in order outwards. Both endpoints are evaluated exactly.
All of $X_t$ is therefore in the shift avoiding the list.

The proposal algorithm splits whichever arm has the wider
current interval, retaining a pair up to reflection. Words
containing a known ban can be omitted. Undecided pairs at a
depth cutoff are added, in both orientations, for the inner
list only. Nothing about the sufficiency of that cutoff or
the completeness of this traversal is needed.

For either list the graph remembers the longest suffix that
is a proper prefix of a ban, possibly empty. On appending a
digit check every suffix for a ban before choosing the new
state. A forbidden occurrence ends at the first rejected
step, and conversely every new forbidden suffix is detected,
since its prefix was a suffix of the old memory. Proper
prefixes are checked to have no forbidden suffix. This also
excludes an internal ban by applying the check to a shorter
prefix. This detector works on bilateral words by bounded
memory. Removing sources and sinks preserves exactly the
bi-infinite paths. The remaining graph is checked strongly
connected. Grouping by successor classes, with a special
missing edge value, stops only when every vertex in a class
has precisely the indicated labelled transitions to classes.
Thus paths project and all finite paths lift from any
representative, so all bilateral paths lift by compactness.

For the inner approximation work directly with the reduced
graph. Every 1 is harmless as its height is below 3.
At each edge $i\xrightarrow{2}j$ bound the left fraction at
$i$ on reversed edges and the right fraction at $j$ on forward
edges. In each orientation start with upper bound 1 at all
vertices and apply the following two steps 52 times, with
$B=2^{136}$ and bounds in units of $1/B$.
$$
 L_i=\min_{i\xrightarrow{a} j}\left\lfloor
       \frac{B^2}{aB+U_j}\right\rfloor,\qquad
 U'_i=\max_{i\xrightarrow{a} j}\left\lceil
       \frac{B^2}{aB+L_j}\right\rceil.
$$
Decreasing monotonicity proves the enclosure at every step.
The maximum of 2 plus the two upper bounds is strictly
below $t$. This proves the reverse inclusion for the inner
graph, without any restriction on where a maximum occurs.


## What the pressure sign proves

Use the slightly larger invariant interval $[1/3,3/4]$,
and the coordinate $u=1-2x\in I=[-1/2,1/3]$. On a
finite graph with outgoing digits 1 and 2, possibly missing,
define the positive linear operator
$$
 (\mathcal L p)_i(u)=\sum_{i\xrightarrow{a}j}
 \frac{2}{2a+1-u}\,
 p_j\left(1-\frac4{2a+1-u}\right).
$$
The weight is $|F'_a(x)|^{1/2}$. A length $n$ path reading
$w=a_1\cdots a_n$ contributes the square root derivative of
$F_{a_n}\circ\cdots\circ F_{a_1}$. Its denominator lies
between $Q_w$ and $2Q_w$ by reversal invariance of the
continuant and the bottom row formula. The number of
repetitions of any label word is bounded by the number of
vertices by determinism, and all paths in the core extend
bilaterally. Thus for any continuous positive vector $p$,
the sum of $(\mathcal L^n p)_i(u)$ over $i$ is comparable
uniformly in $n,u$ to
$$
      \sum_{w\text{ allowed},\ |w|=n} Q_w^{-1}.
$$
If $\mathcal Lp<p$ on every vertex and all of $I$, compactness
gives $\mathcal Lp\le c p$ for some $c<1$. Iteration gives
negative pressure at $1/2$. The reversed strict inequality
gives positive pressure. In either case the sign persists
in a neighborhood of $1/2$ since $Q_w\le 3^n$.
The dimension criterion gives a strict inequality on the
corresponding side of $1/2$. This applies to the outer
graph for the smaller cap and the inner graph for the larger.

## Exact signs

[pressure.py](pressure.py) proposes an integer polynomial
$p_i(u)=\sum_{k=0}^m c_{ik} u^k$ for each vertex. It iterates
a truncated series in fixed-point arithmetic packed into large
integers, starting from constant functions. Only the output
integers are used as witnesses. Check
$$
                c_{i0}>\sum_{k=1}^m |c_{ik}|2^{-k}
$$
at every vertex for positivity. Set
$$
 D=6+6z,\quad U=-3+2z,\quad V_a=(2a+1)D-U,
 \quad W_a=V_a-4D .
$$
For $0\le z\le\infty$, $u=U/D$ covers $I$. Multiply
$(\mathcal Lp-p)_i(U/D)$ by $D^m(V_1V_2)^{m+1}$.
The resulting integer polynomial is
$$
 \sum_{i\xrightarrow{a} j} 2(DV_{3-a})^{m+1}
     \sum_{k=0}^m c_{jk} W_a^k V_a^{m-k}
 -(V_1V_2)^{m+1}\sum_{k=0}^m c_{ik} U^kD^{m-k}.
$$
Every coefficient through degree $3m+2$, including leading
and constant, must be strictly negative for the outer graph
and strictly positive for the inner graph. This also proves
the sign at the right endpoint by taking leading coefficients.
The reported minima are raw signed integer margins after
clearing the indicated denominators.

## Independent check

[audit.py](audit.py) loads only the exported words, edges
and integer coefficients. For the outer side it multiplies
the word matrices again, builds a trie with failure links
and maps the surviving vertices onto the given graph,
checking all surviving edges. This homomorphism suffices
for the upper bound. For the inner side it finds the
maximal left and right words of length 88 by alternating
lexicographic order (prefer 1 at odd positions and 2 at
even positions). The bit scores used in the recursion
preserve this order even for multiple edges of the same
digit. The upper bound uses a real tail of 1 after 88 digits.

The second sign test stays in the original $u$ coordinate.
For $h=2a+1$, use $g_0=2/(h-u)$ and
$(h-u)g_{k+1}=(h-4-u)g_k$. Taylor coefficients through order
$N=84$ are computed exactly after multiplying by $15^{N+m+1}$.
On $|u|=3/2$ we have $|g_k|\le 2\cdot 2^k$, since
$|h-4-u|/|h-u|\le 5/3$. The Cauchy estimate on $|u|\le1/2$
bounds each omitted series by $2^k/3^N$ after summing the
geometric series. For each vertex the constant coefficient
of the signed residual must exceed the sum of absolute
nonconstant coefficients weighted by $2^{-j}$, plus the sum
of all tail bounds weighted by $|c_{jk}|$ over outgoing
edges and powers. The audit gives the smallest difference
multiplied by $15^{N+m+1}2^N3^N$. No packed arithmetic,
floating-point estimates or Bernstein coefficients enter
this check.
