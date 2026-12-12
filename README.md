# Berstein

Finding intervals contained in $M \cap [4.1, 4.52]$.

![Recorded intervals in the Markov spectrum](docs/intervals.svg)

The connected interval within the target is currently verified down to
[4.3734731849803530276…](research/2026-12-12-predecessor-ratio-holes/README.md), with the exact algebraic bound in the proof.
This is a certified lower extent, not a claim about the component endpoint.

## Right of 4.52

![The verified interval from 4.52 to the exact endpoint α, then two open gaps shown on separate linear zoom levels. Gray regions are not classified by this figure.](docs/right-end.svg)

The two gaps are maximal in both the Lagrange and Markov spectra. See the
[exact endpoints and proofs](research/2026-11-23-right-of-452/README.md).
Regenerate the figure with `python3 scripts/render_right_end.py`.

## Below 4.1

[Exact endpoints of a maximal gap just above 4.0805](research/2026-11-30-gap-4080500/README.md), outside Berstein’s target interval.

[Five more maximal gaps near 4.0805–4.0806, with exact endpoints](research/2026-12-09-gap-40806-five/README.md).
