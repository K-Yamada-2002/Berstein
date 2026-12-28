# Replay and provenance

28 December 2026 UTC. Started at
`be53b18eb255ee241a67d224c03e7155cdbfca2d` with upstream
`3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` untouched.
The graph search derives from the [single-root reconstruction](../../theory/verified/check-full-fiber.py).
It uses the [39 strings](../2026-11-24-near-4p1/necessary-complete.json)
and the arithmetic class from [radical.py](../2026-12-28-rewrite/radical.py).
The paired statement and dimension estimates use the arguments
in this directory. Only the numerical interval for $\delta$
uses a previous dimension certificate.

```sh
d=research/2026-12-28-double
v=work/double
mkdir -p "$v"
(ulimit -t 9; time python3 -BS "$d/check.py" > "$v/recheck.json")
cmp "$v/recheck.json" "$d/replay.json"
(ulimit -t 10; time python3 -X dev -BS "$d/check.py" > "$v/dev.json")
cmp "$v/dev.json" "$d/replay.json"
shasum -a 256 "$d/replay.json"
```

Python 3.12.2, standard library, one process per run, verification
requires assertions. The two final runs took 2.02 + 0.02 and
2.50 + 0.02 CPU seconds. Both exit 0.
[The recorded file](replay.json) has SHA-256
`5c1d3f559217b6bc6e3c0e1741bf876e4cd418725c08412d079df27fd63560db`.
The finite searches compare rational bounds or use arithmetic in
$\mathbb Q(\sqrt2)$. The formulas at $A$ are checked by exact
equality of periodic tails and by enclosing the sum. The two
runs use the same implementation.

## Discovery trials

The following names are local prototypes in `work/double`.
Their numerical choices and matrix identifiers are unnecessary
for replay. With `r=research/2026-11-24-near-4p1/necessary-complete.json`
the invocation was `python3 -BS "$v/$name.py" "$r" $level $depth`,
omitting empty arguments and setting a CPU limit as below.

| Prototype | Levels, depth if specified | CPU cap in seconds | Outcome |
|---|---|---:|---|
| `probe` | 4.1 default | 13 | 899 vertices on bi-infinite paths |
| `levels` | 4.1, 4.10004 | 11 | corrected interchanged descriptions of lower and upper bounds, 39 and 37 bans |
| `blocks` | 4.1013 | 13 | 23 bans |
| `blocks` | 4.1002509, 4.10026, 4.10004 | 9 | inspected the additional factors |
| `examine` | 4.10026 | 8 | candidate critical paths |
| `lp`, `lp2` | 4.1002519, 8 | 8 | first two trials failed on a syntax error and a missing original list, corrected run 80 leaves |
| `lp2` | 4.1002519, 20 | 10 | 5,840 leaves, no exact endpoint test |
| `blow`, `critical` | 4.10026 | 8, 7 | 36 paths, four unresolved by independent minima |
| `post` | 4.10026 | 8 | built a bridge, two periods and the return connector |
| `check`, `check2`, `check3` | 4.1, also 4.10026 for `check2` | 8, 6, 6 | greedy maxima, binary access, past extensions |

The early probes used slightly larger coefficient ranges (563
candidate matrices and 530 starts, before inserting an optional
affine start), numerical diagnostics, and tentative filters.
They do not certify any exclusion. Short arithmetic trials
(caps 3–5 seconds) identified the two quadratic fields and
the complete-quotient matrix. The graph prototypes ran in
under 2 CPU seconds each. The exact version uses tighter
proved ranges and never catches an assertion to skip a state.

For the dimension comparison the discovery trials
`python3 -BS "$v/$name.py" "$d"`, cap 11 seconds each,
used `sub`, `extra`, `period`, `realign`. The first found
the 899-state product core. Just deleting unused edges in
the 33-ban graph still admitted extra words, so the full
two-suffix product is essential to this proof. The others
found the two periodic vertices and the exact change of
indices. All relevant comparisons are included in `check.py`.

Intermediate checks used CPU caps 4, 9, 10 and 12 seconds.
An attempted replay on the system Python launcher stopped
before running the checker because its developer tool license
was unavailable. No settings were changed. Both final replays
used the working project interpreter.

## Scope and next questions

The graph proof is an upper classification for the simultaneous
tail constraint, with separate constructions for attainment.
The dimension comparison has no extracted numerical constants.
An open question is how to use the additional freedom after
leaving the exact relation to prove coverage of **every**
height near $4.1$. The constants at the two edges of this
paired gap do not settle that question.
