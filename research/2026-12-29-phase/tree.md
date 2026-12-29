# Exact orders from a pair of Farey trees

Use the [rational-hole test](../2026-12-29-cutoff/farey.md).
Write $t=e+x+y$, $0\le x,y\le1$ and work above 4, with $e\ge3$.
Exclude from each arm the open intervals
$$
        (p/q-\beta_q(t),p/q+\alpha_q(t)),
 \quad \alpha_q=\tfrac12(t-\sqrt{t^2-4/q^2}),
 \quad \beta_q=\tfrac12(\sqrt{t^2+4/q^2}-t).
$$
The tested fractions are all reduced fractions between 0 and 1
with denominator at most $Q$. In this note $4.52103\le t\le4.52174$,
so the only possible central integers are 3 and 4.
All endpoints throughout the test are included unless explicitly
removed. In particular a point of equality is allowed.

## A single branch

Start each arm at the pair $0/1,1/1$. At a pair $a/b<c/d$
with $bc-ad=1$ the next split uses $(a+c)/(b+d)$. On the lower
child this fraction supplies an upper bound after subtracting
its $\beta$ radius, and on the upper child it supplies a lower
bound after adding its $\alpha$ radius. The new pair consists
of the corresponding two neighboring fractions. Retain **all**
previous bounds on that branch. Split the arm with smaller next
denominator first. Break a tie either way.

Stop when both next denominators exceed $Q$. Each remaining
rectangle contains no tested rational in its interior on either
arm. This follows from the determinant-one neighbor identity.
No test is lost by ignoring fractions in the discarded siblings.
Every such fraction outside the ancestors is interior to the
first discarded sibling containing it. Its denominator is
larger than that of the intervening split and its center is
farther from the retained interval. Its constraint follows
from the one at that split, since both radii decrease with
denominator. The same argument applies after any truncation.

## The exact height calculation

Use a variable $T=t^2$. Each new constraint has a rational
threshold in $T$.

* On one arm compare a lower bound from $p/q$ and an upper
  bound from $r/s$. Put $D=r/s-p/q>0$, $u=1/q^2$, $v=1/s^2$.
  The required inequality is
  $\sqrt{T+4v}-\sqrt{T-4u}\le 2D$. If $D^2\ge u+v$ it
  holds throughout. Otherwise it requires exactly
  $$
          T\ge 4u+\frac{(u+v-D^2)^2}{D^2}.                     \tag{1}
  $$
  This follows on moving the second radical and squaring once,
  then comparing the nonnegative sides.
* Across the two arms compare **two lower** or **two upper**
  bounds with the required sum. For the two centers $p/q,r/s$
  put $C=e+p/q+r/s$ and define
  $$
      B_\epsilon(e,p/q,r/s)
       = C^2-2\epsilon(u+v)+\frac{(u-v)^2}{C^2}.                \tag{2}
  $$
  For lower bounds the sum must be $\le t-e$, equivalently
  $\sqrt{T-4u}+\sqrt{T-4v}\ge 2C$. This gives $T\ge B_{-1}$.
  For upper bounds the sum must be $\ge t-e$, equivalently
  $\sqrt{T+4u}+\sqrt{T+4v}\le 2C$. This gives $T\le B_{+1}$.
  At equality the two radicals are $C\pm\epsilon(u-v)/C$,
  both positive since $C\ge3$. The sums are increasing.

These conditions are necessary and sufficient. Each arm has
an interval of allowed values on the branch and the sum of
two such intervals is given by their endpoint sums. Pairwise
tests implement the maximum of the lower bounds and the minimum
of the upper bounds. When adding one cut only the comparisons
involving its new endpoint are needed. Prune immediately when
the remaining interval of $T$ is empty.

## Testing many cutoffs together

[tree.py](tree.py) evaluates a consecutive range of orders $1\le
Q\le N$ in one traversal. Suppose a rectangle is reached after
testing denominators through $m$ on its branch, with the last
split at $m$. At the root take $m=1$. If the next denominator
is $n$, the current interval of $T$ is final for that branch at
every order in
$$
                 m\le Q\le\min(n-1,N).
$$
The range can be empty, for example while processing both arms
at equal denominators. If $n\le N$, continue to both children
with new starting denominator $n$. Record the ranges along
with their closed intervals. Insert each interval at the
first order and remove it at the first subsequent inapplicable
order. Within a range of constant active list merge intervals
including any equality of endpoints. This gives precisely the
finite accepted sets, including any singleton and any extra
component. It suffices to save the orders where the merged
union changes.

For each of the [four genuine gaps](../2026-12-28-largest/README.md)
use the two rational enclosures in `ends.bracket` from that proof.
Start just below the squared left endpoint and finish just above
the squared right endpoint, squaring the bounds. After the first
change there are always two closed intervals up through the
respective last tested order. The two internal edges are strictly
inside the gap by the other sides of those enclosures, except
when the first is exactly the squared left endpoint of gap 1.
The two exterior edges are the chosen rational cuts. Restriction
to the actual gap thus gives exactly the open interval with
squared endpoints in [profile.json](profile.json) as the part
**missing** from the finite test. Before the first change the
entire gap passes.

The [infinite formula](chain.md) uses arbitrarily large $Q$.
[profile.py](profile.py) checks agreement wherever both calculations
apply in the traversal, at the union of their possible change
orders including initialization. It also performs a second,
longer finite traversal across two more periods in denominator
size. Neither extrapolation of an observed pattern nor a
floating point comparison is needed.
