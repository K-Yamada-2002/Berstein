# The current B18 left frontier: the physical entry is not the bottleneck

Let g be the exact lower endpoint of the accepted B18 certificate interval,
g = 4.373473241262008878706334211… . We use the same B18 language,
closed successor table, and physical root as PR #59.

## Reuse the existing closed table, but separate the guard

A single already-adopted atom, geometry 7721, bin −3, type 14,
on outward prefixes `11133 / 12132`, covers
**[4.373454987, 4.37347324127] as central values**. The
independent physical replay uses the immutable candidate and adopted
mask from #59 (the hashes are checked by its preparation script).
The original proof of successor closure applies unchanged to that
accepted atom. The rerun here checked exactly that new physical entry;
it did not redo the full already-accepted successor replay.

The contiguous types 2–14 at the same geometry and bin give a stronger
physical range, **[4.373232495055390951531842, 4.37347324127]**.
This whole 0.0002407462-wide extension to the left of g is only
a statement about the marked height on the same B18 language.

The part below g is not a new spectral interval. A legal realization of the prescribed central value can
have a larger value at another 3. The independently pinned all-position
guard of the B18 language is still exactly g. In this setting
additional table rows are not needed to reach those central values.
What is needed is to select witnesses for which the other positions
stay below the desired value, or to change the tail language.

## Restricting only finite entrance prefixes cannot lower that guard

The right-arm suffix DFA for the same ten outward bans has 60 states,
all mutually reachable. The pure-arm competing height g is realized
as a local height by the eventually periodic outward rays
`12121213(2313)∞` and `(11131212121213)∞` at a 3 in the
right arm, with no visit across the marked center. The unchanged #59
verifier gives both competing quadratic contributions exactly; a
separate direct CF calculation with 96 digits and unknown residual
tails in [0,1] checks its numerical enclosure. A finite splice audit
checks the legality of every possible forbidden window of these
periodic rays, including the preperiod and central seams.

After any legal finite prefix of the right arm, strong connectivity
lets us reach the state needed to insert an arbitrarily long
finite block about that competing 3. The left arm need not change.
This inserts a noncentral value arbitrarily close to g as far out
as desired, changing the marked height by an arbitrarily small
amount. Thus any nonempty open window below g that contains a
legal central value also contains legal witnesses with a larger
noncentral value. It is not enough to lower a global cap by limiting
entrance geometry, making a finite prefix longer, or conditioning
on the marked value belonging to an open subband. The argument
does **not** prohibit finding a different, successful witness for
each value, including with the B18 language and a guard-aware
successor rule.

Reproduce with `bash run-closed-physical.sh MAIN_AT_7c26e89 EMPTY_OUTPUT_DIR`.
That uses the independently pinned original candidate and bitmap and
the B18 preparation/guard replay. To independently check all
original B18 successor rows as well, run the linked B18 verifier
without `--prepare-only`.

The competing rays also provide necessary bans at prescribed target
heights, without changing the B18 checker. Using the unrestricted
ternary exterior interval [1/4,4/5], we computed the shortest centered
windows along **these particular rays** whose lower bounds exceed
g minus 10^-k. The lengths for k = 4, 5, 6, 8, 10, 12, 14, 16, 18 are
16, 18, 22, 27, 34, 40, 45, 51, 57 respectively, in both orientations.
Rows in `receipts/critical-necessary-windows.jsonl` use a rational
upper enclosure for g in the target and exact rounding in the local bound.
This is not a lower bound on the length of a useful forbidden word:
a shorter factor can still exclude the offending ray without being
*necessary* for the global height threshold, and may be preferable
for closure.

## Exact endpoints of the binary obstructions near 4.1

The companion notes first proved only closed rational subboxes
missed by each restricted model. The subsequent quadratic-integer
tree in `src/audit-exact-binary-gap.mjs` gives the **actual nearest
endpoints in each restricted model**. At each terminal pair,
both extrema of the sum are attained by appending periodic binary
tails, and the contribution is recorded exactly in Q(√3).
Take the greatest upper endpoint below the box and the least lower
endpoint above it. All terminal pairs are exhausted. This produces:

| Model | Actual lower endpoint, approximate | Actual upper endpoint, approximate | Width |
|---|---:|---:|---:|
| Original fixed entrance | 4.0999999998580980334469638620 | 4.0999999999076407613990181385 | 4.9542728e−11 |
| Second fixed entrance | 4.0999999998765141374272232587 | 4.0999999998765436453689661110 | 2.9507942e−14 |
| Whole one-3 binary-tail model | 4.0999999998602282552355894640 | 4.0999999998602282552362573017 | 6.6783772e−22 |

The first two exact trees finish in five nodes each using the exact
binary extrema [0;overline(21)] and [0;overline(12)]. The last
finishes in 1,719 nodes. The separate [0,1]-residual trees in the
companion notes remain independent verifiers of the rational
subboxes; the explicit spectral subsets already constructed lie in
those strictly smaller subboxes. None of these is a classical
spectral gap. Run `bash run-exact-binary-endpoints.sh EMPTY_OUTPUT_DIR`
for all three exact formulas and attaining tails.
