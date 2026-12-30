# Follow-on exact search at the six remaining windows

30 December UTC. The current theorem only constrains a rational
left endpoint under **both low-tail hypotheses**. We attempted
to narrow its six necessary intervals before doing any global
gap search.

* Full factorization of the nine non-self-reflecting discriminants
  left by the conservative partial norm test: the proposed factors
  are checked by exact multiplication and trial division for
  primality. All satisfy the sum-of-two-squares obstruction, so
  this cannot exclude another row.
* Outgoing mismatch search: use the existing exact outward height
  bounds, the same strict old-site slack, and an all-3 ending.
  Best-first search of all first improvements with depth cap 28,
  at most 40,000 visits per period; at each candidate also try
  10 twos before the terminal 3s. Use only a necessary lower bound
  for pruning. The finite candidate upper caps from the earlier
  `checks.py` are unchanged in every case. Visits: 40,000
  (5,719 queued), 1,111, 4,837, 2,508, 21,419, 848 respectively
  in the order of `refined.jsonl`.
* Inward change: re-run all first mismatch branches on reversed
  cycles with cap chosen by bisection on 10^-12 grid, depth 34 and
  150,000 visit limit for each test. Declare a lower bound only
  if *every* branch is exhausted by a strict necessary exclusion.
  No such lower bound improves the previously recorded window.
  Each of the six upper caps also permits an unresolved finite
  prefix through depth 38; this is not an infinite witness.

The complete run used 63.144s user CPU / 64.029s wall.
These were exact finite tests, not an exhaustion of all arbitrary
departures or proof of any gap. In particular the unchanged caps
in the outgoing search are only the best found, not asserted
optimal. No further reduction of the six windows is recorded.

From this directory:
```sh
python3 -BS factor-check.py | cmp - factor-check.txt
python3 -BS refine.py . | cmp - refined.jsonl
```
