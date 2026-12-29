# Finding the periodic contact and checking the returns

29 December 2026 UTC, base `f31053353338d2fa4790eb9a66e9dd4112035b2f`,
unchanged upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`.
Local single-process jobs, no network computation. Times below
are approximate CPU seconds. All listed tests completed.

## Exploratory attempts

The discarded candidates are not exclusions. The following is
a log of the scratch versions, with the precise retained assertion
in the replay below. In `work/tangencies` use `python3 -BS` from
the repository root with the indicated script and arguments.

1. `hit.py 6 2 12` and `hit.py 8 3 12` tried the length-12 binary
   returns of [the rational examples](../2026-12-28-rational-dimension/examples.json)
   at both rationals. For the two exits $U,V$ use opposite parities,
   lengths 0 through 6 or 8, and alphabet `12`. At the limiting
   reversed fraction $r$ of the left period solve
   $(r,1)(10[U]-M[V])(z,1)^{\mathsf T}=0$ for a common tail.
   Look for a periodic continued fraction on digits up to 2 or
   3 respectively by integer quadratic reduction with length cap
   180. Use a preliminary floating range test in $(1/4,4/5)$,
   filtering singular matrices, poles and words containing `131`.
   No hit returned. About 0.05 and 0.38 seconds under limits of
   4 and 5 seconds.
2. `starts.py 6 2 12` and `starts.py 6 3 123` used the binary
   graph from [examples.py](../2026-12-28-rational-dimension/examples.py)
   at $41/10$, with one shortest return per outgoing edge at the
   two branching states with matching entry parity. The returns
   have lengths 5 and 7. The last run also changed the exit alphabet
   to `123`. The preliminary search retained at most three hits
   per sign and return. None in the binary run. In the ternary run
   the five-digit pair `12221`, `21122` at
   `((9,4,7,-8),'21','22')` gave `3`, `21` with tail all 3.
   About 0.06 and 0.60 seconds under 6 seconds each.
3. Direct matrix and fixed-point checks in two Python sessions
   took about 0.03 seconds each under 4 seconds. The initial
   `contact.py` traced the paired cycles in about 2.31 seconds
   under 30 seconds. `dfa.py` checked the projected period and
   component in 2.23 seconds under 15 seconds. The combined
   checker then used 2.19 and 2.16 seconds in the two replays
   below, before adding explicit assertions on counts, vertex
   identities and completions.

## Retained replay

From the root, with no generated chart or scratch file required,
run

```sh
a=research/2026-12-29-tangencies
mkdir -p work/tangencies
(ulimit -t 15; python3 -BS "$a/contact.py" > work/tangencies/pin.json)
cmp work/tangencies/pin.json "$a/contact.json"
(ulimit -t 15; PYTHONHASHSEED=783 python3 -BS "$a/contact.py" > work/tangencies/check.json)
cmp work/tangencies/check.json "$a/contact.json"
```

Both comparisons passed after adding those assertions, about
2.17 and 2.27 seconds. Output SHA-256
`2f4edc9ac58377484f254e255c86cf03cd91f63aa35f69d96199dca1cee7fe6c`.
The [output](contact.json) includes both projected adjacency
digests and the digest of [the parent record](../2026-12-28-double-430/arms.json).
The checker rebuilds the marked graphs, tests every entry and
transition for the matrix propagation convention, and checks
the two periodic paths, outgoing digits, primitivity of the
deterministic readings and the elementary inequalities. It relies
on the parent proof of completeness and competing height bounds.
The renewal, slice and transfer steps are analytic arguments.

The remaining question is whether the many simultaneous small
misses in [the last step](heights.md#missing-heights) can all
occur at one and the same height. There is no test for (H)
in this computation.
