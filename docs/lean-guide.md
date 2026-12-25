# Lean theorem and verification guide

Start here to find the main mathematical statements rather than the chronological research notebooks. This is an index of the formalization integrated in [PR #113](https://github.com/K-Yamada-2002/Berstein/pull/113), with replay status as of 25 December 2026.

## Main theorems

| Result | Lean declaration | Verification and reproduction |
| --- | --- | --- |
| Left spine: $[g,4.52074679392250]\subset L\cap M_3$ | [`Berstein.B19Sharp.linked_exact_of_checks`](../research/2026-11-27-lean-mixed39/ternary-annulus/spine-452/b19-replay/B19Release.lean#L11) | [Completed fixed-table replay](../research/2026-11-27-lean-mixed39/ternary-annulus/spine-452/b19-replay/README.md#completed-successor-replay) · [commands](../research/2026-11-27-lean-mixed39/ternary-annulus/spine-452/b19-replay/README.md#reproduce) |
| Right attachment and exact limit: $[g,\alpha]\subset L\cap M_3$ using the left spine | [`Berstein.RightAnnulus.fully_joined_right`](../research/2026-11-27-lean-mixed39/ternary-annulus/spine-452/alpha-pilot/exact-limit/RightFullyJoined.lean#L15) | [Completed replay; exact shared splice, all annuli and limit point](../research/2026-11-27-lean-mixed39/ternary-annulus/spine-452/alpha-pilot/exact-limit/README.md#reproduce) |
| Maximal gap $(\alpha,\beta)$ in both classical spectra | [`Berstein.GapExclusion.maximal_common_gap`](../research/2026-11-27-lean-mixed39/right-gap-kernel/GapRelease.lean#L8) | [Kernel-checked endpoints and exclusion](../research/2026-11-27-lean-mixed39/right-gap-kernel/README.md) |
| Hazel: $[4.311899782451,4.52]\subset L\cap M$ | [`Berstein.AdaptiveHazelTraceCheck.hazel_span_of_parsed_cached_partition`](../research/2026-11-27-lean-mixed39/adaptive-quarter-pilot/bud-factor/HazelAcceptanceSound.lean#L117); [mathematical span theorem](../research/2026-11-27-lean-mixed39/adaptive-quarter-pilot/bud-factor/HazelComplete.lean#L127) | [Completed 1,478,232-row fixed-table replay and exact partition](../research/2026-11-27-lean-mixed39/adaptive-quarter-pilot/bud-factor/hazel-replay-2026-12-24/README.md) |

Here $g\approx4.373473241262008879$, $\alpha\approx4.520794225892001378$ and $\beta\approx4.520794225970451307$; the linked definitions specify the exact values, not rounded decimal endpoints. $M_3$ is the Markov spectrum constructed using digits 1, 2 and 3, so its membership implies membership in $M$. The left spine and right attachment together verify the connected span through the exact endpoint $\alpha$; the right gap is a separate theorem. The true left endpoint of the connected component is unknown.

## How the proof is organized

- **Definitions:** [classical Lagrange spectrum](../research/2026-11-27-lean-mixed39/lean-r7/PerronClassical.lean#L66) and [equivalence of approximation definitions](../research/2026-11-27-lean-mixed39/lean-r7/PerronDefinitions.lean#L57).
- **Mathematical bridge:** [Perron-to-classical membership](../research/2026-11-27-lean-mixed39/lean-r7/PerronClassical.lean#L153), successor coverage, infinite continued-fraction realization and noncentral height bounds. The main declarations above assemble these obligations.
- **Checkers and certificates:** the [B19](../research/2026-11-27-lean-mixed39/ternary-annulus/spine-452/b19-replay/README.md), [right attachment](../research/2026-11-27-lean-mixed39/ternary-annulus/spine-452/alpha-pilot/exact-limit/README.md), and [Hazel](../research/2026-11-27-lean-mixed39/adaptive-quarter-pilot/bud-factor/hazel-replay-2026-12-24/README.md) replay guides specify the fixed inputs, exact command sequences and toolchain pins. They may require a separate pinned numerical checkout and a prepared Lean overlay.
- **Historical work:** [Lean research log](../research/2026-11-27-lean-mixed39/README.md) and [cumulative method changes](method-changes.md). For a smaller worked example of width-ratio geometry, see [Bud](../research/2026-11-27-lean-mixed39/adaptive-quarter-pilot/bud-factor/README.md).

## Reading the verification status

The interval soundness theorems prove in Lean that if the stated checks accept, then the resulting points belong to the spectra. For large tables, the complete acceptance evidence is obtained by executing the verified checkers on the pinned artifacts; this is not a kernel reduction of every input row. The right-gap theorem has no external table-acceptance premise.

The completed connected span now reaches from 4.311899782451 to $\alpha$. The [numerical proof record](research-guide.md#recorded-interval) reaches approximately $1.06\times10^{-12}$ farther left. The simultaneous rank strategy now has [an end-to-end conditional soundness theorem](../research/2026-11-27-lean-mixed39/adaptive-quarter-pilot/bud-factor/HazelRankAcceptanceComplete.lean) for the older microscopic extension to 4.3118997824499431300111733. Its [replay record](../research/2026-11-27-lean-mixed39/adaptive-quarter-pilot/bud-factor/rank-2026-12-25/README.md) distinguishes complete input, reach and height-guard checks from the ongoing full first-rank tree replay. The ordinary Hazel replay accepts all 1,478,232 fixed rows, 810 entrances and 33,210 noncentral guards.

For citations, pin the relevant theorem and replay record to a commit. This index does not change numerical results, proof sources, certificates, or replay paths.
