# A period-12 bound and a two-entry interval certificate

**Update after reviewing [#67](https://github.com/K-Yamada-2002/Berstein/pull/67).**
The [sharp selective bound](selective.md) gives the lower reach
$4.35070679416390582834\ldots$. The two-entry proof below independently
reaches the intervening interval with a shorter pair of bans and fewer
stored rows. The [work near 4.2](near/README.md) is separate.

**Computer-assisted theorem, 2026-12-12.** For continued fractions on the
digits 1, 2 and 3,

$$
 [b,4.35712]\subseteq L_3\cap M_3,\qquad
 b=\frac{\sqrt{5184725}}{523},\qquad
 4.353726810040394175 < b < 4.353726810040394176 .
$$

This also gives the classical inclusion. Since $4.35712>6\sqrt{646}/35$,
it moves the [preceding reach](../2026-12-12-adaptive-bins/README.md)
left by about $0.003392627836$. The right end of the combined chain in
the Berstein range is still 4.52, using the upstream record at the top.
The actual component endpoint and Berstein's conjecture remain open.

The entire interval above lies in the union recorded by #67, so we
omit a duplicate row from the registry. The gap estimates near 4.2
also stay outside the figure.

## Reproduction

From the root, with Python 3.10+, Node.js and a C++17 compiler supporting
128-bit integers, run

```sh
python3 -B research/2026-12-12-period12/verify.py
```

[Recorded output](verification.json) · [Root entries](chain.json) ·
[Discovery log and source revisions](experiments.md).
The proof uses a fixed bitmap and the infinite argument below. No
search heuristic or assumption about nearby untested parameters enters
the verification. There is no Lean formalization of this extension.

## Removing the previous maximizing word

Mark a 3, and read the two arms separately from the mark outwards.
The previous maximizing period `1213111113` contains `3121311` across
the join. Forbid this word and its reversal in addition to the seven
previous bans. The resulting list is

```text
1313  3131  21312  31113121  12131113  21113121  12131112
1131213  3121311
```

We impose no constraint on words containing the mark. The shorter list
would permit a secondary maximum above the new lower endpoint. The
longer list changes the suffix states, so both closure and the physical
entrance have to be checked again.

## Closure and entry

We use the [same chart, endpoint inequalities and bin subdivision](../2026-12-12-adaptive-bins/README.md#the-closed-family).
For a prefix $w$ write $F_w$ for the composition of $t\mapsto 1/(d+t)$
in reading order. At the legally attainable tail $a$ minimizing $F_w$,
take $|F_w'(a)|$ as the scale. Translate by that minimum. The ratio of
the right scale to the left scale is $\lambda$ and each atom is a
closed 1/64 part of the sum of the two cylinder hulls. This description
uses the moving endpoints for each actual parameter.

[verify.py](verify.py) regenerates the V1 graph and checks the SHA-256
hashes of both graph and decompressed mask. The unfolded audit checks
the 68 side states, including parity, two-digit memory, context,
extremal tails, shape transitions and derivative bounds. It checks the
concrete shapes for the two physical entries as well. There are 36,581
candidate extension pairs. The [fixed checker](../2026-12-12-adaptive-bins/verify.cpp)
is used unchanged. It checks child coverage over entire parameter
boxes. The ratio bins have endpoints $p^k,p^{k+1}$ with $p=509/500$
and $-155\le k<155$. Swapping arms realizes $k\mapsto-1-k$, so the
negative bins suffice. If needed, a row is checked over four closed
logarithmically equal pieces with independently chosen covers, each
using a common child band throughout the applicable child bins.

All **37,184,910 stored rows** over 4,624 geometries passed. 30,009
rows used subdivision. Eleven piece checks used a second search for
an overlap chain in the fixed table. The [BigInt entrance audit](../2026-11-29-evening-palindrome/src/audit-root-families.mjs)
runs in a temporary copy with the expected number of atoms changed
from 32 to 64. It checks the marked prefixes and projects the adopted
runs with inward rounding. Both rows below are in the stored half.

| Outward left / right | Geometry | Bin | Atoms, inclusive | Covered heights |
|---|---:|---:|---:|---|
| `11121 / 12112` | 895 | −35 | 1–57 | [4.35372681004, 4.355352643] |
| `11121 / 121111` | 884 | −22 | 4–51 | [4.355352643, 4.35712] |

The entrance starts just below $b$. Only the part at or above $b$
is used. Choose an entry containing the desired height. For each
actual pair of prefixes, choose a certified donor covering it and an
elementary atom of that run containing it. Iterate. At least one prefix
grows at every step. If one stayed bounded, its scale would stay
bounded away from zero while the other scale tended to zero by
continuant growth. This contradicts the compact ratio range. Hence both
arms grow without bound and the shrinking cylinders realize the target
at the mark. This is the descent of the [pinned proof](../../upstream/Markov_interior/old/PROOF.md).

## Sharp noncentral bound

[sharp.py](sharp.py) uses exact fractions and the invariant ternary
tail enclosure $[1/4,4/5]$. At a 1 or 2 the height is at most 3.6.
At a 3, prune if 3 plus the two upper cylinder endpoints has square
strictly below $b^2$. For the 48 marked cases (two roots and
$1\le |j|\le12$) this exhausts the tree, using fixed digits and
separate legality on either side of the mark.

Farther away the radius-12 window is entirely in one arm. The
unmarked search leaves only $(U,V)$ and $(V,U)$ with

```text
U = 111113121213
V = 121213111113
```

Once a whole period matches, at each of the twelve phases the indicated
next digit is best in alternating continued-fraction order among legal
extensions. This check on one preceding period suffices because the
longest ban has length eight and the period length is even. The digit
cylinders are strictly separated, so any first difference while still
in the arm strictly decreases that tail. The language is reversal
invariant. In the inward direction, the reversed fixed root arm occurs
before reaching the mark. None of these reversed arms occurs in either
doubled period. This forces a first difference before crossing the mark.
For a two-sided word with no exceptional mark one can compare forever.

The two purely periodic fractions are the positive roots of

$$
 523x^2+1627x-1213=0,\qquad 523y^2+1511y-1387=0 .
$$

The common discriminant is $5184725$ and $3+x+y=b$. Repeating $V$
in both directions and centering at its last 3 realizes this height
legally. Thus $b$ is sharp for this background language. The
[two radius-28 finite window audits](../2026-12-04-finite-guard/README.md)
also check the weaker bound 4.353726810041 independently at both
roots. The periodic comparison is needed at the bottom of the interval.

## From a maximum to a limsup

The marked height is now a Markov maximum. For the Lagrange assertion,
use successively longer central blocks. At each outward cut append
a pad determined by the longest suffix that is a proper prefix of a
ban. The suffix `312131` cannot occur at such a cut in an infinite
legal arm. Appending 1, 2 or 3 would respectively create `3121311`,
`21312` or `1313`. The verifier checks that this is the entire
difference between the proper prefixes and live contexts. It omits
just this suffix from the padding loop of a temporary copy of the
finite guard. The window tests themselves are unchanged.

The [live-state pad generator](../2026-11-29-evening-palindrome/src/pad-live-ternary.py)
and the guard agree on all 35 states. The pad is a single 1 for
`12131`, `1213111` and `2131`, and empty otherwise. Use eight 2s
between the padded right cut and the next reversed padded left cut.
All $35^2$ joins pass. The suffix contains all relevant history and
eight 2s separate the ends, so no unmarked ban is introduced.

Heights at the marks converge to the chosen height. Any subsequence
staying a bounded distance from marks has a further subsequence
converging locally to a shift of the original marked word. A subsequence
escaping all marks has only legal unmarked limits. Cylinder contraction
and the bounds above give the same upper bound for the limsup in
both cases, including the vanishing truncation error from the finite
past. This proves both inclusions, including equality at $b$.
