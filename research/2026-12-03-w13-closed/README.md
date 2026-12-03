# Left extension in both ternary spectra

The exact rational interval **[4.373637185009, 4.373676789]** is contained in
$L_3\cap M_3$, where the subscript restricts the continued-fraction digits
to $1,2,3$. Its upper end strictly exceeds the earlier verified reach
\((3605320-13996\sqrt{10})/814203\).
It therefore extends the verified interval containing 4.52 to the left by
about \(3.9603\times10^{-5}\); the exact right endpoint is unchanged.
The new lower bound is a verified extent, not the left endpoint of the
connected component. This is a computer-assisted proof, not a Lean theorem.

## Fixed certificate

Keep the six bans, 32 consecutive atomic bands per ratio bin and all
normalizing coordinates of the [November 29 certificate](../2026-11-29-evening-palindrome/README.md).
On each outward tail also forbid the palindrome `2121311131212`. Instead
of uniformly erasing every move that might create it, split each old
state according to the longest suffix that is a proper prefix of this
new word. This gives 80 single-tail states from 60. The old chart
anchors remain conservative interval endpoints; they are not assumed
to be admissible infinite tails of the narrower language.
Independent checks audit all numerical bounds on the base charts,
separately enumerate the product language and check every retained
edge. An edge in the product is an old numerical move with exactly
the same estimates, restricted to the checked suffix transition.

The bitmap adopts **6,787,597** rows in these product charts. The
independent integer kernel checks every adopted row against the same
fixed bitmap on the child side; it neither trims the mask nor uses
the search cache. The certificate includes five exact, overlapping
root bands. The BigInt root check verifies the suffix states, shapes,
ratio ranges, consecutive adopted atoms and their physical bounds for
concrete prefixes extending the outward arms `111321 / 121331`
around a marked 3. Its intervals cover the entire claimed range.

For a target in the root band, choose a child from the certified cover
and iterate. These are actual nested continued-fraction cylinders.
At least one nonempty digit block is appended at each step, so at
least one continuant tends to infinity. The ratio at the anchors stays
in a fixed compact subinterval of the positive reals. The denominator
of an anchored derivative at a word is a continuant times
$1+r a$, with $0\le r\le1$ and the anchor (a\) bounded; thus the
other continuant also tends to infinity. Both cylinders shrink to the
two legal tails, whose marked height is the chosen target. This is the
same infinite-descent argument as before, now in the finer suffix
language. The source of the bitmap plays no role in this argument.

## All-position bound and Lagrange realization

The independent rational guard uses radius 15. It checks both arms
near the marked position with the fixed root, without assuming that a
ban crossing that position is avoided. Farther away a radius-15
window lies within a single legal arm. In the bulk check the possible
outward tails of any surviving finite prefix are bounded by its
alternating-order, legal extremal continuation: the next digit
cylinders are strictly ordered, and the extremal recursion checks
legality and keeps the final tail in the invariant rational interval.
The checks give a bound of **4.373637185009** for every noncentral
height. Positions carrying 1 or 2 are bounded directly. The
realized marked height is therefore the two-sided Markov maximum.

For $L_3$, join successively longer truncations of the same centered
word with suffix-dependent padding (empty or `1`) and thirteen
`2`s. The replay checks every ordered pair of avoidance suffixes
(1,444 pairs), reversing the pad on the second side. For truncations
longer than the longest ban, every occurrence of a forbidden word must cross
one of the original marks. At bounded distance from
a mark, the local continued fractions tend to those of the realized
word. At diverging distance, every fixed-radius local limit is legal
background, including across a padded join. Uniform shrinking of
continued-fraction cylinders gives the claimed Perron limsup, attained
along the marks. The old exact overlap is checked by rational
squaring against `sqrt(10)`.

## Replay

From the repository root, with Python 3 and NumPy, Node.js, and a
C++17 compiler:

```sh
bash research/2026-12-03-w13-closed/verify.sh
```

`AUDIT_JOBS` controls parallel shard count (default 4). Set
`AUDIT_WORKDIR` to retain logs and extracted inputs. The optional
`--local-only` checks the base and product semantics, entry, guards,
padding and overlap, **not** the 6,787,597-row closure. The full replay
regenerates the graph without the old bitmap, validates the new
archived bitmap hash, and audits all rows. It does not need the
exploratory draft's search state or a token to another repository.
See [verification.json](verification.json) for recorded full-run
counts and input hashes, and the [method ledger](../../docs/method-changes.md)
for the changes relative to the original proof.
