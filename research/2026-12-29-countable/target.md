# A directed obstruction in the Berstein range

Use the [rank argument](rank.md) and the [finite criterion](criterion.md).
Consider the classical spectra, and write
$$
         J=[4.1,4.52],\qquad X_t=\{H\le t\}.
$$
Here is a necessary condition for $t\in (M'\setminus M'')\cap J$.
This is a test for one particular type of obstruction to Berstein.
A gap could exist without such a point.

First $t$ must lie in
$$
            [4.127328,4.216371]\setminus
            \bigcup_{\text{14,526 bands}}[a_i,b_i],
$$
by [the split result](../2026-12-28-bands/README.md#results).
This leaves total length $0.05212325$. Choose $[a,b]$ as
in [the isolated-point window](rank.md#a-window-with-just-one-accumulation-point)
inside $(4.1,4.312)$. The graph is precisely $X_b$.
All digits are at most three, since a 4 would give at
least $4+2/5$. It contains the full two-digit shift on
$1,2$ in one branching component, since all those heights
are at most $4<a$.

## One period with finitely many ways out

A right departure from an oriented period $B$ follows
$B^\mathbb Z$ in the past and then first disagrees at site
zero. Count all phases. Denote by $D_+(B)$ the minimum $H$
over such departures, and by $P_+(B)$ the infimum when
the right tail must eventually consist of 2s. Use the minus
sign for departures after reversal.

There is an oriented primitive period $B$ with **all** these
properties.

* Its length is greater than 16. It presents a simple cycle
  in $X_b$.
* There are a nonzero finite number of right departures in
  $X_b$. Every one of these has $H\le t$ and ends on a
  simple periodic cycle $C$ with $D_+(C)>b$.
  The final cycle can depend on the departure.
* Consequently
  $$
             D_+(B)\le t<b\le P_+(B),\qquad D_-(B)\le t.   \tag{12}
  $$
  In fact $P_+(B)>b$ because $b$ is in a gap.
* If $t\notin L$, then $p_B,p_C<a$. In the four-cycle case we obtain
  $P_-(B)>b$ too. If $t\in L$, there is also a (possibly
  different) period $B_0$ with $p_{B_0}=t$,
  $D_\pm(B_0)=t<b<P_\pm(B_0)$, of even length greater
  than 16 with all maximizing sites on one parity.

To prove this, take a list of $m$ cyclic components through
a mark with low ends. In the case $t\notin L$, for $m=3$
cut at the middle cycle. The larger of the two limiting
suprema is $t$ by (7) and uniqueness in $E'$. Reverse all
words if necessary so the first transition has supremum $t$.
For $m=4$ the first and last do by (8).
We may use a reversal-invariant recoding and marks, by the
centered height tests. In particular in both cases there
is a mark on the first transition, since it is not on a
low cycle. In the case $t\in L$ the intermediate cycles
are all high. Include a visit to a mark on the first such
cycle, taking extra turns if needed.

Let $B_0$ be the penultimate cycle. We have a mark
either before $B_0$ or on it, with a low left end, so can
append any allowed continuation from $B_0$ retaining this
property. If $t\notin L$, all cycles are low. By maximality
of $m$ and condition 2 in the criterion, all cyclic components
strictly after $B_0$ are simple sinks, with no departure at
all in $X_b$. Indeed any path leaving them would reach yet
another cyclic component. Take $B=B_0$. For **any** such
departure from $B$ insert $n$ extra turns before it on our
marked list, replacing the old last transition. The maximum
of the two limiting suprema at this cut is $t$ by (7),
so every departure has $H\le t$. The other limiting piece
gives the bound on $D_-$.

For $m=4$ there is also a mark on the last transition.
Consequently a path from the binary component to $B$
would give a marked path with low ends, one branching,
contrary to condition 2. This excludes $P_-(B)\le b$.
In fact both interior cycles of this four-cycle list have
$P_\pm>b$, by the two outer marks. Both admit departures
in both directions at height at most $t$ by the two limits
at each interior cycle.

If $t\in L$, all cycles reachable from $B_0$ are simple.
A reachable branching cycle would be low, and could be
used as the low right end in contradiction to condition 2.
Every reachable low cycle strictly after $B_0$ with an
additional path to another low cycle is likewise impossible
by maximality. To deal with possible high sinks, take a
**longest** list of distinct cyclic components starting at
$B_0$ and following reachability with **no restriction**
on its end. It has length at least two. Take the penultimate cycle $B$ of
this unrestricted list, which need not be $B_0$. Every cyclic
component strictly after $B$ is a simple sink. Both directions
at $B$ have departures of height at most $t$ by the incoming
and outgoing paths, since $t$ is the graph maximum. Also
$B_0$ itself is high with low ends accessible on either side.
A path to or from the binary component would violate
condition 2 by using the mark on $B_0$ and a low end on the
other side. This proves both strict inequalities for $P_\pm(B_0)$.
For either departure at $B_0$ the height supremum is exactly
$t$ by the periodic end. On the remaining periodic half
at each maximizing phase, the one changed arm must decrease
strictly. At two such sites at odd separation this change
would have opposite signs by continued-fraction order.
Thus there is just one maximizing parity and the period is even.

In all cases there is at least one outgoing departure from
$B$. A departure is determined up to shift by its phase,
a path through acyclic components and the entry to a simple
sink. There are only finitely many choices. Normalization
at the first digit mismatch removes translation, and the
overlap coding has no label ambiguity. Likewise a right
departure from such a sink cannot belong to $X_b$, giving
$D_+(C)>b$ by attainment with the mismatch fixed. No sink
is the binary component, hence the strict inequality for
$P_+(B)$ by the gap about $b$. Finally, the
[departure comparison for all periods of length at most 16](../2026-12-28-departures/README.md#departure-costs-also-above-the-periodic-height)
excludes all those lengths at $B$ and, when used, $B_0$.
This proves (12).

## What would suffice

To prove $M'=M''$ throughout $J$ it would suffice to show
that in the remaining ranges, whenever a period admits
departures in both directions in $X_t$, its normalized
right departures are **infinite** in $X_{t+\epsilon}$ for
every $\epsilon>0$. A proof of $P_+\le t$ is more than
enough, by allowing free binary continuations after a long
stretch of 2s. No assertion of this kind for arbitrary
periods is assumed here. This reduction concerns isolated
derived points. Even their complete exclusion would still
leave the interval question.
