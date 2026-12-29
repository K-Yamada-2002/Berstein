# A power bound when the right endpoint is outside L

Let $(a,b)$ be a gap of $M$ with $4<a<b$, $a<c<b$ and $b\notin L$.
For some $\sigma>0$ and all large $Q$
$$
         [b-C_1/Q^2,b]\subset M[Q],\qquad
                   M[Q]\cap[c,b]\subset[b-C_2/Q^\sigma,b] .      \tag{13}
$$
For the lower inclusion consider any centered witness. Each
one-sided limsup belongs to $L$ by truncating the opposite
tail and shifting farther out. Thus it is $\le a$. A periodic
witness is impossible, so there is at most one other maximum,
and all remaining heights are separated from $b$. Apply (3)
of [the finite tests](ties.md#uniform-room-for-the-other-constraints).

For the upper inclusion use the marker and notation in
[the upper-part estimate](right.md). There is a finite graph
containing every central stretch with heights $\le b$, up to
a bounded loss of digits at each end, in which **every**
marked edge is transient. Indeed take a large window radius
and all edges whose minimum central height over the bounded
alphabet is $\le b$, increasing the radius beyond the marker
radius. This includes every window in the stretch. The height
of any bilateral path is at most $b+e$, with $e$ tending to 0
as the graph radius tends to infinity. Choose $e$ so that
$[a+\eta,b+e]$ misses the closed set $L$. A directed cycle
through a marked edge would give a periodic Lagrange value
there. Thus no finite path repeats a marked edge, and a fixed
constant $J$ bounds the total number of markers inside the
stretch.

Now use (8), with $(b-t)/2=\Delta$ and
$m=\lceil\log_2(128/\Delta)\rceil$. If $N$ exceeds a sufficiently
large fixed multiple of $m$, each side contains a run of at least
$2m+A^{2k}+2$ unmarked centers beyond its first $m$ digits, by
the bound $J$. At the start of such a run continue by repeating
an unmarked cycle after at least $m$ more digits. All sites after
the cut have height at most $a+2\eta$ and the earlier positions
change by at most $2^{1-m}$. This gives the two continuations
excluded in [the proof of (7)](right.md#if-a-finite-solution-remains-below-the-endpoint).
Hence $N=O(m)$. As $N\gg\log Q$, this proves the upper
inclusion in (13), including the initial case of (7) where
$\Delta$ was already bounded by a fixed inverse power of $Q$.

An improved exponent and a distinction between a connected
interval and other accepted values are possible on the
[previously classified ranges](fixed.md).
