# Projective returns outside the current sum of hulls

28 December 2026. Exploratory base `e5b865a7d7460e6ad0ab802131e46a21d47df002`,
writing after `a2b1fca3b0f822f16ee735d91ca42425ef1e78cb`.
Upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` unchanged.

We give alternative hypotheses for the
[conditional return theorem](../../theory/verified/2026-12-26-projective-returns/return-with-rewrites.md).
They allow **arbitrary bounded signed heights**, even while erasing
more letters than are appended. This concerns viability of rewrites.
It does not prove the existence of a returning region at 4.1.
[Experiments](experiments.md) did not close the lower models.

## Conditional lemma

Use exactly the finite directed graph and notation of the
[earlier theorem](../../theory/verified/2026-12-26-projective-returns/return-with-rewrites.md).
In brief, the graph is strongly connected, has an odd length cycle,
and each continued-fraction tail set $K_i$ contains at least two
points. For the two finite paths $U,V$ starting at $i,j$, write
$[A,A+w]$ and $[B,B+v]$ for the hulls of
$$
   P_r F_U(K_{\mathrm{end}(U)}),\quad
   \lambda P_s F_V(K_{\mathrm{end}(V)}),\qquad
   P_r(x)=x/(1+rx),\quad \lambda>0 .
$$
Write $z=(t-A-B)/(w+v)$, and use actual past shapes, orientations
and the prescribed suffix memory $m$. At most $m$ edges per arm
can be removed and a bounded number appended at each step.
The starting shapes $r,s$ may vary near realizable ones, i.e.
continued fractions given by infinite pasts in reverse order.
A local rule must work for **all** represented physical data
of a state, with exact legality when changing the endings.

Suppose that the set $D$ of accepted local data satisfies the
open-box condition of the earlier theorem at a realizable pair
of terminal pasts. In particular the two current shapes, ratio
and height can vary in an open box with fixed finite past suffixes,
orientations and auxiliary label. Suppose also that
$$
                  |z|\le C,\qquad C^{-1}\le v/w\le C
$$
on $D$. For each accepted pair of paths of lengths at least $m$,
a legal move into $D$ is available, retaining $r,s,\lambda,t$,
with one of the following progress rules fixed throughout.

1. The first path is nondecreasing in lexicographic order, using
   fixed orders on outgoing **edges** and placing proper prefixes
   first. The full data of finite paths and auxiliary label can
   be chosen without repetitions, as long as the paths stay long
   enough. For example, strictly increase the lexicographically
   ordered pair of paths. The designated path is the same physical
   arm throughout, even under changes of chart order.
2. A sum of real edge weights on the two paths, plus a bounded
   function of their terminal states and finite labels, increases
   strictly. The weights may differ between the arms and need
   not be positive. There exist two nonempty cycles $u,v_0$,
   one on each arm, with
   $$
        \frac{W_1(u)}{\log\rho(F_u)}
             +\frac{W_2(v_0)}{\log\rho(F_{v_0})}>0 .
   $$
   Here $\rho$ is the spectral radius of the product of standard
   digit matrices and $W_i$ sums the corresponding edge weights.
   A nondecreasing score with an additional rule preventing
   repetitions also works.

Then [condition (H)](../2026-12-21-transfer/README.md) holds.
There are starting vertices and an open neighborhood of realizable
shapes and of a nonzero coefficient over which the two transformed
Cantor sets have a common nondegenerate closed interval in their sum.

## Proof

At each terminal past take a long fixed suffix, at least as long
as the prescribed one, so every earlier shape in $[0,1]$ lands
in the indicated open box in that coordinate. This follows from
uniform contraction of continued-fraction cylinders in the
reversed order. For each starting vertex take a realizable
shape strictly in $(0,1)$. The outgoing path may be chosen freely
from that vertex.

First arrange starting paths of comparable unscaled width tending
to zero, with the chosen terminal suffixes and both length parities.
Recall that the width on an arm before the factor $\lambda$ is
uniformly comparable to $Q_U^{-2}$, since the final $K_i$ have
positive diameters, there are only finitely many, and the
derivatives of $P_r$ stay between $1/4$ and 1 on $[0,1]$.
Boundedly many extra edges change the size by bounded factors.
From any vertex one can reach a prescribed suffix in either
parity with bounded cost by strong connectivity and an odd cycle.

For rule 1 begin the first arm with the initial $N$ edges of the
largest infinite path in lexicographic order, always taking the
largest available outgoing edge. On the second arm take any
infinite path and stop when its continuant first reaches that
of the first prefix. The overshoot factor is at most 4. Append
connections and the fixed suffixes as above.

For rule 2 start at the cycle bases. Repeat the first cycle
$N$ times and the second the nearest integer to
$N\log\rho(F_u)/\log\rho(F_{v_0})$ times, then append connections
and the suffixes. For a fixed nonempty word $w$ the bottom-right
entry of $F_w^n$ is comparable to $\rho(F_w)^n$, with
$\rho(F_w)>1$. Indeed the nonnegative matrix has positive square,
and determinant of absolute value 1. The two widths are comparable
and the initial score tends to positive infinity by the displayed
sign condition.

In either case choose $\lambda$ to put the ratio at an interior
value in the box. It stays bounded above and away from zero
uniformly in $N$. Choose $t$ for the desired signed $z$ in
the open box. There is no need to put it above $A+B$.
For any accepted pair with one path of length at most $m$,
one width has a positive lower bound independent of $N$, and
so has the other by the ratio bound. Thus both lengths are
uniformly bounded in this case. These bounds hold also in a
fixed slightly larger range for $\lambda$.

Choose $N$ sufficiently large. Under rule 1 the first $N$
edges of the first path can never be lost. A different edge
at the first difference would make the path smaller, and
stopping earlier would give a proper prefix. Under rule 2
the initial score exceeds the maximum over the bounded pairs
just described. Hence in both cases **neither arm can reach
length at most $m$**, even on the landing of a move. We can
continue indefinitely.

Only finitely many data of bounded total length exist. No
repetitions and the width ratio bounds force both widths to
tend to zero. At each stage extend both finite paths arbitrarily
to infinite paths. The sum differs from $t$ by at most
$(1+C)(w+v)$, whether or not the current hulls admit any
representation. Compactness of the original sum gives membership.
Keep this finite $N$ and the starting paths while varying the
four starting parameters near the chosen values. Continuity
preserves the initial box and the strict protections above.
A product neighborhood with a smaller closed interval in the
height coordinate gives (H).

The open-box hypothesis is for constructing an interval of
parameters. A pointwise version is immediate for prescribed
starting words with a separately proved protection against
shortening too far. Conversely bounded $z$ alone does not
protect long prefixes. Moving only to a larger ancestor hull
can keep the normalized height bounded while eventually
exhausting the history.

## Two exact physical entries

[The calculation](outside.py) uses the
[existing return table](../2026-12-28-rewrite/return.md) after
one shortening move. Words are read outwards from a central 3.
The full input cylinders on $[1/4,4/5]$ already put the requested
heights strictly outside their sum after adding 3.

|Desired heights|Old pair|Position|Shorter pair|Row after exchange|
|---|---|---|---|---:|
|$[4.400958,4.401049]$|12313 and 12221|below|1232 and 1221|1721|
|$[4.411992,4.412023]$|12213 and 12231|above|1222 and 1221|1729|

In both examples remove two letters on each arm and append one
on each. The first word increases in lexicographic order and the
second decreases. The additional move strictly increases total
length plus a bonus of 3 in the new phase, and all subsequent
moves strictly increase total length. For these specific roots
protection is even simpler. The first three digits on each arm
are never changed. This is a direct pointwise check, not a use of
the open-box hypothesis. The continuing table may rewrite the
new fourth letters.

There is no solution retaining either old word in full, even
when the other arm is free after its first three digits. For
each of the two choices, append all $9^2$ pairs of ternary
two-letter words to the two retained prefixes and use the
outer residual interval $[1/4,4/5]$. All these sums miss the
entire target. After both changes the whole closed interval
passes the four exact tests in the stated row. For each root
the [noncentral bound and padding](../2026-12-28-rewrite/README.md#direct-entries-and-gluing)
apply with the immutable three-letter prefixes. Two periodic
cases per root use the bound $6\sqrt{1495}/53$, below both
intervals. All other bounds are at most this value. Thus the
table, the growth argument and the padding give actual
$L_3\cap M_3$ representations with those immutable parts.

These are checks of an entry mechanism **inside** the known
interval. They do not move a spectral endpoint. The existing
table's closure and all its predecessor checks are used as in
the original proof. To replay just the new entries run

```sh
python3 -BS research/2026-12-28-lenses/outside.py
```

Both entries passed, with 162 exclusions per entry and 9 and
8 checks of digit-3 sites respectively. For a full replay of
the underlying table use the [previous commands](../2026-12-28-rewrite/README.md).
