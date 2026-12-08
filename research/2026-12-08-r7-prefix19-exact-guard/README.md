# A sharp all-position guard for the B19 construction

Set

\[
g=3+\frac{1234-2\sqrt{10}}{1677}
     +\frac{-2131+6\sqrt{252590}}{1379}
  =4.3734732412620088787063342110683\ldots .
\]

Then `[g, 4.37347684]` is contained in both ternary spectra. It
overlaps the already certified component containing 4.52. This improves
the previous declared lower bound by only about 9.91e-13; the reusable
result is the exact **noncentral guard** without a rational slack or a
fixed window radius. This does not identify the true left endpoint of
the component or exclude any values below it.

## Central range (the same certificate)

Keep the two marked physical entry bands of the
[B19 construction](../2026-12-07-r7-prefix19/), unchanged. On exactly
the same graph, metadata, and adopted mask, the independent rational
entry check verifies the **central** interval
`[4.37347324, 4.37347684]`. This calculation by itself is not
spectral inclusion. Erasing required row 76,337,486 makes the entry
check fail as expected. Table closure is reused from B19: 5,683,465
rows transferred and 4,677,241 rows independently checked there.
No new table pass is claimed here.

## Noncentral values (the one-mark directed graph)

A valid sequence has digit 3 at the mark and outward prefixes
`11133/12132`, with the B19 restrictions independently on each
outward arm. Read the sequence in increasing index order. To the left
of the mark the forbidden words are reversed; to its right they are
as listed. Use the left suffix automaton with the extra context needed
to recognize the reversed left entry prefix. A distinguished edge
labelled 3 is allowed only after this entry prefix. It switches to a
short deterministic chain that reads the right entry prefix, and
then to the ordinary right suffix automaton. No edge goes from the
right phase back to the left. Thus every valid sequence gives an
entire path, including windows crossing the marked 3. The trim deletes
states without both incoming and outgoing continuation iteratively.

For each unmarked edge labelled 3, the allowed preceding and
following rays are independent once the edge is fixed. Maximize
their continued fractions using alternating digit order. The Python
implementation tracks a subset of possible states until it repeats
with the same parity. The separate JavaScript audit reconstructs the
graph, propagates finite-depth directed integer enclosures in both
directions, and strictly separates 98 out of 100 center edges below
g. On the two remaining edges it verifies that the extremal rays
give the displayed quadratic terms, by substituting each in its
period polynomial and excluding the conjugate. Their two terms are
exchanged on the two edges. Unmarked digits 1 and 2 give a value at
most 2 + 2(4/5) = 3.6. All unmarked values are therefore at most g.
In particular, the sharp value comes from the original arm extremal
rays, not a new maximum caused by crossing the mark. It is the
supremum even if a mark is required: every right-arm state is reachable
after the mark, as the audit checks. Thus any finite backward segment
of the right-arm maximizing path can be preceded by a legal marked
prefix with an infinite left continuation. Keep the maximizing future
fixed and let this segment grow.

For every x in `[g, 4.37347684]`, the central construction gives
value x at the mark, and all other positions are at most g. The
Markov value is x. For L, use Matheus–Moreira–Pollicott–Vytnova,
[Theorem 3.1](https://warwick.ac.uk/fac/sci/maths/people/staff/mark_pollicott/p3/bumby-m-l-v15.pdf):
the Hausdorff dimension of M minus L is less than 1. Since L is
closed, any point in an interval in M not belonging to L would give
a nonempty open subinterval of M minus L. The result is ternary
for L as well: for a Lagrange value below 4.4, eventually there is
no digit at least 5; infinitely many 4s would then force limsup
at least 4 + 2/5. Deleting a finite initial segment does not affect
the Lagrange value.

## Periodic points accumulate immediately below the bound

The unmarked right-arm graph is strongly connected (checked in both
directions). Close longer and longer finite windows of the maximizing
right-arm path into periodic paths in this graph. The corresponding
Markov and Lagrange values agree, are at most g, and tend to g by
continued fraction convergence at the center of the copied window.
They are strictly below g: equality on a periodic path would force
the unique maximizing left and right rays at its maximizing edge,
but their minimal eventual periods have different lengths, 4 and 14.
The two rays of one bi-infinite periodic path have the same minimal
period. Hence no true gap is directly adjacent on the left of g.
This does not show that the interval extends farther left or that
gaps cannot accumulate there.

## Reproduce

Run `bash research/2026-12-08-r7-prefix19-exact-guard/verify.sh`.
By default it reconstructs and pins the inherited B19 inputs and
checks the new central range, exact cap, and entry-deletion
negative control. Use `FULL_B19_REPLAY=1` to also replay the inherited
B19 proof's formerly audited rows. This is not a Lean result.
