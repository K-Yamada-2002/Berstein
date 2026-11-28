# The exact competing-height cap for the three concrete grafts

Let **β = 6√1495/53 = 4.377195833022159…**. On the unchanged independent
closed family of #39 and the same three concrete grafts used in #41,
the marked coverage now extends to **[β, 4.3775] in both ternary spectra**.
In particular, β is a natural exact certified lower extent, not a claim
that β is the actual endpoint of the component. The plot uses the inward
rational value 4.37719583303.

## Exact noncentral bound rather than a fixed radius

Write a realization as a marked 3 between two fixed outward words `p,q`
followed by arbitrary legal tails for `1313,3131,21312`. A position whose
digit is 1 or 2 is below β. For a competing 3 within one of the fixed words,
the two remaining variable tails are independent, with suffix states
determined by `p,q`. Order their continued fractions using the alternating
order of digits.

For a competing 3 **beyond** a fixed outward word `q`, classify it by the
automaton state just after reading that 3 in the outward direction.
One tail is a legal forward continuation from that state. The other
starts at any reachable predecessor with an incoming 3 into that state,
reads the suffix automaton backwards until reaching the state after
`q`, and can then switch to the forced word `reverse(q) 3 p` followed by a
forward continuation. This is a finite nondeterministic graph. Reachable
reverse states can always reach the switching state, so a path that never
switches is in the closure of paths that do. Taking the closure does not
change the supremum of the continued-fraction values. In each such class
the two maximizing choices may be made independently, because the
forward suffix state retains every condition on the forward continuation.

The extremal tail follows alternating first-digit order, using a set of
reachable graph states at each stage; finiteness yields an eventually
periodic label. A separate enclosure test verifies, for every edge
labeled `d` from state `s` to state `t`, that the image of the checked
lower/upper interval at `t` under `x ↦ 1/(d+x)` lies in the interval at
`s`. Thus the upper enclosure follows from monotonicity and shrinking of
finite continued-fraction cylinders without trusting the method that
proposes extrema. Equality uses periodic word identity or exact
quadratic arithmetic; strict comparisons use rational fold bounds.

For each of `111132/13321`, `111132/133213`, and `111133/133211`, the
supremum of the competing heights is exactly β. In all three cases the
maximizers occur in the limiting background case. The separate full
background check compares 2,829 unoriented legal radius-four central
windows, using independent extremal continuations beyond their fixed
ends. The only maximizing pair up to reflection is `1113/1213`, with
periodic tails `12131113` and `11131213` following those prefixes. The
two tail values are ((-82+3√1495)/53) and ((-77+3√1495)/53). Adding
the marked 3 gives β.

## Exact endpoint and Lagrange realization

The dyadic root audit starts at 4.377195833, an exact rational **below** β.
It asserts only coverage of marked heights down to that value. Use just the
part at least β: the noncentral supremum is then at most the marked
height, so each such height is a Markov value.

For the Lagrange inclusion splice larger centered blocks using the same
checked suffix-sensitive padding as #39. In any subsequence approaching
the limsup, the distance of the chosen center to a mark has a bounded
subsequence or tends to infinity along a subsequence. In the first case
the local limit agrees with a translate of the two-sided witness; in the
second all finite windows in the limit are in the background language,
whose supremum is β. Thus the limsup cannot exceed the marked value,
even when it equals β. The marked centers approach that value.

Run `bash research/2026-11-28-exact-mixed-cap/verify.sh`. The replay is
exact integer/rational arithmetic with periodic quadratic labels. It
checks the new endpoint, root audit, exact guard, and padding; the
independent 676-geometry closure remains the unchanged, hash-pinned
#39 input and mask. This is not a Lean formalization.
