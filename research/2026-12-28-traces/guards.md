# Coverage before the substitution and bounds after it

Use the notation of [the construction](proof.md). Take
$\epsilon=1/(2\cdot10^{13}+1)$ and $R=13$. The original center
$t_0$ need only be **one** value in the mesh tolerance of $t$.
All checks of new finite projections use Sections 2–4 of the
[directed-chain proof](../2026-12-28-mesh/proof.md) unchanged.
The height checks here are separate.

## Sources of the two original arms

|key|targets|source of $t_0$|states in this check|final cases with 2 / 3 safe digits|
|:--|:--|:--|--:|--:|
|fine|$[4.1,4.199]$ outside the local range|[five bans, 20 entries](../2026-12-28-mesh/fine.json)|11|19 / 5|
|local|$[4.1729,4.1751]$|[new projection](local.json)|13|0 / 6|
|mid|$[4.199,4.217]$|[new projection](mid.json)|11|0 / 1|
|tri|$[4.217,4.227]$|[three bans, 3 entries](../2026-12-28-forms/tri.json)|11|0 / 3|
|one|$[4.227,4.311783]$|[extra to 4.235](../2026-12-28-forms/extra.json), then [one](../2026-12-28-mesh/one.json)|9|4 / 75|
|transition|$[4.311783,4.312]$|[exact interval](../2026-12-28-seventh/README.md)|88|0 / 1|
|high|$[4.312,4.52]$|[exact Hazel interval](../2026-12-20-width/span.md#11-禁止語の場合)|28|31 / 764|

In the first five rows $|t_0-t|\le\epsilon$ and in the last two $t_0=t$.
The **mid** row uses the tri bans `131,2313,3132` and only the entry `11/11`.
The **local** row adds `12132,23121` to those bans and uses
[these six entries](edges.py). An entry gives the two fixed stems
and the suffix states **after** the stems. Internal occurrences of
a ban are allowed. The bounds below deal directly with all such digits.

For high, the 3 initial pairs and 807 subsequent pairs reduce to
795 distinct pairs. The full-digit state after each stem in the old
table maps to the new suffix state by forward simulation.
[The test](edges.py) follows all 87 transitions of all 34 reachable
pairs of states. A restriction of the next digit imposed by the
old table consumes no digits and only removes options. When that
digit is consumed its target is the ordinary target, by the
[definition of those restrictions](../2026-12-20-width/bud.md).
Thus every realized itinerary is among those tested for heights here.

## Checking a seam

Except for the transition row use [edges.py](edges.py). Let $i,j$
be the states on the right and left. For a seam $B_0$ written left
to right, permit arbitrary infinite outgoing paths at its two ends.
The two seam types are
$$
              x^*3w,\qquad (\bar x)^* s w .
$$
Only the displayed 3 in the first type can be omitted from the
competitor test. For each other 3 inside a seam evaluate both tails
by outward rounding from the enclosing intervals $I_i,I_j$ for
the outward paths. The extrema of the graphs are checked by the
[second interval calculation](../2026-12-28-mesh/audit.py).

To include all 3s outside the seam, collect possible inward tails
at each vertex. Insert $F_{B_0^*}(I_j)$ at $i$ and $F_{B_0}(I_i)$
at $j$. For each edge $a\xrightarrow h b$ insert $f_h$ of the
current interval at $a$ into that at $b$, taking hulls, until there
is no change. The outward grid is $2^{-40}$. This gives an invariant
enclosure. At any edge with $h=3$ one can add 3 to the upper inward
bound at $a$ and the upper outgoing bound at $b$. Digits 1 and 2
have height at most $2+2\sup I<3.59$.

Let $l$ be the lower target of this row less its tolerance, and
let $m$ be the lower endpoint obtained by enclosing
$3+F_w(I_i)+F_x(I_j)$. Then $t_0\ge\max(l,m)$. For each second-type
seam retained we check that its entire bound is strictly below
$\max(l,m)-1/28000$. The corresponding first-type check works
directly for local, mid and high. In the other mesh rows the
[previous guards](../2026-12-28-forms/README.md) give
$t_0/h>1.0001$ for every competitor of the chosen original center.
Thus $t_0-h>4.09/10001>0.0004$. Beyond the original stems the
bound is uniform for arbitrary allowed paths, by the outer part of
that calculation. For a position **in** an original stem we will
use the actual original word within radius $R$.

In fine, discard a cylinder if its enclosed central heights miss the
target range enlarged by $\epsilon$, or if the intersected enclosure
lies in $[4.1729+\epsilon,4.1751-\epsilon]$. The latter forces $t$ into
the independently covered local row. If neither orientation yet gives
two digits, split the wider arm by **all** outgoing edges and repeat.
There are 5 splits, 2 exclusions by range, 4 by the local test and 24
accepted cases. The depth check permits at most four splits along a path.
This refines the stems and their states together, so paths after a
split remain paths in the original graph.

## Connecting the outward paths in both directions

For the five mesh rows set $H=2^{45}$, for high set $H=2^{44}$.
Follow the original arms to the shortest prefixes $U=wA,V=xB$
with $Q(U),Q(V)\ge H$. Both continuants are $<4H$.
The checked bound $\max(Q(w),Q(x))4^{R-1}<H$ ensures at least
$R$ additional digits on each arm.

At the two resulting states $p,q$ we need $C$ such that $ACB^*$
and $BC^*A^*$ are readable from $i,j$ respectively. Start with all
state pairs $(a,q)$. Repeatedly delete any pair for which some incoming
edge $q'\xrightarrow h q$ has no corresponding edge
$a\xrightarrow h a'$ with $(a',q')$ still present. At the fixed
point every finite path ending at $q$ can be read in reverse from
$a$, by induction. Find a word $C$ of length at most five with
$$
        (p\cdot C,q),\ (q\cdot C^*,p)
$$
in this relation. Both readings must exist. This succeeds for
**all** state pairs in each of the six graphs, with $Q(C)\le4$
in the mesh rows and $\le5$ in high. It follows that
$Q(P)\le4Q(U)Q(C)Q(V)<2^{98}$ in all cases.

Every seam is separated from the next one by at least $2R$ digits
of $D_0$. A radius-$R$ window about a site inside a seam meets only
that seam. For an original stem the window around each of its digits
agrees with the actual chosen original word. At a site of $D_0$ take
the nearer seam, reading the connecting path from that end. The window
cannot reach the other seam. Complete the paths from the nearer seam
to infinity in the tested graphs. They have no dead ends. This copies
the window into a single-seam configuration, with the outer bound
available even when the resulting central height changes. The height
error is at most $2/Q(1^{13})^2=2/377^2$.
The checks also find from every state a path of length at most four
to a 2 loop. At either extreme of a finite chain, replace the missing
connecting path by such a continuation ending in all 2s. The same
comparison to the last seam works there. For padded chains retain an
ordinary seam at each end, so these changes never shorten an original
marked arm.

## The transition row and the exact lower endpoint

Use the [simplified language](../2026-12-28-seventh/README.md)
of 88 states, 221 edges, $w=1231$ at state 32 and $x=111111$
at state 1. Here $(\bar x)^*=11112$. The height test for the first
seam already bounds all competitors by $E$. For the second seam
[endpoint.py](endpoint.py) repeats the [extremal-path computation](../2026-12-28-escape/guard.py)
for each $s=1,2,3$, changing only the fixed seam in both directions.
At each external 3 the two extremal infinite paths maximize the
two tails separately in the inward/outward graph. The inward path
may traverse the seam and then follow the opposite graph arbitrarily
far. Each calculation gives the same two top edges out of 68
candidates. The two heights are compared exactly in $\mathbb Q(\sqrt{10})$
and equal $E$ in that upper enclosure. Other 3s **inside** the
new fixed seams are bounded even with unrestricted ternary tails
by $4.3$. Here $4.311783-E>1/28000$.

Set $H=2^{30}$ and take the prefixes as before. Each new terminal
state has a pad to state 16 where 2 can repeat, of continuant at
most 22. Use
$$
          C=\operatorname{pad}_p\,2^R\,(\operatorname{pad}_q)^* .
$$
A window about a 3 on either side of the run of 2s cannot see past
it. Use the appropriate single seam with its extension by all 2s.
The continuant satisfies
$$
   Q(P)<4(4H)^2\cdot4\cdot22^2 Q(2^{13})<2^{98}.
$$
For an exact target $E<t<4.311783$ the same argument works with
arbitrarily large $R$ and then sufficiently large $H$, without the
last denominator restriction. This is used only for density.

Finally, $\epsilon+2/2^{90}<5\cdot10^{-14}$ for the five mesh rows,
and $2/2^{60}<5\cdot10^{-14}$ for the exact ones. These and the
rational margin inequalities are tested by [replay.py](replay.py)
and its two arithmetic modules.
