# Chains and isolated points of the derived set

Use the hypotheses of the [size theorem](size.md), with $m$ as
there. The endpoints of the window lie in open gaps. Thus for $E=M\cap[a,b]$ we have
$E^{(j)}=M^{(j)}\cap[a,b]$.

## A lower rank bound

Suppose there are no high cyclic components. If $m\ge 2$,
$$
       E^{(j)}\ne\varnothing\quad\text{whenever}\quad 2^j\le m-1.
                                                               \tag{7}
$$
Choose a path of maximum length in the sense of the theorem,
through a mark. Cut it at $2^j-1$ distinct intermediate cycles,
as in the compactification in [the proof of (3)](size.md#paths-and-compactification).
This gives $2^j$ paths, each with a genuine transition between
distinct cyclic components. The largest of their suprema
belongs to $E^{(j)}$. Use induction, with the assertion for
**all** such choices of paths and cuts (maximal length is
unnecessary). The mark is outside the cycles and remains
present. The case $j=0$ holds directly.

In the induction step, pair consecutive paths and replace the
cut within **each** pair by $n$ finite turns using the prescribed
phases. Retain the other cuts and all the other finite counts.
By induction these new largest suprema belong to $E^{(j-1)}$.
They converge to the required number by continuity at each cut.
Every new path has a cycle with $n$ additional turns between
fixed parts, each containing a genuine transition. The largest
supremum exceeds $a$ and can be attained only within a bounded
distance of a transition, uniformly for large $n$, because
all the cycles are low. At any one such offset in any one
part, one arm stays fixed and the opposite one varies injectively
with $n$. The genuine transition on the other side of the cut
changes its position. Hence each value is used only finitely
often. This proves (7).

## A window with just one accumulation point

Take $t\in M'\setminus M''$ and choose a window about $t$ by
[the criterion](criterion.md#necessity-and-a-stronger-local-statement)
so that $E'=\{t\}$ and $L\cap[a,b]\subset\{t\}$.
Then $m\ge3$.

* If $t\notin L$, all cycles are low and $m\in\{3,4\}$ by (7).
* If $t\in L$, the high cycles have maximum $p=t$, the maximum
  of the graph. **Every intermediate cycle on every marked
  path with two low ends is high**. Indeed, if an intermediate
  cycle were low, vary only its count. The values are above $a$
  and have infinite range by the fixed-offset argument in (7),
  which still works when other *fixed finite* parts run around
  high cycles. The two paths in the limit after cutting have low
  ends and genuine transitions. Both have maximum strictly below
  $t$, since equality would force periodicity at a finite
  maximizing site by [the trace comparison](criterion.md#the-periodic-issue-in-the-converse).
  This gives a second accumulation point, a contradiction.

## The four-cycle case outside L

Fix a list of four cycles $A,B,C,D$ and fixed connecting paths
through a mark, with $t\notin L$. An arrow denotes the path
with those connectors and infinite periodic ends. A superscript
$n$ or $l$ on an intermediate cycle denotes additional full turns.
Then
$$
           H(A\to B)=H(C\to D)=t,\qquad H(B\to C)\le t.     \tag{8}
$$
Indeed taking $n\to\infty$ with $l$ fixed gives
$$
        \max\{H(A\to B), H(B\to C^l\to D)\}=t.
$$
This uses the mark and the same injectivity as in (7).
The second term can equal $t$ for only finitely many $l$, by
that argument applied at sites with height at least $t>a$.
Hence the first term is $t$. Reversing gives the other
equality, and taking both limits gives the inequality. In
particular
$$
           H(A\to B^n\to C),\ H(B\to C^l\to D)\le t
$$
for every choice of the other finite count as above.

For **both counts sufficiently large**,
$$
              H(A\to B^n\to C^l\to D)<t.                     \tag{9}
$$
Only finitely many offsets at the three transitions can matter,
by the low cycles. Those strictly below $t$ on their own limiting
transition stay below $t$. At a site of equality on $A\to B$,
the right arm is strictly decreased by changing the continuation
to $B^n\to C$. This follows from the last bound and the genuine
mismatch. Its sign persists with $C^l\to D$ for large $l$
uniformly in $n$, since the first mismatch is already visible
within bounded distance of the exit from $B$. The same reasoning
applies on $C\to D$. At a site of equality on $B\to C$, the two
one-sided changes are each strictly negative by the corresponding
bound. They add at this site. This proves (9).

In particular all accumulation from **above** at such a
non-Lagrange $t$ consists locally of finitely many one-parameter
sequences. For four cycles keep one bounded count fixed.
Three cycles already have one variable count. There are
only finitely many paths with at most two cycles up to shift.
For each resulting sequence split the count by parity. At each
of finitely many possible maximizing sites the height is a
nonconstant fractional-linear function of $\Lambda^{-2n}$,
where $\Lambda>1$ is the expanding eigenvalue for one turn of
the variable cycle. This follows by diagonalizing its continued
fraction matrix, using the fixed parity for the sign. The
functions are ordered for all sufficiently large counts since
a nonzero polynomial has only finitely many roots. Thus each
sequence approaching from above is eventually strictly decreasing
with excess asymptotic to a positive constant times
$\Lambda^{-2n}$ on its parity class.
