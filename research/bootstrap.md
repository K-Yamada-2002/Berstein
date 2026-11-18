# Bootstrap verification — 2026-11-18

## Source and recorded baseline

- Pinned source: `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`.
- Historical result record: `32bb8505435c58c2380c668ad67da9a1c97312eb`, dated 2026-10-15.
- Rational inward interval `[4.51104888,4.52]`, forbidden `{31313,13131}`.
- The complete old verifier lives in `Markov_interior/old/`; current V2 work is not a replacement for it.
- Existing proof and fixed certificate bytes are preserved through a pinned submodule, not modified or regenerated.

## Checks actually run

- Public upstream shallow clone succeeded, HEAD matched pin.
- Local submodule materialization and `python3 scripts/check_upstream.py` passed.
- `python3 -m unittest discover -s tests -v`: 14 passed.
- Deterministic SVG generation and `--check` passed.
- SVG parsed as XML, rendered using PyMuPDF, visually inspected: ticks, short right-hand interval, date, forbidden words and verification-status legend visible.
- C++17 compiler is available. SageMath is not installed in this execution environment.
- Full Markov interval verifier, full C++ table replay and Freiman proof were **not run** during bootstrap. The initial record therefore remains `upstream-reported`.
- No new mathematical interval was found in bootstrap. No upstream repository files or refs were changed.

## Next research step

1. Obtain a Sage-capable execution environment and independently reproduce the baseline; keep the full report and code pin before changing registry status.
2. Inspect exactly how the available `prepare.py --forbidden` choices implement the language before adding another forbidden set. The current CLI is not an arbitrary-word-set interface.
3. Use bounded experiments on the existing generator/kernel, saving parameters and completion status. A round-limited nonempty table is not a certificate.
4. Only promote an interval after exact closure, root coverage, noncentral bounds and applicability of the infinite argument have all been checked.

The root dot manages the requested recurring schedule. Submodule updates, algorithm changes and expanded proof claims require deliberate review; automatic pulling of upstream main is not part of a run.
