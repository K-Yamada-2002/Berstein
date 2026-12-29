# The two activations and their continuations

29 December 2026 UTC. Base `1f6624cd5070e7c9adde9c8b34d07772916fba82`.
Upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` unchanged.
All times are local CPU seconds user + system / cap.
The proof checks only use committed sources up to that base and
the files in this directory. No waiting on a central cover is needed.

## Replay

```sh
d=research/2026-12-29-conditional-heights
(ulimit -t 9; time PYTHONHASHSEED=376 python3 -BS "$d/filter_right.py")
(ulimit -t 26; time PYTHONHASHSEED=109 python3 -BS "$d/windows.py")
```

`--print` emits the complete record for either program. Both
regenerations and both seeded comparisons completed. For
[checked.json](checked.json) 1.12+.03/9 and 1.14+.02/9.
The last addition, the backward tree, changed no earlier entry.
For [windows.json](windows.json) 12.48+.09/28 and 13.43+.19/26.
The counts include all ordinary starting states in the context.
Only mixed rows are refined when increasing the radius.

## Pilots and revisions

Local scripts under `work/conditional-heights` were run with
`python3 -BS`. `cap.py` used the two source sets, trigger strings
and the old eleven-rule list from the working two-core code.
The final [source](exits.py) states both triggers independently.

* Printed the rule lists (.09+.03/7), tested retained individual
  exits under the eleven rules (1.12+.04/8). `cap.py` 1.00+.04/9
  also tried keeping two or ten new exclusions, omitting each
  earlier rule in turn, and single allowed cases without the
  eleven rules. `subsets.py` .96+.03/6 tested single deletions
  from 24 and combinations of merged sources.
  `law.py` 1.39+.04/12 applied the increasing order of apparent
  maxima to both backgrounds. This suggested 17 and 8 levels.
* `local.py` with `PYTHONPATH=research/2026-12-29-passive` found
  26 possible tests at a slightly lower threshold, including
  two equalities. It then stopped at an unreachable state in
  the eleven-rule graph (1.37+.05/9). A shell edit failed
  (empty script, .01+.01/7), then `minima.py` with reachable
  states completed (1.92+.04/7). `equiv.py` .58+.05/6 and
  `eq2.py` .67+.04/6 compared languages with and without
  trimming. Matching maximum levels does not imply equality of
  the languages. The 14 effective old exclusions were checked
  separately (.99+.04/6). Tested the older stems against the
  inactive comparison paths (.66+.04/6). The upper comparison
  at 32 failed, so the old connector is tested directly.
* `filter.py` 1.07+.05/8 produced the forward filter with cap
  20. Graph checks 1.06+.04/8 including the joint baseline.
  `exits.py` .82+.04/9 verified isolated witnesses, repeated
  .84+.03/7 and .85+.03/7 with extra checks on the older rules
  and simultaneous completions. `filter_right.py` first failed
  to find a return from states where all exits were forbidden
  (1.04+.05/12). Compress such cases to an immediate ban, then
  pass 1.03+.03/9. Tested ambiguity .54+.04/7.
  A bound of 4.14 for the fixed 3 did not follow from the
  unrestricted enclosure (.59+.05/9). 4.2 suffices and passed
  1.08+.02/9. `back.py` looked up to 12 places back (.54+.03/7),
  giving the two-step backward test. Checked for overlaps of
  triggers (.53+.03/5).
* `twostep.py` used adaptive two-sided splitting on the twelve
  mixed forward leaves (up to 35 splits, stop after 350 undecided,
  1.53+.05/16). Only state 8 with suffix `112311` reached a
  decision on every branch. `histories.py` (.66+.05/9) used
  radius 4 before source 8 and 2–3 before sources 27,7,18,
  19,22,33,11,13, with 6 digits afterward. These pilots leave
  arbitrary longer contexts open.
* `both.py` 1.03+.04/10 and `some.py` 3.63+.04/9 tried the
  absolute extrema directly for symmetric radii up through
  3 and 4 respectively. Output of the second was limited to 23
  lines. Some paths introduced another trigger. `isolated.py`
  2.71+.04/10 found witnesses in every mixed case through
  radius 4 by optimizing the two outer tails in the graph with
  no triggers. `pairs.py` 2.22+.04/13 and `more.py` 11.77+.09/21
  used incremental splitting through radii 9 and 12. They
  expanded every source at the first step. The final checker
  expands only the nine mixed sources at that step and hashes
  individual witnesses.

The remaining questions include a central cover under the weaker
forward rule, and whether larger observation radii eventually
admit interactions between two different triggers. No loss of
coverage follows from these stationary upper tests.
