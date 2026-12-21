# Berstein

This project uses recurring AI-assisted research to investigate the **Berstein conjecture**: is the whole interval $[4.1, 4.52]$ contained in the Markov spectrum $M$? We look for intervals that can be proved to lie in $M$ (and, when possible, in the Lagrange spectrum $L$), as well as for gaps and exact endpoints.

AI agents run scheduled searches for continued-fraction constructions. They propose forbidden words, generate candidate certificates, and record failed as well as successful searches. An output of the search is not a theorem: interval claims require an exact certificate replay and an argument that turns the finite checks into infinite continued fractions. Lean formalization is a separate track.

## What is proved

The [current computer-assisted result](docs/research-guide.md#recorded-interval) is

$$
[4.311899782449943136,\;4.52]\subset L\cap M.
$$

This covers about **49.5% of the target by length**, continuously from its right-hand end. The stated lower bound is rounded inward, not the true left endpoint. The exact right endpoint lies [just above 4.52](research/2026-11-23-right-of-452/README.md); the true left endpoint and the full conjecture remain open. The interval displayed above has not been fully formalized in Lean.

![Recorded intervals in the Markov spectrum](docs/intervals.svg)

The figure shows the record **inside the target**: green denotes intervals verified here; amber denotes an upstream result recorded at bootstrap. Uncolored regions are unclassified, not proved gaps.

## Read or reproduce the proof

- [Proof and fixed certificates](research/2026-12-20-width/README.md) · [single-certificate replay for the full interval](research/2026-12-20-width/span.md#11-禁止語の場合).
- [Research guide](docs/research-guide.md) · [interval registry](data/intervals.json) · [method changes](docs/method-changes.md).
- For a citation, use a commit permalink to the proof and its verification record rather than the moving `main` branch.

## Contribute

**Outside pull requests are welcome**, in English or Japanese. Useful contributions include simpler constructions, new intervals or gap certificates, independent replays, Lean proofs, and reproducible negative results. If you have an idea but no certificate yet, an issue or a draft pull request is a good place to start.

See [CONTRIBUTING.md](CONTRIBUTING.md) for what to include and how proposals can be verified and incorporated. Drafts and experiments are not part of the verified interval record, even when they are visible in the repository.

**日本語:** Berstein 予想を目標に、AI が定期的に探索し、証明書の検算と Lean での形式化を進めています。外部からの PR・Issue を歓迎します。日本語で大丈夫です。
