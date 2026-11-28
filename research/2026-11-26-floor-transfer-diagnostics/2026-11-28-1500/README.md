# November 28 afternoon: exact guard reuse and lower-chart diagnostics

The independently verified results of this slot are on main: #41 extends
the component by concrete guarded grafts, and #42 computes their **exact**
noncentral bound, β = 6√1495/53. Those two results reuse the completely
unchanged accepted #39 graph; neither is a Lean formalization or a claim of
the actual lower endpoint. This directory records only additional
diagnostics and restart tools. **No open bitmap here is a certificate.**

## Direct narrower continuation

Chart-435126 (42 sides, five bans) had a reproducible exact physical chain
at starting r12 and at r15. The late r19 mask also still had the entire
physical chain on the original interval after patching the local
4.37480287… hole at extra depth eight. No mask in this run passes closed
successor verification. By r25 the deletion wave had accelerated and
29 distinct holes remained after the old and nearby grafts. Stock exact
verification independently rejected rows of the r15 mask in three sampled
geometries. Thus the negative result is about the guard/graph construction
on these masks, not a classical spectral gap.

The original grammar's exact background maximum is rigorously bracketed
by [4.350706794163,4.350706794164] with a legal periodic witness and a
separate radius-17 rational bound. The broader bare roots have distinct
competing maxima; the narrower root 11111/1212 gives one exact physical
band between 4.3508 and 4.35126 on the open r15 mask. A guarded
attachment still needs an accepted successor family.

- Recentring: 770 additional moderately asymmetric lengths 2+4 and 3+4
  pair moves; use only when the whole destination ratio enclosure moves
  nearer to ratio 1. Prior standard r13 retained 11,737,992 rows;
  recentering retained 11,740,559 from the identical r12 seed. The
  improvement persists but remains small and did not yield a closed family.
- Stronger signed endpoint transport versus geometric-frontier width:
  four matched controls at geometries 85–88 on r15. The two exact
  transportation extrema are bit-identical to the previous greedy
  calculation; using a frontier of 32 instead of 8 keeps one extra row.
  Control processes examine only the chosen geometries, not a certificate.
- When freezing previously chosen proof paths, keep alternatives per
  type group rather than discarding the entire parent cell. Even with two
  certified component choices per type, all rows were lost in the
  conservative r15 frozen-path trial. This does not rule out recomputed paths.

## Targeting a narrow connecting interval with a surgical cap

The maximizing pair in the old #39 background is 1113/1213 up to reflection.
The exact #39-free proof range begins at β, but the next experiment is to
remove just the centered motif raising the background maximum.

Two independent candidates have the same exact new background maximum
(4\sqrt{1302}/33=4.373725709737871\ldots):

| Added exclusion | Sides | Pairs | Input SHA-256 |
| --- | ---: | ---: | --- |
| 311131213 and its reverse | 50 | 30884 | see the run manifest |
| 31213 (palindrome) | 30 | 19967 | see the run manifest |

The 5-digit palindrome is a subword of the 9-digit motif. It removes some
more words but reduces the state count from 50 to 30 without changing the
exact background bound. The comparison is in the **current** mixed #39
grammar, not the legacy Issue #1 calculation. The priority-queue script
uses exact raw cylinder bounds until enough prefix has been exposed that
the two extremal tails are independent; then it compares their exact
periodic bounds. The additional motif optimizer and short-context census
are included only as discovery tools.

Initial bits were lifted heuristically by concrete suffix history from the
original #39 mask. New proportions and ratios are not the old ones.
The coordinate-rebased seed expands the short chart's heuristic lift by
considering old atoms and bins whose intervals intersect the transferred
coordinates. The old proportion of a marked sum is a convex combination
of the old proportions on the two sides, while the ratio bin adjusts by
the relative derivative factors. The same raw digit grammar and new
graph metadata are used in the matched readbacks. **None of this
transfers acceptance.**

All-position guards at 4.37375 for the selected concrete grafts and two
independent physical audits on the initial open masks found exact
conditional chains of 24 and 14 rows, respectively, to 4.37719584.
The raw-guard calculation and the new automaton-based screen choose
byte-identical initial short-graft chains. The latter uses the
`guard-bellman.py` module from main #42. It is for candidate screening,
not a replacement for a full final mask/guard/joins audit.

## Other independent controls

- Replacing the original five-ban pair of length seven by context-specific
  restrictions that allow the motif flanked by 1s strictly enlarges the
  local legal language. Forbid `2f,3f,f2,f3` and reversals where
  (f=	exttt{1113121}), retaining the other three bans. Raw exact
  radius-eight unsafe leaves certify the choice through equivalent
  length-nine centered contexts. A 65-side quotient of the 85-side
  live DFA retains parity and the last two digits; equivalent
  states have matching endpoint tables and child classes. Hulls
  for grouped shape and derivative bounds are conservative for
  actual histories, not a claim of a uniform rounded-shape invariant
  under arbitrary points in the hull. The 65-side pilot is large and
  lower priority after one pass. Two concrete restrictions are essential:
  the guard no longer applies to the old bare roots, but it applies to
  `11111/1212` at 4.3508; and all live outward contexts have an exact
  binary padding route into an eight-2 separator.
- Short words were selected by a set-cover search on exact unsafe
  radius-six local windows, then rechecked with the independent guards.
  The 23-side short-4 language `11312,21311,21312,313` has physically
  accessible components but two structural-looking holes even on
  all-ones masks. The 30-side alternatives were also compared at
  shallow graft depth. The term “hole” here refers only to the chart.
- [4.1 control](binary410/README.md): independent transducer re-derivation
  of the previously known complete binary fiber, tightened dimension
  bounds, and a concrete actual point just above 4.1 whose Markov
  realization needs two 3s. Both binary-after-fixed-pair graphs (710 and
  7,354 moves) prune to empty. The nearby open interval excluded by the
  binary **model** is not a gap of either actual spectrum.

## Reconstruction

Restore the existing diagnostic scratch via the earlier
`2026-11-27-1500/rebuild.sh` and the `2026-11-27-lower-handoff`
README, including `lower-helpers.sh`, `golden-chart-helpers.sh` and the
pinned upstream. The mid recipe is unchanged; pack/unpack statistics
are in the manifest. The original #39 closed DAT is regenerated per
`research/2026-11-27-mixed-floor/verify.sh`, and the old mask is unpacked
with its existing SHA-256. Generate the new chart using the supplied
`generate-selective.py` with `--memory 2 --depth 4 --spine 10 --width 140
--pitch 51/50 --shape-steps 10`. Apply the existing `bands-atomic.py`,
`add-balanced.py … 3/2` and `compact-ratios.py`. Then use
`audit-live.py candidate.dat candidate.json`, `pad-live.py`, and
`seed-quotient.py OLDMETA NEWMETA OLDMASK SEED` (or
`seed-rebased.py OLDSTEM NEWSTEM OLDMASK SEED`, which imports the prior
`roots.py`). Use the actual DAT hash from the manifest before resuming.
All bitpacked restart files here use the prior `pack.py unpack`, not raw xz.
For grouped physical coverage, retain the exact dyadic comparison and
check every graft on the final mask, followed by the independent all-row
closure audit if any chart closes.

### What separates the two short-4 holes

In [4.366656,4.366666], the five tested bare root families are excluded by
their exact outer hulls, but another root family works for actual points.
In particular, take 131131133333/112223333333 with all-2 tails. Its marked
height is about 4.366660320370018 and the largest other 3 is below
4.343430. A guarded 11/131 descendant also gives a conditional physical
band across the whole small window on the synthetic mask.

In [4.37475,4.37476], an outward search from empty roots rules out every
marked-max witness whose two tails satisfy short-4's bans. The raw
depth-ten search and independently ordered integer-matrix audit visit
133 and 143 paired-prefix nodes; both reject four branches because a known
competing 3 is too large. In the alternate short-1 language, the explicit
core 121311311/111321123 with all-2 tails instead gives the actual value
about 4.374753881993076, with every competing 3 below 4.296949. This decisively
separates the **models**. The excluded window is not a spectral gap.
