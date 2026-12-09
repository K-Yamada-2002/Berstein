# Connected Lean validation across 4.52

The kernel theorem `Berstein.Release452.to452` connects the older
five-part spine to 4.52 on explicit finite acceptance hypotheses.
`exact53_to452` attaches the earlier #53 exact floor, and
`beyond452` attaches the first two right-hand certificates.
Together with the pinned successful check runs, the **continuous**
span verified here is

```text
[exact #53 floor 4.373476617354999912607506… , 4.52074679392250] ⊆ M₃ ∩ L
```

This does not move a numerical endpoint or settle the Berstein
conjecture. It does not formalize the more recent left extensions
#54–#59 or the remaining fixed-exception and periodic-alpha right
attachments. The [B19 pilot](b19-pilot/README.md) proves its separate
rational guard and pad, not its concrete certificate acceptance.

## New replays and composition

| Finite input | Included span used here | Adopted rows | Geometries |
| --- | --- | ---: | ---: |
| Nine-palindrome | [4.468395306, 4.47197] | 6,545,435 | 900 |
| Atomic floor | [4.47197, 4.47214] | 7,890,579 | 1,156 |
| Single 313 | [4.472137, 4.50929088] | 2,131,652 | 324 |
| Length-four reused families + 33 annulus | [4.50928, 4.51125527] | 5,851,660 | 900 |
| Original two-word upstream table | [4.51125, 4.52074150] | 4,260,954 | 676 |
| Length-four right bridge | [4.52074150, 4.52074679392250] | same length-four table | same input |

The rational bound 4.472137 is **above** √20. It suffices because
the atomic band overlaps it; no claim is made here to have rebuilt
the single-313 analytic guard at exactly √20. The two right-hand
grafts have different guard profiles and entries, but reuse the
two byte-identical already checked tables. The certifier enforces
each upper-root cap on the actual inward band and does not let
a lower root inherit a higher allowable cap.

Earlier successful inputs are referenced, not counted again here:
[the five 4.32.2-pinned receipts](../../patched-4322/bridge-receipts.json),
[#53](../../second-outward/replay/verification.json),
[#52](../../outward/replay/verification.json) and
[R7/W13](../../lean-r7/README.md). Exact adjacent endpoints and
overlaps are compared in Lean. The B19 check is a separate pilot.
No assumption is made that sorted lower bounds alone suffice:
each `FiniteCover.check` uses a concrete order, tests both overlap
directions and checks both outer endpoints. The published grouped
nine/atomic rows are read from their *lower* endpoint upward.

## Trust boundary and reproduction

The new results use Lean 4.32.1
`f054605aea4b840552cca2e725580bffd1e1b704` with Mathlib
`520045ab14e26149ee970e2e617ca04b09bde5d6`; this does not
claim a fresh build of these new modules on 4.32.2. Axiom audits
allow only `propext`, `Classical.choice` and `Quot.sound`. The
kernel checks the acceptance implications, all-position tree
arithmetic, the infinite constructions and the interval joins.
The hash-pinned actual graph/atlas/root/mask input checks and all
successor rows were checked by executing Lean, not by reducing
the full bitmaps inside the kernel. The earlier memo equality
theorem connects the execution variant to the original checker.
The C++ exporter proposes an untrusted list of witnesses.

Build the [annulus overlay](../README.md), [all-scale addition](../all-scale/README.md),
the existing [patched spine](../../patched-4322/bridge-replay.md) source
and [#53 modules](../../second-outward/README.md) with the stated
Lean pin. Supply their compiled module search roots in `LEAN_PATH`.
Run `bash prepare-floors.sh TEMP_DIR` for the immutable nine and
atomic inputs. Use the prior [short-313 input construction](../../patched-4322/bridge-replay.md),
and copy (or symlink read-only) the pinned upstream
`Markov_interior/old/certificates/table.{dat,meta.json,alive.bin}`
as `candidate.dat`, `candidate.meta.json` and `adopted.bin` in
the two-word input directory. Run `proposers/emit-atlas.py` on that
directory to produce its `atlas.dat`. All four files are hash-pinned.

Then run `bash verify-spine.sh BUILD_DIR ANNULUS NINE ATOMIC SHORT UPPER`.
It compiles the proof modules and runs the actual finite entry,
atlas and mutation checks. For full successor replay, use
[the existing streaming driver](../../replay-memo/replay-stream.py)
with the dedicated summarizer in `proposers/` for each input,
and the [length-four runner](../replay/verify-length4-full.sh)
for the annulus. The independent summarizers check all
geometry ranges and bitmap counts, not just an exit code.
The [receipt manifest](receipts/manifest.json) pins the exact
file triples and confirms the coverage reported above.
