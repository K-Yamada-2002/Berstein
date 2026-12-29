# Independent finite extension and exact displacing examples

The owner solver was extended beyond m≤14. For R=1/10 and m=15…25,
all 15,000 further determinant-grid matrices at the cp35 all-2 state
have contact. Inverse symmetry reduced the search population but
both matrices of each class were counted. The actual positive cycle
certificates were materialized as the split gzip archive and checked
independently using literal DFA transitions, a separate congruence
enumeration and integer matrix identities. This verifies contact,
not the uniform two-loop dimension lower bound for the original
m≤14 statement. The complete replay of the new certificates took
14.314s with memoized literal transitions. The original discovery/
materialization took 16m10.582s, including exact verification during
generation, on a shared cloud.

Three exact displacements nearer the identity were found:
* m=10, radius 19/100, matrix (96,16;−19,101)/100;
* m=16, radius 45/256, matrix (248,40;−45,257)/256;
* m=18, radius 4/27, matrix (320,48;−47,321)/324.

The independent literal one-side rejecting DAGs have 41, 42 and 47
nodes, respectively; all child edges are either a strict rational
corner sign, an illegal digit, or an earlier node. No infinite path
can meet these projectivities. The separate full both-side
bounded-state verifier in the parent audit independently confirms
noncontact in both X and cp35. Thus any universal near-identity
contact radius is strictly less than 4/27; a positive radius remains
unproved.

Further bounded search with the source's DFS and exact cycle
self-checks found no misses or unknowns at R=1/7 for the 54,726
matrices in complete orders m=3…26, nor at R=1/8 for the 43,566
matrices in complete orders m=3…27. These two populations overlap.
They are **solver search records, not independently materialized
full sets of contact certificates**. Both searches were intentionally
stopped during the next orders; no assertion about the unfinished
orders is made. Even the independently replayed 15,000 positives
at fixed finite orders do not establish H.

Reproduction from the audit root:
```sh
cd extension
sha256sum -c witness-parts.sha256
cat witnesses-15-25.jsonl.gz.part-* > /tmp/witnesses-15-25.jsonl.gz
cat witnesses-15-25.jsonl.gz.part-* | sha256sum | diff - witness-whole.sha256
cd ..
python3 -B rational_positive.py --verify /tmp/witnesses-15-25.jsonl.gz
for n in R19 R1758 R1481; do
  python3 -BS rational_negative.py --verify extension/rational-$n-cert.json
done
```
The local copy of graphs.py is the exact pinned owner's witness
search source (4e3d4fbc1a8c6598dbc841f9c222935da709b646);
wrapper imports were adjusted to this directory only. To regenerate
the 15,000 positive witnesses run rational_positive.py 15 25 10 with
an output gzip path and compare the per-order digest transcript.
