# Combined live-wanted recapture and nonuniform-atlas order control

2026-12-25 JST; source baseline `688bf3a709898625e204203ef38fb0f0be33118f`.
No upstream change, **no new spectral interval**.

The live-wanted donor tier by itself is already demonstrated by earlier
controls (including PR #123); the new integration here is with the
run-compressed discovery engine, nonuniform rooted shape atlas, and
exact successful-capture traversal comparison. In addition, the
wanted-only recapture pass examines existing high-missing-dependency
proof blocks. Restrict an alternative exact proof to locally proved
and currently demanded donor runs (the latter intersected with the
still-valid candidate, refreshed on deletion, collection and demand
changes). Recapture using the alternate-order chooser; replace the
original capture only if the lexicographic donor score strictly improves.
Require the fresh capture to have zero undemanded volume. A failed
alternative preserves the old proof. Exact projection arithmetic and
fixed verifier are unchanged.

This experiment compares **combined** live tier and wanted-only recapture
off versus on, with the same atlas, order chooser, trimming, priority,
candidate mask and root. It does not isolate the marginal effects of
the tier and recapture individually. A deterministic 1,000-pop seed
is regenerated from the already verified Petal original fixed mask,
with all 1,000 live blocks (16,178 retained atoms, 2,114 pending rows).
The seed and both final tables are bound by SHA256.

| Petal root1036 [2,33) | baseline | live tier + recapture |
|---|---:|---:|
| final live atoms | 59,339 | 45,409 |
| nonempty rows | 4,196 | 3,769 |
| additional pops | 4,759 | 4,252 |
| final pending | 0 | 0 |
| original exact verifier failures | 0 | 0 |
| independently audited atlas verifier failures | 0 | 0 |

This is a 23.5% reduction in actual verified table atoms on a known
positive control, not a runtime improvement: main phase was 2.51s vs
4.68s, and live recapture additionally cost prephase time. Both full
closed subtables, including the entire original root, pass the
**unmodified original integer fixed-table verifier without conditional
shape restrictions**, and separately pass the rooted atlas verifier.
The explicit new capture controls (5 wanted-only relinks) reduced
local missing counts, starting 40,747→24,960 with 623/727 successful
replacements and pending rows 2,114→1,713. No claim for other backgrounds.

Replay in a clean directory:

    bash replay.sh /path/to/Berstein /fresh/work-directory

The original root, chart, atlas, and Petal fixed mask are those of the
published atlas-diagnosis and width packages. The script independently
checks the prior shape atlas, regenerates the same exact seed and
two final subtables, checks SHA256 and timing-independent search counts,
then checks both complete masks with each integer verifier. The
deterministic control quotas finish well inside the time caps in the
measured run; a time-capped replay is not acceptance.
