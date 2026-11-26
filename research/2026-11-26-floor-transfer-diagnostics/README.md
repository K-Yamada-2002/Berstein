# 15 JST: palindrome floor transfer and a physical paired anchor

**Draft diagnostics only.** No new interval, actual spectrum gap,
or closed table is asserted. The verified all-position bounds are
separate in [three palindrome guards](../2026-11-26-palindrome-caps/README.md).
All checkpoints in this draft are untrusted discovery outputs.

## Two changes, with separate controls

1. A proper-prefix DFA for 313 plus one longer palindrome. The
   profile quotient is built by reachability, not by enumerating
   all words of length of the new ban. The Python geometry audit
   independently enumerates bounded suffixes and checks state
   equality, every transition, distinct endpoints, aliases,
   shape inclusions, and the concrete root bindings.
2. A hybrid certificate retaining **nominal** endpoint coordinates
   of the old independently audited 313 geometry, with a second
   state monitor turning off transitions whenever a move completes
   the new palindrome. Both the C++ numeric geometry and all
   old band/endpoints are unchanged, except for reindexing side
   IDs. The exact 313 starter mask is lifted as a *seed*, not
   assumed to transfer closure. The separate audit checks the
   checked-in old SHA-256 and each destination, support restriction,
   shape, alias, and lifted bit.

In the second version the endpoint values are coordinates for
interpolation, not promises that both nominal extreme continuations
are legal. If descendant coverage were independently certified,
the proof would choose successive legal moves that keep the target
inside nominal bands. Those bands lie inside the appropriate
continuant cylinders even if their nominal endpoints do not obey
the new ban. At least one digit is appended at each step. The
bounded derivative-anchor ratio, with tail arguments in a fixed
compact positive set, prevents one arm length remaining finite
while the other diverges. Thus both cylinder widths tend to zero,
and the target is the height of the resulting legal pair. A finite
unclosed checkpoint gives no such conclusion.

The two rule lengths 7 and 11 are compared under both geometries.
The separate cap4+486 pilot adds only moves of lengths 2+3 and 3+2
from a frozen length-four state, with identical side rows. It
keeps extra survivors for one iteration without proving closure.
The arithmetic-optimized discovery build makes the same signed
lower comparison without computing its unused upper endpoint and
uses equivalent binary search for intersecting ratio bins. One
matched control from the old seven r26 state agrees in removed
number and root types with the ordinary r27 step.

## Physical paired anchor at 4.1

Two of the five-ban actual anchor phases use a distinct derivative
reference independent of the interpolation endpoints. The left
primitive period is 3211 and the right primitive period is
2221111111. The respective determinant-one return blocks
32113211 and 2221111111 each have trace 398. The absolute
derivative gain at the reference is identical for both, for
every permitted prehistory shape: the reference is fixed by
the block so the shape factor cancels. Individual periodic
continued fractions force repeat lengths 4 and 10; equality
of derivative gains first combines two left primitive periods
with one right primitive period (left trace 20 before squaring).
The 72 extra pair entries also include shorter partial returns
and off-exact final-digit alternatives.

Independent Python semantic replay checks the reference-cut
variant and physical ratio: forward geometry 52, bin +3,
reflected geometry 1, bin −4, central knot about .175500559;
types 5 and 6 touch q. This variant needs a semantic reference
audit; the unmodified pinned C++ auditor requires the reference
to be the nominal lower endpoint, so it cannot be used for an
arbitrary-reference closure claim. At the stored provisional r3
mask the unequal moves add donor arcs but do not enlarge the
component at q versus ordinary moves on the same mask. The exact
algebraic anchor is not a nondegenerate interval.

## Reproduce

Run from the private repository:

    bash research/2026-11-26-floor-transfer-diagnostics/prepare.sh /tmp/berstein-26
    cd /tmp/berstein-26

The verbatim reference sources in this draft come from the private
PR #18 head b724ed0d985ecc370a996ffdf718cc612f97e320, folder
research/2026-11-25-local-geometry/v1-native. Old geometry and the
seed are regenerated from the merged √20 proof, not acquired from
a different checkout. See RUNS.md and snapshots.json for durations,
hashes, and the latest usable restart points. No paid compute or
changes to pinned upstream, Lean, interval registry or figure.
