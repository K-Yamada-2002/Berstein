# Looking the same distance in both directions

Work on stationary bi-infinite paths of the ordinary 34-state graph.
There are no extra bans except tests attached to the triggers
[listed here](README.md). A test of radius $k$ at $i$ inspects
the whole path of length $2k+9$ consisting of $k$ edges, the
fixed trigger $z_i$, and $k$ more edges. The initial ordinary state
is part of this information. There is no testing elsewhere.
A test may reject any subset of these finitely many paths.

Given a fixed window, the maximum and minimum at its mark are
computed over the **original graph**. This is possible by taking
the alternating extremes at the two ends independently.
Call a window safe if its maximum is $\le D$, high if its
minimum is $>D$, and mixed otherwise. Define $X_k$ by admitting
the safe windows and rejecting all others.

**Claim.** $X_k$ is the largest path set of height at most $D$
in this class for $k=0,\ldots,12$.

Sufficiency follows from the [exhaustive comparison](proof.md)
since a strict exceedance requires a trigger. A universally high
window cannot occur in a path set of height at most $D$.
The point requiring care is a mixed window. It might in principle
be possible to prohibit another trigger nearby and thereby keep
just a safe part of this window. We verify an obstruction:
every mixed window considered here has a path with a **single**
trigger and height $>D$ at that trigger. Thus the test must
reject that window itself. At $k=0$ the single-exit witnesses
in [checked.json](checked.json) suffice.

Here is the calculation for the other windows.
[windows.py](windows.py) starts with one row for each source.
At $k=0$ there are two safe rows at 30, 31, one high at 20,
and nine mixed. Extend only mixed windows by all incoming
and outgoing edges. The first two types are inherited by all
extensions so this does not omit any mixed case. Use $[1/4,4/5]$
enclosures for early comparisons and the extreme arms in the
remaining comparisons. Exact ties with $D$ use the same infinite
pair as in the proof of the maximum rule.

|$k$|newly safe|mixed|newly high|
|--:|--:|--:|--:|
|1|18|12|24|
|2|43|17|33|
|3|67|38|72|
|4|173|72|118|
|5|249|118|276|
|6|509|214|441|
|7|828|420|823|
|8|1873|842|1420|
|9|2292|1584|3562|
|10|6757|3297|4574|
|11|9498|6059|14520|
|12|25324|11820|17771|

For the single-trigger witnesses, keep the memory of all
36 exit words. In the graph with all 36 prohibited there
are 47 live vertices, in one strong component. In a window
$(m,u,i,z_i,q,n)$, $m,n$ are the starting and ending
ordinary states, with $u$ written inward and $q$ outward.
Choose a lift of $m$ in this live component. Check that reading
$u^{\rm rev}z_iq$ returns to the live component and has only
the intended completion, at index $k+9$ starting from zero.
The lift remembers the actual past including across the join.
Compute extremal tails in the component at the two ends of the
window. For every mixed case a choice gives height $>D$.
The [record](windows.json) contains a digest of the windows,
chosen vertices and eventually periodic high tails at each
radius. The verifier regenerates all witnesses and comparisons.

The path sets increase since every safe window has only safe
extensions. At each positive radius the same construction gives
a path with only one trigger at a newly safe window, hence in
$X_k$ but not $X_{k-1}$. Finally the last example in the record
has just one trigger at a mixed window of radius 12 with actual
height at most $D$. There are no other possible exceedances, so
it belongs to $S_D$ but not to $X_{12}$. All the $X_k$ have
maximum exactly $D$ by the trigger-free pair in the maximum
rule. No uniform assertion about isolation at larger radii
is inferred from the finite tests.
