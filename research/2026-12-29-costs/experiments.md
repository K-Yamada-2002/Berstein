# Record of the return calculation

2026-12-29 UTC. Source for all prior results on branch
`codex/berstein-20261228` was
`e4956ed6f5c0b229a1c09d8528e5cf0ed2c6618b`.
The upstream submodule stayed at
`3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`.
This is an analytic proposal. No interval or coverage data changed.

For the exact numerical substitutions and finite matrix checks
run from the root with Python 3 and assertions enabled.

```sh
d=research/2026-12-29-costs
(ulimit -t 4; time python3 -BS "$d/check.py" | diff - "$d/check.json")
```

The [output](check.json) was generated in 0.14 user and 0.01
system CPU seconds, and replayed identically in 0.14 and 0.02,
with a 4 CPU second cap per process. The tests include the
following.

* Evaluate (7) and (8) from the recorded outer bounds at $b=1$,
  including $\kappa=6$ and the table in [the count](budget.md).
  The input bounds are the ones in the linked earlier proofs.
  No new pressure computation was needed.
* Check the rank-one determinant formula (10) for pure
  translations, the signs of the completed marked words
  and the two free digits for all sequences of at most four
  short period pairs at both base points. This gives 62 tests
  per point. It also recovers the four small Farey examples.
* Take every ternary word through length five, including
  the empty word, in the diagonal identities. Both signs give
  728 tests and 281 different values of $n$. This tests matrix
  identities only. The language and padding conditions apply
  separately. Enumerate all 81 integer matrices with entries of
  absolute value at most 1 for the eight nilpotents in (12).

Preliminary `python3 -BS -` calculations evaluated the threshold
with $d$ equal to .649110741755, .649110741756, .650277769705,
.65089529 and .65 for the diagonal, then checked the rational
bounds, the dimensions at powers 2, 4, 6 and 7.8 where applicable,
and the 81 small matrices. Each took about .01+.01 seconds with
caps 3, 4, 3 and 3 CPU seconds respectively. The final check
above supersedes those exploratory numbers.

The proofs use the prior [renewal estimate](../2026-12-29-diagonal/operator.md),
[marked proximity](../2026-12-29-tangencies/pasts.md),
[Farey neighbors](../2026-12-29-heights/windows.md) and the
[transposed contact](../2026-12-29-returns/returns.md).
The algebraic-direction conclusion separately uses
[Ridout's theorem](roots.md#prescribed-directions).
None of the finite checks proves an infinite counting theorem
or a new interval. The next question is whether much longer
returns can give a uniform mechanism at these two heights, or
whether a method avoiding near returns is needed.
