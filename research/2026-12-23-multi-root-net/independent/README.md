# Independent composition and all-2 witness audit (2026-12-23)

Run from the repository root (the script paths are independent of the
current working directory):

```sh
python3 -B research/2026-12-23-multi-root-net/independent/audit.py
# Optional: regenerate and independently replay entries 12, 05, 02
# using the same fixed receipt/checker chain (C++20, Python, Node):
python3 -B research/2026-12-23-multi-root-net/independent/replay_representatives.py
```

The first command imports no repository proof or search modules. It uses
a 180-bit dyadic rational bracket for $\sqrt2-1$, backwards reciprocal
iteration with exact fractions (instead of continuant products), and an
event sweep over exact rational coordinates. It verifies all finite
all-2 witnesses, all nonmarked digits 3 of those witnesses, the
complement of the 14 recorded net covers, and the combination of
the net covers and witnesses even over the outward-rounded $2^{-60}$
target. It validates the strict guard margin even for the outward
rounded left endpoints, and requires sorted, nonoverlapping net gaps.
The event sweep checks all elementary open segments; since the
union of finitely many closed intervals is closed, this covers their
boundary points too.

This audit of the **composition** assumes the leaf-geometry and
guard results of each recorded net receipt. Those assumptions are
verified by the full parent replay procedure, not by this audit alone.
The optional second command regenerates a representative ordinary
net and two targeted nets from the pinned receipts, with the full
parent replay's separate finite guard and leaf checker.

## Markov and Lagrange membership for the all-2 witnesses

For finite arms $u,v$ written outwards from a central $3$, take the
bi-infinite string containing $u^{\mathrm{rev}}3v$, with all remaining
digits equal to 2. The neighboring tails are in $[1/4,4/5]$ (invariant
under the three reciprocal maps), so every digit 1 or 2 contributes
at most $2+2(4/5)=18/5$. Every other digit 3 is checked individually.
The central height $s$ is strictly above all these possibilities,
hence is the supremum, a Markov value in the ternary alphabet.

For Lagrange membership, concatenate copies of the finite block with
separating all-2 runs of lengths tending to infinity. For each fixed
position in the block, its two tails converge to the corresponding
tails of the bi-infinite all-2 string; there are finitely many such
positions. Thus all positions with digit 3 have limsup at most $s$,
while the marked positions approach $s$; other digits contribute at
most $18/5$ (a sufficiently late left finite tail satisfies the same
bound up to a vanishing error). This gives the same Lagrange value.
If an exact enclosure is $[l,h]$, its certified proximity interval
is $[h-\epsilon,l+\epsilon]$. No interval membership is inferred.

For the targeted nets, the discovery search starts with a subset of
the missing regions, but the recorded complement is recomputed by
the independent checker from the union of **all selected finite
leaf enclosures**. A search pruning bug cannot strengthen the
verified coverage. All enclosures have a certified width at most
$\epsilon$ and contain at least one actual value by liveness and the
marked-root guard. Endpoints of positive-length covered segments are
safe by closedness. The companion finite-padding guard establishes
the usual growing-arm Lagrange concatenation. The net complement
may contain the endpoint of an enclosure; the composition audit
covers the whole closure of the residual windows.
