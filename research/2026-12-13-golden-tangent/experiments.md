# Replay and research log, 2026-12-13

Base Berstein `968baf6410ed6b76d03ff914ccb8cd2d3a0622cb`
([draft #74](https://github.com/K-Yamada-2002/Berstein/pull/74)).
Pinned upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` unchanged.

From the repository root, use a little-endian machine with
Python 3.10+ with assertions, `patch` and a C++17 compiler with
128-bit integers.

```sh
set -e
here=research/2026-12-13-golden-tangent
python3 scripts/check_upstream.py
python3 -B "$here/constants.py" | diff -u "$here/constants.json" -
python3 -B "$here/project.py" | diff -u "$here/projections.json" -
```

Both checks passed. [Constants](constants.json) includes the
[previous classifier](../2026-12-13-shared-shapes/departures.py)
and witness checks. [Projection report](projections.json)
includes the regenerated table hash, every parameter interval,
ending point, error levels and usage counts by entry. The proof
requires the arguments in [the main note](README.md),
[the projection note](projection.md) and [the second scale](inner.md).
There is no Lean formalization or claim of exact interval inclusion
from this table.

## How the entries were selected

At the 53 normalized windows in the final replay the order of all
entries is fixed. Exploratory runs reused the 18-state graph
and 52-level table from #74. The search began with the 36
unordered pairs drawn from `11,12,13,21,22,23,32,33`. The missing
`31` would already complete a `131` using the initial ones.

When the projection stalled, a diagnostic version printed the
uncovered endpoint. With $p$ fixed to the representative power
(or zero in the limiting interval), extend the wider projected
cylinder by all three digits, retaining only pairs meeting the
endpoint. Stop at 12,000 queued pairs or total prefix length
40. Admit a new pair when one stem contains exactly one extra
`131` with a sufficiently low rival height. Shorten the other
stem to two letters and supply up to eight new pairs at a time.
An initial filter incorrectly deduplicated by the prefix before
the exception. Keeping only already certified exceptional
prefixes in that filter resolved this search issue. The replay
uses neither the floating decisions nor the diagnostic patch.

* At inverse tolerance $10^9$ a fixed short menu stalled near
  $d=0.16314087$ at $p=0$. The longer stems reached the end
  for the tested individual exponents 6 through 16, zero and
  the box starting at 23. The exponents between these tests were
  still unverified at that stage.
* Trials at $10^{10}$ and $82\cdot10^9$ suggested the 22 entries
  now used. A uniform $10^{11}$ attempt stalled near
  $0.16311897055$ in the tail box. This motivated the split
  at 0.065 and the investigation of the limiting pair `12 / 21`.
  The stall has no implication about a gap. Finite depth checks
  suggested uniqueness, now proved analytically in [inner.md](inner.md).
* The first all-scale replay used an unnecessarily high common
  guard of 4.2355 and stopped at its lower-bound comparison for
  the window starting at exponent 5. Direct checks gave all
  exceptional upper bounds below 4.234. The final run uses this
  stronger upper estimate and a lower bound valid for both
  signs. It covers exponent 4 on a smaller interval, every
  exponent from 5 onwards, and the zero parameter. All
  16,541,640 advances passed. No input roots are added at runtime.

**Next question.** Does $D\subseteq C$? A proof would give a
quadratic bound on the distance to the actual spectra. A single
certified hole would yield gaps at arbitrarily small scales.
The equal derivatives at `12 / 21` suggest trying a return with
two different fractional maps after this pair. Their distortions
differ, so simply replacing both maps by the same linearization
would lose the zero-error conclusion.
