# Shorter languages and entry-conditioned closure at the left frontier

Baseline: private main `e4c193b7ecd26fa9ea44856e4bf922d36a65f320`;
pinned upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` is read-only.
Previously verified inward left bound: `4.343892032320643313`.

## Verified interval

For the 17 base bans plus `2213111213` and its reversal `3121113122`,
`[4.343891466596, 4.3438983] ⊂ L₃ ∩ M₃`. This overlaps the previous
interval strictly, improving the inward left bound by
`0.000000565724643313`. It does not identify the component endpoint.

The entry is `11132 / 122112`, geometry 5344, ratio bin −42, atom 13.
The independent BigInt entry check binds the two shapes and their ratio
and verifies the rational endpoints lie inside that single adopted atom.
The exact integer verifier checks every adopted successor row, using
64 target atoms and up to 16 subdivisions of the parent ratio bin.
See the [recorded replay](verification.json). This is not a Lean result.

Each chosen child extends at least one prefix, and the derivative ratio
remains within the original positive compact bin range. If one side
stopped growing while the other continued, the growing side's derivative
would converge uniformly to zero, contradicting that ratio bound. Both
cylinders therefore shrink, and recursive coverage realizes each target
as the exact centered height. The independently checked radius-18 guards
bound every noncentral 3; smaller digits have height at most 18/5. For
Lagrange realization, complete both finite ends using their live-context
pads, then concatenate the increasing blocks with increasingly long
strings of twos. The exact padding checks cover every ordered pair of
live contexts. Limits near a mark are shifts of the constructed word;
limits far from marks obey the ordinary guard. The sequence of marked
heights tends to the chosen target, while no higher limsup can occur.

```sh
python3 -B research/2026-12-14-left-guard-branches/verify.py
```
**A lower bound on the support of an entry cylinder, or a better background
ceiling, is not an interval in the spectra. A search failure is not a gap.**

## Guard, local coverage, and closure are different tests

Compare candidates at the same marked pair `11132 / 122112`. With the
17 common bans from the #78 neighborhood, the shorter `1111113121`
and its reverse pass both the noncentral guard and padding at a rational
height of **4.343890508845**. A separate cut through the other part of
the maximizing word, `2213 / 3122` or the weaker
`2213111213 / 3121113122`, passes at **4.343891466596**. Both are
different from the old eleven-digit cut. All ordinary and marked-adjacent
checks use unrestricted tails in `[1/4,4/5]`, never the optimizing tail
language for a partially seen window. Passing the guard leaves closure
and exact entry checks separate.

The latter two alternatives have the same finite guard but very
different breadth. Relative to the #78 language, the numbers of legal
64-digit words are about 0.255 and 0.998 times respectively. The root
cylinder on atom 13 straddles the proposed improved floor in both.
That does not make the shorter one preferable: its exact closure
obligations can be harder even though its automaton has fewer states.

Two much shorter experiments are
`{1313,213,312,3131}` and
`{121,1313,21312,22131113,31113122,3131}`. Their **ordinary**
maximum heights are exactly

- `sqrt(165)/3 = 4.2817441928883763400…`;
- `967/186 - 101 sqrt(10)/372 = 4.3403493449542841061…`.

For the first, if the central digit is 3 and either adjacent digit is
not 1, the height is at most `3 + 4/5 + 4/9`. Otherwise both
outward arms start `11`: `312` and the two alternating bans exclude
replacing the second 1 with 2 or 3. The alternating greedy extremal
continuation on either side is `(1113)^∞`: at the next forced preference
for a large digit both 3 and 2 are ruled out by the current suffix
`…131` and `312`, respectively. The two-sided concatenation is legal.
The fixed point satisfies `3x²+9x−7=0`. The second maximum uses the
two arms in the sharp-small receipt, each eventually periodic with
tail `(3231)^∞`. After a radius-12 finite comparison only its two
orientation-specific shared-prefix pairs survive. From these pairs,
alternating greedy continuation is exact because the full forbidden-word
memory is already present and the resulting periodic continuations are
legal. The script brackets both exact heights without floating arithmetic
and produces concrete witnesses above either cap after deleting any
complete reversal group in its particular language. Replacing `213 / 312` in the first language with the less restrictive
`2131 / 1312` leaves its exact ordinary maximum unchanged. At a mark
with two neighboring 1s it still forbids using 2 as the second outward
digit. Later in the greedy arm the rejected 2 would complete `1312`
rather than merely `312`. This gives a same-ceiling comparison with a
strictly larger grammar. These statements concern the auxiliary
background, not the spectra near those heights.

## Entry-conditioned check

`reachable.py` derives an exact diagnostic from the pinned verifier.
Check one root, then enqueue every referenced child atom in every possible
child bin; reflect nonnegative bins exactly as in the original chart.
A hull used as a donor is narrowed where possible by checking both
adjacent overlaps again after trimming. A successful run must drain its
queue and check every declared atom. Even in that case, validate the
resulting bitmap with the unmodified closure logic and independently
check the meaning of the chart and the physical entry, guard, and
padding. If an exact donor traversal fails, the reported atom is a failure
of **that** snapshot and route selection, not proof that the root cannot
use a different route.

`cell-probe.py` compares ratio slices, independent shape subdivisions,
and the longer move menu on the same pinned failing cell. The menu's
additional nonempty pairs of total length at most six use the existing
extension words of length at most four. Their availability remains tied
to the same frozen bitmap. `compact.py` saves memory by storing move
references as integer indices, not pointers. In a pinned 313 control,
ordinary discovery and directed-cut repair both reproduce byte-identical
outputs from the uncompressed search.

## Reproduction

Use a little-endian machine, Python 3.10+, Node.js and C++17 with 128-bit
integers. From the repository root, put scratch output outside the checkout.

```sh
here=research/2026-12-14-left-guard-branches
export BERSTEIN_WORK=/tmp/berstein-left-guard
bash "$here/reproduce.sh" prepare
bash "$here/reproduce.sh" short
bash "$here/reproduce.sh" long yew
bash "$here/reproduce.sh" long alt2213
bash "$here/reproduce.sh" long alt221long
bash "$here/reproduce.sh" guard
```

See [the comparison record](experiments.md). These are bounded searches. Do not run all three large searches at once in
a memory-limited environment. The shorter guards do not alone certify a
new inclusion or a new gap.
