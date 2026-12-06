# November 29 evening: short-language obstructions and exact fallback

Research on a **private draft**. No new interval or gap in the full
Lagrange or Markov spectrum is claimed. Main's certified left extent
remains `4√1302/33` (#43); the right-component endpoint task is already
closed. The fixed verifier remains upstream and unmodified.

## Language, geometry, and spectrum are separate layers

Let `J = (4.128222908932552, 4.128222908945686)` (exact decimals).
For the language avoiding `131,132,231`, the sum of two fractional
continued fractions from legal arms plus 3 omits J, even with empty
fixed prefixes and an unrestricted central seam. This is a limitation
of this model, not an exclusion from the full spectrum. One fixed
pair `1221122 / 221333` gave an instructive control. Its depth-eight
inner cylinder hulls cover the whole trial band [4.1282225,4.128225]
with 1,609 exact overlaps and widths below 6.4e-9. At depth nine it
omits J: exact outer comparisons against all paired hulls suffice.

A separate exact branch-and-bound on *all* legal arms excludes J for
this language after 352 nodes without reaching the configured depth
or work cap. Additions to that ban list cannot help within the same
legal-arm model. Among the 19 reversal-closed languages with up to
three ternary length-three reversal orbits and uniform background
cap ≤4.12, eighteen exclude J. The alternative
`131,213,312,313` gives an attainable sum in each of nine equal open
subintervals of J. All nine have separately checked noncentral
bounds, explicit eventually periodic arms and exact periodic repeat
checks, hence are points of L∩M. This does not show coverage between
those points. One is approximately 4.12822290893605, with exact outward
words `22112212123111223(111323)^∞` and
`122311222212223(111323)^∞`, and central 3.

In the periodic repeat check, each periodic arm is over twice the
window radius for repetition parameter n≥10. All windows crossing a
boundary are unchanged by inserting a full six-digit period deep
inside either pure periodic segment. Any new interior windows
already appear at n=10. A radius-24 rational bound puts every
nonmarked window below 4.12822, and the marked values converge to the
exact two-tail height. Perron's periodic realization and closedness
give L membership. The infinite marked word's independent
noncentral guard yields M membership directly.

## Screen rather than build every chart

A mixed screen adds one length-four reversal orbit to one or two
length-three orbits: 7,695 combinations before testing redundancy,
6,273 distinct nonredundant combinations visited, 39 background-cap
candidates at 4.12. Three of those 39 are not restrictions of
`131,132,231` and attain raw points in all nine slit subintervals.
Relative to `131,213,312,313`, each can relax an old short ban by
replacing it with a stricter-context longer ban. Relaxing both
`213,312` and `313` together gives
`131,2132,2312,2313,3132` with the **same** exact background cap
`4√26/5`. Relaxing `131` together with either other relaxation raises
the background cap above 4.4. These are arithmetic screening
conditions for this proof method, not necessary conditions for
membership or interior.

## Replay of the geometry and points

From this directory, the pure Fraction/dyadic controls are:

```sh
python src/raw-316-cover-dyadic.py /tmp/berstein-eight.json
python src/raw-d9-gap.py
python src/raw-bypass-dfs.py /
python src/raw-bypass-dfs.py bans=131,213,312,313 /
python src/live-exact-shortlist.py src/count-short-bans-general.json
(cd math; python ../src/certify-shortlist-points.py; python ../src/verify-periodic-realizations.py)
```

The finite guard in the penultimate command uses
`../2026-11-28-evening-lower-charts/src/guard-finite.py` relative to
this report directory (override with absolute `BERSTEIN_OLD_SRC`).
The two last commands read the checked-in logs under `math/`;
their stdout can be compared against those logs, not used as input to
a spectrum inclusion checker. To regenerate the mixed screen, run
`python ../src/mixed-shortlist.py > mixed-shortlist.json` and
`python ../src/live-exact-mixed.py` while in `math/`.

Detailed finite-table experiments and terminal restart pins are in the
companion control report. Candidate root binding and one-step replay
do not replace a fixed closed family.
