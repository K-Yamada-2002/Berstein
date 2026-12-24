# Full-language clock: quotient after forced chains and partial-state merging

24 December 2026 JST. Supplement to the whole-language X clock.
Same 9 bans, same complete raw future language from all-2, same
conditional transfer setting. No claim of new interval, (H), gap
or changed background maximum/dimension.

Instead of imposing a shape-compatible deterministic quotient
before contracting forced digit chains, contract the raw-memory
graph first. Future classes are now classes of *block-labelled*
futures; refine the greedy past-shape-box partitions by
block-transition congruence until stable. Equal labelled
transitions therefore lift to the literal raw-memory graph,
and the shape-compatible union of bounds remains valid.
At each 3-way branch add legal 12 and 23 partial states as before;
if two such partial states have the same two (destination,word)
moves and the convex union of their raw-past boxes has width
≤.04, merge them. The tail box is identical and every incoming
and outgoing bound is independently checked; no zero-digit
restriction is permitted from a partial state. Retain legal
compositions of two block steps as before.

| construction | raw suffix memory | ordinary branch states | total states | move edges | largest ordinary shape width | largest partial shape width |
|---|---:|---:|---:|---:|---:|---:|
| prior pre-contraction quotient | 3 | 16 | 40 | 1,033 | .02970585408 | at most .02970585408 |
| post-contraction + partial merge | 3 | 16 | 36 | 939 | .02970585408 | .02970585408 |
| narrower ordinary box, post-contraction + partial merge | 4 | 20 | 42 | 1,119 | .018149029153 | .02970585408 |

The two new graphs are exact rational inputs. The independent
raw suffix audit (not relying on the quotient or memory labels)
accepts every move matrix, every tail/past inclusion, legal
paths from all-2 and zero-digit acyclicity. The independent
complete-language audit rebuilds the raw 20-context live
strongly connected graph, checks the shortest legal ordinary
block for every allowed first digit in every reachable pair
and verifies that it equals the forced raw chain to the next
branch; all 47/59 blocks match for the memory-3/4 versions.
This is a structural representation gain, not proof of stable
projective closure or a controlled runtime/coverage improvement.

Run bash replay.sh: reconstruct the two frozen graphs and
generation JSON byte-identically, and replay their raw/context
and full-language equivalence certificates with standard
Python 3. The previously verified X cap and tail dimension
remain unchanged.
