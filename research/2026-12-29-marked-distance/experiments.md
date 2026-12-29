
# Reproduction and explorations

29 December 2026 UTC. Upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`
unchanged. The theoretical inputs are specified at their uses in
[the height proof](collar.md) and [the return proof](tuning.md).

After `4e3d4fbc1a8c6598dbc841f9c222935da709b646`, using Python 3.12.2,
single-process pilots, CPU user + system seconds / limit. These
explorations are not used as exclusions.

* `python3 -BS work/fiber-cut/binary.py research/2026-12-28-double-430 research/2026-12-20-width/hazel.json`,
  2.21+.03/9. On each of the two marked cores, project each
  stream and follow the longest suffix which is a proper
  prefix of a Hazel forbidden word. Also tried stream 1
  with entrances. No hits in those checks. Trim after removing
  digits 3 on both streams, 387 and 1,459 states. Following
  first surviving edges to repetition gave binary cycles, including
  samples at 27 and 415.
* Prototype `marked.py` for explicit loop and seam checks, first
  stopped on an import collision (.07+.03/9). Put the unrelated
  graph imports for the seam check in `--pasts` in a separate
  process, then passed (3.57+.04/9).
* `python3 -BS work/fiber-cut/binarylo.py`. Enumerate binary words
  $U$ in increasing lengths 1 to 16, test integrality of
  $\operatorname{adj}(M)[U]M/(-100)$ and factor as a binary word
  by left division, stopping after the first length yielding a
  solution not commuting with `12221`. The first factorization
  missed the single-digit terminal case (.57+.04/6). After fixing
  this, found the two displayed solutions at lengths 5 and 7
  (.04+.01/6). The final proof checks only the two identities.

After `fcda5e8b63bc2c0af6a8c6779cd9295a8e4d87ad`, same upstream.
Final source includes both matrix identities, the graph tests
and the greedy comparisons. Reproduce from the repository root.

```sh
set -eo pipefail
mrk=research/2026-12-29-marked-distance
(ulimit -t 15;time python3 -BS "$mrk/cycles.py") | diff -u "$mrk/cycles.json" -
```

Generation 5.73+.15/14 and replay 4.90+.07/15. Byte identical,
SHA-256 `7ac4f2d7a8395afe1561cb9cfd158582f69556440fcd1c66823be2a18d01e553`.
The test of binary seam states for the two-core candidate only
checks these transitions. No conclusion about its full cover
is used. The remaining question is whether one can suppress
the exceptional parameters while keeping the global ceiling.
