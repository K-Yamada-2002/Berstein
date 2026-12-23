# CP26: a guarded net in a previously uncovered window

2026-12-22 JST. Base main `bf34db7ee7ca3d090256984c4760219d291be32a`.
Pinned upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` is unchanged.

## Result (not an interval inclusion)

For the reflection-invariant forbidden list

    11131112 11131113 1312 1313 21113111 2131 31113111 3131

the following is an exact finite proximity certificate:
$$
  \forall t\in[4.242642,4.27],\qquad
  \operatorname{dist}(t,L_3\cap M_3)\le 10^{-9}.
$$
Hence **no open gap wholly contained in this entire window in either
classical spectrum has length greater than $2\cdot10^{-9}$**.
The independent extension replay also gives distance at most $10^{-8}$
for every point of [4.27,4.312], overlapping the previously certified
interval [4.311899782449943136,4.52]. Thus throughout [4.242642,4.52]
the distance is at most $10^{-8}$; any open gap wholly contained
in that window has length at most $2\cdot10^{-8}$.

The Kf + short-CP26 repair chain extends the same $10^{-8}$ proximity
mesh down to 4.216371, and the CP30 root 11/11 extends it down to
4.19; the CP30 local mesh at [4.199,4.201] has error at most $10^{-9}$.
A final two-root repair uses CP31 (11/11) and CP34 (22/133),
whose independently checked finite complement sets are disjoint,
to extend the mesh to 4.1699999. Thus the full verified result is distance at most $10^{-8}$ in
**[4.1699999,4.52]**, and any open gap wholly contained there has width
at most $2\cdot10^{-8}$. See the sibling extension READMEs.

This is not a proof that any new nontrivial interval is contained, and
does not affect the existing left endpoint 4.311899782449943136, the
figure or the interval ledger.

A single symmetric marked root `1112/1112` does not suffice:
its finite outer hull sweep in [4.25934056906839,4.26792456517974]
leaves 78 holes at the finer error of $10^{-9}$, recorded as exact dyadic bounds in
[cp26-root7-gaps-9.tsv](cp26-root7-gaps-9.tsv). The coarser $10^{-8}$ control had 33 holes.
The **middle half** of each of these open intervals is excluded from
the entire sum of the two legal tails at that fixed root by a
separate traversal; the largest of the outer-hull
holes is about $8.526\cdot10^{-7}$.
This excludes only that marked-root model, not L nor M.
Every one of the 78 missing windows can be covered to $10^{-9}$
by alternative root pairs. Furthermore, each independently
excluded inner subgap contains a point of $L_3\cap M_3$
from another guarded root. These are 78 separate witnesses,
not a statement that there are no smaller spectral gaps inside.

## Proof mechanism and trust boundary

Let $F_d(x)=1/(d+x)$. For each allowed finite prefix $w$, use
its exact continuant matrix to evaluate the two (outer rational
enclosures of the) remaining tail extrema. The ordinary-state
language is the fixed forbidden-word shift; no two-choice
restrictions are used by the net search. The chart provides only
the finite automaton and outer endpoints, not a closure mask.
Every live ordinary state has an infinite continuation.

For a marked pair $u/v$, exhaustively split the arm with the
larger physical width. Each child pair is contained in its
parent pair. The rational grid is $2^{-60}$; the tail endpoint
boxes use $2^{-40}$. Each selected leaf pair has an outward height
enclosure $I=[a,b]$ with $b-a\le10^{-9}$. Every $t\in I$
is within $10^{-9}$ of **some actual** height in that cylinder
pair, because both legal tails exist and every actual height
lies in $I$. No assertion that $t$ itself is realized follows.
For each root, the two existing finite guard verifiers certify
every noncentral position at a cap strictly below the target
range minus the error tolerance. In addition, the finite guard
verifier checks legal suffix padding and reversal closure. Thus
the actual height supplied by the selected small cylinder pair
is above its cap. The standard marked-root concatenation
argument in [the width-table proof](../2026-12-20-width/README.md)
applies to every such realized height: the all-position bound
gives Markov membership, and growing marked windows with legal
fixed padding give the same Lagrange value. This argument
does **not** use a closed covering table.

The independent replay reconstructs the raw forbidden-prefix
automaton, prunes non-live states, checks equivalence with every
reachable ordinary chart state, independently encloses greedy
extrema, recomputes the leaf endpoints by backward nested
integer continued fractions and exact long division, sorts
and checks coverage of the target. It checks the complement
of the symmetric-root trace as an exact union. A separate
exclusion traversal, with independently evaluated hulls and
a different splitting/tie/order rule, rejects every possible
pair on the middle halves of all 33 (or 78 at the finer tolerance) open intervals. The
alternative root manifests pass both guard implementations and
exact net replay. The witness window plus its epsilon margin
lies **strictly inside** the independently excluded inner
subgap, which shows that the subgap is not devoid of spectral
points.

All large traces are deterministically regenerated rather than
committed. The SHA-256 digests are fixed in the receipts;
the proof is the rechecked arithmetic and coverage, not a hash
or the correctness of a numerical searcher. No Lean result is
claimed.

## Reproduction

From the repository root with Python 3.10+, C++20 compiler and Node.js:

```sh
python3 -B research/2026-12-22-cp26-net/replay.py
# Finer result, larger traces and longer runtime:
python3 -B research/2026-12-22-cp26-net/replay.py --fine
# Independent extension: 16 entries plus 28 repair windows
python3 -B research/2026-12-22-cp26-net/replay_extension.py
python3 -B research/2026-12-22-cp26-net/replay_kf.py
python3 -B research/2026-12-22-cp26-net/replay_cp30.py
python3 -B research/2026-12-22-cp26-net/replay_cp31_cp34.py
```

The script regenerates the 31-state Chart including unused
two-choice states, verifies the chart hash, regenerates and
independently replays all 10 chain entries (one trace with 33
remaining holes, or 78 with --fine), independently excludes the inner subgaps,
then tests all 33 guarded repair nets and all 33 tighter witness
windows (78 each with --fine). Temporary traces are removed after each replay.
The choice of the original roots was exploratory, from a coarse
candidate table for CP26; no point or box mask from that search
enters the replay.

The remaining problem is infinite closure. These new roots
illustrate why treating a single symmetric root's genuine sum
gaps as gaps in the whole spectrum loses information.
