# Finite calculations

29 December 2026 UTC. Source `7c2047416fd4dc6be6ecafc768bd53571e34820b`,
pinned submodule `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`.
The final repeat also includes the unrelated interval work at
`b1b5fb6e3329be2f1c380e3e3181df1df720e871`. All tests local,
CPython 3.12.2, one process for each calculation. Times below
are user + system CPU seconds, then the limit.

## Replay

```sh
set -eo pipefail
d=research/2026-12-29-efficiency
(ulimit -t 8; cd research/2026-12-25-fiber-410
 python3 -BS audit_guards.py . | diff -u audit-guards.json -)
(ulimit -t 24; PYTHONHASHSEED=107 python3 -BS "$d/verify.py" |
 diff - "$d/verification.json")
(ulimit -t 171; PYTHONHASHSEED=107 python3 -BS "$d/pressure.py" |
 diff - "$d/pressure.json")
```

All passed with empty diffs in .08+.01, 6.36+.02 and
100.07+.19 seconds. The first `verify.py` run without a
specified hash seed was 8.47+.07/23. The first
`pressure.py` trial stopped at the CPU limit (37.92+.10/38,
exit 152, **incomplete**). The same code finished in
114.03+.31/125 with no specified seed. Neither the proof
of the lattice estimate nor the renewal argument is certified
by these finite replays.

## Selection and exploratory checks

The initial difference check used the same computation as
`verify.py` minus the marked graph identification and margins.
For both $p=1,3$ the exact command was a standard-input Python
script with `python3 -BS - research/2026-12-28-double-430`
(5.72+.04/18). Insert the argument as the first import path,
then use the following core.

```python
from common import F, chart
for p in (1,3):
    q = F(40+p,10)
    t = chart(q)
    i = t.ids["", "", (10,-p,0,10)]
    seen, k = {i}, 0
    while not seen <= set(t.fwd):
        assert seen <= set(t.live)
        seen = {j for u in seen for _,_,j in t.live[u]}
        k += 1
        assert k < 150
    print(q,i,k,len(seen),len(seen-t.main),t.stats["components"])
```

Start IDs 155 and 161, first all-recurrent steps 23 and 24,
destination counts 76 and 105. All destinations were in
the largest component in each case. The final checker
also verifies the edge-by-edge comparison with the marked core.

The disposable command
`python3 -BS work/efficiency/peek.py 39 inner necessary`
used the 39 bans and then the two
[stored lists](../2026-12-25-fiber-410/SHA256SUMS), in that order.
On the trimmed graphs without future minimization, use degree 7
and 63 iterations of `polynomial.candidate`. Round exponents
to multiples of $10^{-9}$. Estimate the log eigenvalue from
the log ratio of sums of constant terms after and before
one unaveraged step. Take three secant steps from .65 and
.632. Approximate locations .651177116, .650894084 and
.650895274 (last one after just two steps). Exit 152 at
26.90+.12/27 s, **incomplete**, used solely to pick trial
exponents. The final tests use degree 18, 170 iterations,
a separate polynomial residual calculation and no floating
point decision. Both files retain the original bans unmodified.

For the last table of [the pressure note](pressure.md) the
arithmetic was checked by `python3 -BS -` with `fractions.Fraction`
under a four-second limit. A preliminary test of .549 and
.477 gave negative second slack at 4.1 and two positive
slacks at 4.3. The final .54759 and .47769 gave the respective
pairs (.042658651504, .00000459991945) and
(.00001192151570377, .030493653263582) to the digits shown.
Use the displayed formulas with the upper endpoints for both
dimensions. All four final entries are positive.
