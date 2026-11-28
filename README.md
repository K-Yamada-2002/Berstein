# Berstein

Finding intervals contained in $M \cap [4.1, 4.52]$.

![Recorded intervals in the Markov spectrum](docs/intervals.svg)

The connected interval within the target is currently verified down to
[4√1302/33 = 4.373725709737871…](research/2026-11-28-surgical-cap/README.md).
This is a certified lower extent, not a claim about the component endpoint.

## Right of 4.52

![The verified interval from 4.52 to the exact endpoint α, then two open gaps shown on separate linear zoom levels. Gray regions are not classified by this figure.](docs/right-end.svg)

The two gaps are maximal in both the Lagrange and Markov spectra. See the
[exact endpoints and proofs](research/2026-11-23-right-of-452/README.md).
Regenerate the figure with `python3 scripts/render_right_end.py`.
