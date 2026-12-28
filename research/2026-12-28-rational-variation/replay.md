# Reproduction and limits

Source `96e826cc296411eebe0c771b4cea0ce3a6f2d364`. The four
new scripts use the Python standard library. [chart.py](chart.py)
pins the prior guard and graph sources and data by digest.
The read-only upstream remains at
`3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`.

## Exact replay

From the repository root, Python 3.12.2, single process per check.

```sh
set -eo pipefail
sp=research/2026-12-28-rational-variation
ulimit -t 95
time python3 -BS "$sp/chart.py" | diff -u "$sp/chart.json" -
time python3 -BS "$sp/crosscheck.py" | diff -u "$sp/crosscheck.json" -
time python3 -BS "$sp/polynomial.py" | diff -u "$sp/pressure.json" -
time python3 -BS "$sp/residual.py" | diff -u "$sp/residual.json" -
time python3 -BS research/2026-12-25-rational-proximity/proximity.py research/2026-12-25-fiber-430/necessary.bans | diff -u research/2026-12-25-rational-proximity/receipt.json -
```

All five comparisons passed. Local user CPU seconds
were 0.61, 1.17, 52.71, 56.71, 0.68. The first four outputs
are [chart.json](chart.json), [crosscheck.json](crosscheck.json),
[pressure.json](pressure.json), [residual.json](residual.json).
The last checks the earlier Lipschitz constant. The two
polynomial residual tests share the trial coefficients
and the graph used in the test. The second graph construction
checks the equality language separately. These finite tests
do not check the analytical limit arguments.

## Search notes

Exploratory scripts in ignored `work/rational-variation`
were superseded by the exact tests. `python3 -BS` on
`study.py`, `near.py`, `next.py`, `sync.py` inspected
component counts, inner-word avoidance, 22- and 24-edge
cuts and lookahead lengths up to 11. We retained the
24-edge cut so all accepted endpoints are recurrent.
`PYTHONPATH="$sp" python3 -BS work/rational-variation/loops.py`
searched the binary subgraph by shortest returns from
pairs of outgoing edges. It gave 26 branching starts
and the displayed choice with total length 18.
An initial test using $J$ itself for strict containment
was too strong since $F_1(5/19)=19/24$. The map proof
uses the slightly larger $[0.26,0.80]$ and leaves the
height bounds on $J$ unchanged.

For rough numerical starts we used NumPy 2.5.1 with
one BLAS thread. In the work directory's scripts
`estimate.py 131 "$pg/inner.bans" "$pg/necessary.bans"`
used 17 bisections (`pg=research/2026-12-25-fiber-430`),
`approx.py d delta` used degree 12, 90/175 rounds,
and `detail.py d delta` degree 25, 134/285 rounds
with local CPU caps 12, 28, 21 seconds respectively.
These estimates are excluded from the proofs.

The first exact `polynomial.py dL dU DL DU` at degree 14
and 100 rounds for the first two tests did not certify
the first sign (row 8, stopped on assertion after 1.73
user CPU seconds, cap 85). Increasing these to 18 and
170, and using 25 and 660 for the fiber, proved the two
stated $s$ bounds and
$0.3168594408812<\delta<0.3168594408813$ in 33.22 user
seconds (cap 80). Repeating `DL DU` at 28 and 840 with
the final endpoints passed in 40.88 user seconds (cap 80).
Both final tests are included in the replay above.

## Next question

Can the positive lower variation estimate be made
uniform at every scaled center and all narrower widths?
The exceptional-cover bound permits small open intervals.
The calculation gives no nonexistence result for possible
holes, and no new inclusion in the interval registry.
