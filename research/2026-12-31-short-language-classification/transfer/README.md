# Conditional stable-band transfer targets for the new n5 languages

This is a conditional application of the existing stable-band transfer theorem in `research/2026-12-21-transfer/README.md` and its independent review in `research/2026-12-21-transfer-audit/README.md`. The theorem's required properties of cp35 are explicitly listed in the latter: strongly connected ordinary language with the all-2 state, full binary freedom, and a uniform noncentral height bound sufficiently below the marker. The proof's two independent multiplicative scales and all-2 buffering do not use any other special structure of cp35. In particular it extends without changing the previously checked marker/return data to both verified n5 backgrounds, for target rationals q of denominator at most 220 satisfying `q > B + 10^-5`, where B is the rigorous uniform cap. The background comparison across the 24-digit buffers costs less than 10^-6, the old marked blocks have margin 10^-3, and 52-digit all-2 separators still suffice to repeat them. Both new live graphs are reversal-symmetric and admit connectors in at most five steps to and from the all-2 state, as checked by forward/backward BFS. The full binary shift is checked directly from actual 5-blocks.

| n5 background | eligible rational targets | those below the current frontier 4.311350055452570359 | first eligible rational |
|---|---:|---:|---:|
| 220-block, T=4.2 | 4,743 | 1,674 | 361/86 |
| 222-block, T=4.25 | 4,469 | 1,400 | 565/134 |

Counts use the exact cap enclosures from the independent height DP, total 6,184 target rational values checked against the complete denominator≤220 enumeration. If the stable-band hypothesis H is established for one of these languages, every corresponding target is an interior point of both spectra. **H is not established. These are not new interior points, intervals, or a solution of the conjecture.**

Reproduce: in a scratch copy of the n5 verified package place `transfer_counts.py`, run `python3 transfer_counts.py /path/to/pinned/main/research/2026-12-14-balanced-rational/pairs.txt.gz`, and compare byte-for-byte with `transfer-counts.json`. Pinned pair input SHA in receipt. The earlier transfer proof and its independently verified 6,184 marker data are reused, not re-proved here.
