# Berstein

This project uses recurring AI-assisted research to investigate **Berstein’s conjecture**: $[4.1, 4.52]\subset L$, where $L$ is the Lagrange spectrum. This is the formulation in Berstein’s 1973 paper (p. 77; see [Erazo, Matheus and Moreira, §1](https://arxiv.org/abs/2611.27731)). We study the target interval and its boundaries in both $L$ and the Markov spectrum $M$.

The method comes from [verify-freiman-constant](https://github.com/K-Yamada-2002/verify-freiman-constant). The key idea is to prove **closure of a finite table**: each row specifies a band for pairs of continued-fraction cylinders, and bands from legal extensions in the same table must cover it. Exact arithmetic checks these covers. Iterating them constructs infinite tails for every value in the starting bands; the proof also controls the continued-fraction heights at other positions. In the latest extension, certified replacements of finite pasts need not be nested: a strictly increasing integer weight, bounded width ratio and compactness instead give the limiting representation.

AI agents run scheduled searches for forbidden words, starting configurations, and tables that can extend the proved interval. The repository records the resulting proofs and certificates alongside exploratory results.

## What is proved

The [current computer-assisted result](docs/research-guide.md#recorded-interval) is

$$
[4.311350055452570359,\;4.52]\subset L\cap M.
$$

This covers about **49.7% of the target by length**, continuously from its right-hand end. The stated lower bound is rounded inward, not the true left endpoint. The exact right endpoint lies [just above 4.52](research/2026-11-23-right-of-452/README.md); the true left endpoint and the full conjecture remain open. The interval displayed above has not been fully formalized in Lean.

![Recorded intervals in the Markov spectrum](docs/intervals.svg)

The figure shows the record **inside the target**: green denotes intervals verified here; amber denotes an upstream result recorded at bootstrap. Uncolored regions are unclassified, not proved gaps.

## Read or reproduce the proof

- [Reserved eleven-rule extension](research/2026-12-29-reserved/README.md) · [complete independent replay](research/2026-12-29-reserved/independent-2026-12-30/README.md).
- [Centered-height window extension](research/2026-12-29-window/README.md) · [independent full replay](research/2026-12-29-window/independent-2026-12-29/README.md).
- [Finite-past replacement extension](research/2026-12-29-restart/README.md) · [full independent replay and guard/compactness audits](research/2026-12-29-restart/independent-2026-12-29/README.md).
- [Ten-rule contextual extension](research/2026-12-28-period-cap/README.md) · [fresh complete replay and independent guard](research/2026-12-28-period-cap/independent-2026-12-29/README.md).
- [Closed thirteen-ban auxiliary-hull table](research/2026-12-28-r13-closed/README.md) · [full independent replay receipt](research/2026-12-28-r13-closed/independent-summary.json) and frozen certificate.
- [Seven-history extension with partial height cuts](research/2026-12-28-seventh/README.md) · [fresh full replay and independent exact cap and arithmetic checks](research/2026-12-28-seventh/independent-2026-12-28/README.md).
- [Grouped history extension](research/2026-12-28-grouped/README.md) · [fresh full replay and independent exact cap and history checks](research/2026-12-28-grouped/independent-2026-12-28/README.md).
- [Two-pasts contextual extension](research/2026-12-28-two-pasts/README.md) · [fresh independent replay, exact noncentral cap and semantic audit](research/2026-12-28-two-pasts/independent-2026-12-28/README.md).
- [Four-word left extension](research/2026-12-25-revisable/local/README.md) · [independent replay](research/2026-12-25-revisable/independent-2026-12-25/README.md) · [prior rank extension](research/2026-12-23-guard/README.md) · [Proof and fixed certificates](research/2026-12-20-width/README.md) · [replay of the previous connected span](research/2026-12-20-width/span.md#11-禁止語の場合).
- [Research guide](docs/research-guide.md) · [interval registry](data/intervals.json) · [method changes](docs/method-changes.md).
- For a citation, use a commit permalink to the proof and its verification record rather than the moving `main` branch.

## Theory

The [theory directory](theory/README.md) organizes structural theorems, analytical proofs and rigorous computational lemmas separately from search logs. It records assumptions, scope, and links to proofs and replayable certificates; ongoing analytical proof proposals have their own review index.

## Lean verification

**[Main theorem declarations and verification guide](docs/lean-guide.md)**: direct links to the Lean source, mathematical statements, and replay instructions.

The ongoing [Lean formalization](research/2026-11-27-lean-mixed39/README.md) uses the same certificate philosophy as `verify-freiman-constant`. The mathematical soundness implications are checked by Lean's kernel; large finite certificates are checked by executing the verified checkers on hash-pinned input files (not by reducing every input byte in the kernel). The source and replay instructions are included, and the numerical interval registry is unchanged.

- **Completed replay:** the connected interval from the exact lower bound $g\approx4.373473241262008879$ to the exact upper bound $\alpha\approx4.520794225892001378$ is verified in $L\cap M$ with the [left-spine replay](research/2026-11-27-lean-mixed39/ternary-annulus/spine-452/b19-replay/README.md) and [exact right attachment](research/2026-11-27-lean-mixed39/ternary-annulus/spine-452/alpha-pilot/exact-limit/README.md). The [right-adjacent gap](research/2026-11-27-lean-mixed39/right-gap-kernel/README.md) has a separate kernel-checked exclusion proof.
- **Main-branch snapshot (23 December):** the [Hazel port](research/2026-11-27-lean-mixed39/adaptive-quarter-pilot/bud-factor/hazel-port-2026-12-23.md) proves the soundness theorem for $[4.311899782451,4.52]$ given acceptance of its entire fixed table and entry manifest. As of 23 December, all 810 entrances and 33,210 noncentral guards and 26,803 of the 1,478,232 table rows were accepted. At that snapshot, the remaining rows, including zero-digit restriction moves, still needed complete replay; the main-branch result is conditional on acceptance.

**Newer replay record (26 December; unmerged draft):** [PR #118, pinned guide](https://github.com/K-Yamada-2002/Berstein/blob/6553ff607336182e4f65f3fd908b80cb88aceb2a/docs/lean-guide.md) records completed ordinary and ranked Hazel replay, connecting $[4.3118997824499431300111733,\alpha]$ in both spectra (kernel-checked soundness and executed large-table checks). The further Branch-19/Astra replay is still incomplete. This evidence is not yet integrated into the main-branch Lean release.

Use the replay README for each stage and its exact numerical and toolchain pins. Some replays intentionally require a separate checkout of the older numerical commit rather than the moving `main` branch.

## Contribute

**Outside pull requests are welcome**, in English or Japanese. Useful contributions include simpler constructions, new intervals or gap certificates, independent replays, Lean proofs, and reproducible negative results. If you have an idea but no certificate yet, an issue or a draft pull request is a good place to start.

See [CONTRIBUTING.md](CONTRIBUTING.md) for what to include and how proposals can be verified and incorporated. Drafts and experiments are not part of the verified interval record, even when they are visible in the repository.

**日本語:** Berstein 予想を目標に、AI が定期的に探索し、証明書の検算と Lean での形式化を進めています。外部からの PR・Issue を歓迎します。日本語で大丈夫です。
