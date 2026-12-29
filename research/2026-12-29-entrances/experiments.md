# Search and reproduction

29 December 2026 UTC. Berstein `053dcdf21c05f0d9d9c7fc5756d5a2d0be22ec73`.
The pin `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` was unchanged.
Python 3.12.2 standard library, separate bounded local calls.
Times below are user + system CPU seconds / limit. Unless otherwise
noted the scratch searches omit no interior rows by height.

## Final checks

```sh
set -eo pipefail
d=research/2026-12-29-entrances
(ulimit -t 9; python3 -BS "$d/entrances.py") | cmp - "$d/entrances.json"
(ulimit -t 27; python3 -BS "$d/minimum.py") | cmp - "$d/minimum.json"
```

The first check rebuilds the original chart and reads its rows.
It does not replay the original cover, nor a supplement to it.
The second reconstructs the necessary hitting sets and checks
extremal continuations, comparing also to the earlier records.

* Inspect the width reader with `departure.data` (.89+.10/20).
  Inspecting imports later at first omitted the `old` module
  between `d` and `pitch` (.54+.03/6). With that fixed, the import
  and header inspection took .55+.02/5.
* The initial `entrances.py` check misread the first two entries
  in the returned continuant tuple (1.66+.10/12, assertion).
  Use $(p_n,p_{n-1},q_n,q_{n-1})$ and check the determinant.
  The revised test took 1.74+.12/12 and the repeat with the
  additional check of the seven backward paths took 1.47+.08/8.
  After checking also the displayed rounded overlaps,
  1.69+.12/9. Same JSON.
* `minimum.py` 14.20+.10/35. After asserting all 244 comparisons
  and the totals, 14.71+.05/26. Final with a further check on
  the two exceptional sources 13.82+.05/27. All three matched.
* SHA-256 for the two results in command order
  `9aa450bb32373665f73a8317fec3e212c2cbbcc989430058f4a5bbe926d91179`
  and `bfc3bf3e6ba5610107be184fc5c33de6dee442e19ef384d9508a282f9952f39c`.

## Exploratory searches

Temporary scripts under `work/entrances`. These calls select data
only and are not required to reproduce theorems. Here are the
parameters and algorithm to repeat the searches.

1. `python3 -BS trial.py n lo hi`. Enumerate words starting with
   digit 1 up to denominator $n$. Keep those accepted by
   `Binding.side`, except unfinished history states and 17 or 21.
   Pair different words if the sum of hulls overlaps the target
   and the smaller width is at least .088 times the larger one.
   Use `Binding.bands` when one bin suffices. Round to doubles for
   screening. Greedily take the band extending farthest upward.
   For 4.30185 to 4.312 at $n=32$, a bytes/str error in parsing
   the seven headers (.89+.08/10) was corrected. The test
   (.87+.06/10) stopped at 4.3027223. At 87, 1.03+.06/12, the
   12-band chain did not yet include the cap and rank tests.
2. `bands.py 100 4.30185 4.312`, 1.57+.09/12. Intersect incoming
   hulls at depth 18 for the optimal pairs of lengths 5 to 8,
   using the bare graphs. This screen stopped near 4.301913.
   Two checks on the base rational shape and the possible
   activations (.56+.02/7, .56+.03/5) showed that the lower end
   of a reversed cylinder gave the wrong shape at odd length.
   Drop that check in the screen. Verify actual shapes in the
   final reader. Active edge inspection took .58+.04/9.
3. `choose.py 140` uses the incoming hull separately per length
   and tries omitting 15. For 5, allowing 15 gave 11 bands from
   the two-ban ceiling to 4.310945, with no rank check. The run
   took 1.83+.08/15. Inspect rank rows (.03+.07/10), take
   `rg '^5 ' "$CACHE/bres"` (.06+.04/9) and inspect 80 old
   deletions and reachability (.57+.04/6). `trim.py` removes cells
   with rank above 5 on input containing state 15, and all cells
   touched by 5,772 cuts or old deletions. At 107 it stopped near
   4.302658 (2.64+.15/10), at 225 it gave 13 bands (4.49+.11/18).
4. `opt.py` tested the 12 distinct pairs from this chain and the
   old pair. Put fixed connectors into the directed double for
   short-path optima at budgets from two upwards, omitting the
   lower pairs when unnecessary. 7.51+.07/22. An estimate
   treating the outside tail as $[0,1]$ was too loose at the
   fixed 3 in `1231`. Change to $[1/4,4/5]$. For 6 digits,
   `six.py` also dropped the unnecessary pair containing state 20
   (5.68+.04/11). Inspect individual contributions (.95+.04/9).
   With five bans the `1122` and `12112` entrance raises the ceiling
   to approximately 4.307801564, above the intended 4.307035313.
   Run the first search at 87 on 4.307035 to 4.31142, retaining
   states 0, 1, 2, 3, 6, 16, 19 and 31 (1.42+.07/10).
   Use this seven-step finish at length six whenever needed,
   and replace the old pair by `12312` and `111111`.
   `top.py`, 5.56+.04/17, all the selected finishes respected
   the recurrent ceilings.
5. Inspect inactive resets and counts of starts requiring
   initial duties (.59+.04/6). Inspect exceptions and the words
   from 16 (.61/3 and .55+.03/5). `floor.py` removed both connectors
   and tested the previous necessary lists and candidates,
   11.48+.05/32. All full-list ceilings matched. At $(8,4)$ the
   margin was negative. Inspect individual conditions and four
   candidate fourth words (1.15+.03/7), then move index 59
   ahead of 13. Recheck all strict comparisons in `minimum.py`.
6. Test bracketing by inactive 12-digit paths (.72+.04/6).
   The first selection used states 15 and 20 outside the range
   of this test. `neutral.py 225 4.3018 4.3115` obtained 33
   bands from inactive histories (3.55+.12/15), still allowing
   states with active exits. `core.py 255 4.30186 4.31145`
   removed all such states and left four uncovered intervals
   in the screen (4.03+.09/18). `core.py 448 4.30183 4.30233`,
   2.18+.07/22, covered the lower part including these gaps.
7. `pick.py` combined limits 254 for 4.30183–4.3115 and 375 for
   4.30183–4.30236. Use incoming hulls after 15 inactive steps,
   test fixed threes at 4.3018 and discard all rows hit by the
   three exclusion lists. Trim the ends by 0, 1.4, 4.1, 13.1,
   26.2 and 40.1 times $10^{-8}$ and take a greedy chain each
   time. Counts 48, 48, 48, 49, 49, 49. The last selection is
   [roots.txt](roots.txt). 5.82+.17/17. Inspect incoming edges of
   4, 5, 7, 8, 27 (limit 5),
   then add the exact backwards test.

## Next

When moving the cover to the last two entrances, is there a
closed response to each of the seven-digit restrictions?
An independent width diagnostic on the first five digits of
the two eight-digit rules and the candidate activations of
`1311231` from 15 and `3121121` from 21 used `audit_landings.widths`
with four dummy digits for its internal length check. 531,071
starts, 703 width combinations, 4.34+.08/10. All five activations
(including the split sources) can reach a width test at five
digits of the core, none later. This leaves at least two digits
for a seven-digit core. No response test follows from that fact.
