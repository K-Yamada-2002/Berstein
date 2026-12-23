# A guarded net down to 4.1, completed by direct marked witnesses

2026-12-23 JST. Main at discovery: `bf34db7ee7ca3d090256984c4760219d291be32a`.
This extends the [December 22 net](../2026-12-22-cp26-net/README.md), whose
exact replays establish proximity on [4.1699999,4.52].

## Result (not an interval inclusion)

For every real $t\in[4.1,4.1699999]$,
$$
    \operatorname{dist}(t,L_3\cap M_3)\le 10^{-8}.
$$

Combining this with the December 22 net gives the same bound throughout
**[4.1,4.52]**, the entire target of Berstein's conjecture. Since both
endpoints are spectral points, any gap of either classical spectrum
inside the target has length at most $2\cdot10^{-8}$. This is an exact
proximity result, not the absence of gaps, not a new interval, and not
a proof of Berstein's conjecture. It does not alter the interval registry,
the figures, or the pinned upstream.

## Finite certificate and independent check

The fixed [certificate](certificate.json) uses 14 marked configurations
in 10 reflection-symmetric forbidden languages. In total, **31,860,864**
finite cylinder-pair leaves were reconstructed and checked by the
original independent raw-language verifier
[net_replay.cpp](../2026-12-22-cp26-net/net_replay.cpp). Each leaf is
a closed outward dyadic hull of height diameter at most $10^{-8}$.
Both arms have an actual infinite continuation in the checked language,
and every point in the hull is at distance at most that diameter from
the height of any such pair. The two independent finite guard
implementations verify each root's noncentral heights below the lower
target boundary minus $10^{-8}$, so any leaf meeting that target has
an actual marked height strictly above every rival. The guard also
checks padding to the all-2 separator; thus the marked height belongs
to both $L_3$ and $M_3$, as in the earlier net proof.

Rather than repeat the broad net search for each alternate root,
[target_net.cpp](target_net.cpp) restricts discovery to the still
uncovered parts. The full complement within the root's specified
window is reconstructed from all accepted leaves, including parts
not explored. Its exact union is checked independently by the original
verifier, which never reads the target set or trusts any search
pruning. The first five broad roots leave 3,930 complement components.
Nine targeted replays reduce these to two closed windows:
the lowest [4.1,4.10005] (outward dyadic rounding) and one of width
less than $7\cdot10^{-11}$ near 4.1618109241.

The last windows are not accepted as intervals. Instead we construct
**3,339 strict marked witnesses with both exteriors all 2**.
For words $u,v$ read outward, take
$$
 h(u,v)=3+[0;u,\overline2]+[0;v,\overline2].
$$
All noncentral 3's are in the finite tape $u^{rev}3v$; the rest of
the positions have digit 1 or 2 and hence Perron height at most 3.6.
The search [witnesses.py](witnesses.py) explores centered prefixes,
pruning by rational outer height boxes and visible rival lower bounds.
The proof does not rely on its pruning or completeness. A separate
[continuant-matrix verifier](audit_witnesses.py), using integer
square-root bounds on $\sqrt2-1$ and exact Fraction arithmetic,
checks the center's bound $[a,b]$ and that all other 3's have
strict upper bound below $a$. It follows that the complete
two-sided tape has Markov value $h$. Concatenate copies of its
finite central tape with successively longer all-2 separators to
form a one-sided infinite continued fraction. At every 3 in the
$j$-th copy, each fixed finite window eventually agrees with
the corresponding window of the two-sided tape. There are finitely
many 3-positions per copy, so their heights converge uniformly within
each copy to those finitely many heights. The marked heights converge
to $h$; all other 3-heights limit to smaller values and the
later digits 1 and 2 have the uniform bound 3.6, since the finite backward tail enters [1/4,4/5] after two digits. Its Lagrange value is $h$.
Consequently $[b-10^{-8},a+10^{-8}]$ is covered in proximity by
each verified witness. The exact union of these witness intervals
covers both remaining windows.

All net traces are rebuilt, their retained SHA-256 checked, and
the raw-language checker independently recomputes the leaf bounds
and closed complement. The final sweep consumes only the checked
complements and witness arms. The two independent guard replays
and original net checker passed during the discovery runs; the
composition-only replay subsequently verified the coverage and
each strict marked witness separately. A [second independent audit](independent/README.md) uses a different dyadic square-root bracket, backward reciprocal iteration, and a rational event sweep; all 3,339 witnesses and the combined target passed.

## Reproduction

Run after the December 22 net sources are present in the same
checkout.

```sh
python3 -B research/2026-12-23-multi-root-net/reproduce.py
# Check the composition and all strict witness arms again without
# regenerating the already-replayed 31.86 million cylinder leaves:
python3 -B research/2026-12-23-multi-root-net/reproduce.py --composition-only
```

Python 3.10+, Node.js, C++20 compiler. Large intermediate trace files
are regenerated and removed sequentially; the fixed inputs are the
14 JSON entries and the witness arms. No floating-point comparisons
are used in the actual replay or composition. The exploratory
language and root selection was guided by short forbidden words,
with the first 5 broad roots selected from the coarse search and
later roots chosen by uncovered measure. No conclusion about
infinite closed coverings follows from these finite proximity nets.
