# Exhaustion with short conflicts

Fix $n$ and a ceiling $t=4.1$ or $4.09999$. Work with **all**
bilateral ternary shifts defined by forbidden words of length
at most $n$. Every such shift $X$ equals the shift obtained
by admitting just its actual length-$n$ factors. Indeed if all
length-$n$ blocks of a sequence occur in $X$, none of the
defining forbidden words can occur in the sequence. In particular
membership of a finite word in the defining list is unnecessary
for using its absence.

## Conflicts

Use $J=[.263,.792]$, invariant under the three digit maps and
containing all ternary continued fractions by convergence.
For $w=u^{\rm rev}3v$ test
$$
                   3+\min F_u(J)+\min F_v(J)>t .
$$
With this test passed, $w$ cannot occur in a shift of ceiling
at most $t$. If $|w|\le n$ forbid it outright.
For $|w|>n$ the set of length-$n$ factors of $w$ is a conflict.
Every nonempty admissible $X$ must omit at least one of them.
Otherwise use the left-infinite extension of its first length-$n$
factor in $X$, and the right-infinite extension of its last
length-$n$ factor in $X$. All length-$n$ factors now occur in $X$,
giving an impossible occurrence of $w$.

[models.py](models.py) builds a starting list by reading the
arm of larger current hull width, left in a tie, through total
length 16 including the 3. It stops on strict excess or when
the upper bound is at most $t$. For a strict excess it tries
shorter outward prefixes again, reflects the results, and drops
words containing shorter ones on the list. All retained words
are individually checked. [tree.py](tree.py) removes duplicate
and redundant conflicts. These lists need not include every
dangerous word.

## Automata and height

For the current bans, [the suffix procedure](../2026-12-28-rational-variation/polynomial.py)
tracks the longest suffix which is a proper prefix of some ban
and rejects on completing any ban. Prune states without a predecessor
or successor repeatedly. Every path of the remaining graph extends
to a bilateral path. Each legal sequence lifts by reading the
appropriate suffix at every site. Conversely a ban cannot be read
from any state, by keeping the relevant proper-prefix suffixes
throughout the attempted occurrence. Merge by stable refinement
of the three labelled target classes including the missing choice.
A finite path lifts from any representative of its first class
and hence occurs bilaterally. Compactness gives the same bilateral
language.

For a fixed edge the two paths before and after it are independent.
Use alternating smallest and largest digits from the edge outwards,
starting with the smallest, to maximize a fractional arm by
the first differing digit. Keep all vertices having the selected
digit, in particular when reading backwards. Use $J$ at depth 64
to enclose both extrema. Thus the maximum of the upper bounds
encloses the global height from above, and the maximum of the
lower bounds from below. If further conflicts are needed, take
a path with an excessive lower bound and shorten its arms by the
same test. Such a conflict has a genuine strict excess under
all exteriors. It is allowed to depend on the branch.

For the winning models [winners.py](winners.py) tests every digit,
not just 3. It verifies strong connectivity and a self-loop.
The minimal bans are the words absent from this language for which
the prefix and suffix one digit shorter both occur. Starting from
every live vertex, track the terminal sets after a word and after
its suffix missing the first digit. Stop if equal because they
remain equal under continuation. Also stop on the first empty
set. When the first set only is empty record the ban, since the
prefix reached on the previous step was nonempty. This finite
enumeration and the definition show that the reported lists
describe exactly the winning languages.

## Branching

Let $D$ be the initial set of directly forbidden words.
A branch carries two sets `cut` and `keep` of length-$n$ words.
In every shift represented by that branch the first are absent,
the second are present. The upper shift of the branch is defined
by $D$ and `cut`. There is no requirement for the upper shift
itself to satisfy the height bound.

For every still unresolved conflict remove the words in `keep`.
An empty result is impossible in a feasible branch. Select one
remaining conflict and try each possibility for the first
missing word in the prescribed order. Add it to `cut` and keep
all earlier possibilities. Only for the additional symmetric
test also group a word with its reversal in both operations.
Drop conflicts meeting the newly absent words. This covers
every possible shift obeying the assumptions.

There are three further ways to terminate a branch.

1. Its upper shift is empty or lies in one of the stated
   optimizers. The containment check uses either explicit
   exclusions or absence of the optimizer's defining bans
   in the upper language.
2. The dimension is strictly below the stated threshold by
   the upper test below. A subshift of an earlier such upper
   bound may also be discarded, including one of its reversal.
   Indeed reversal gives the same dimension by reversing
   the fixed-length words and using invariance of continuants.
   $D$ is invariant under reversal. This argument does not
   require that an individual solution be symmetric.
3. If the conflict list is exhausted but the upper shift has
   excessive height, generate a fresh conflict as above and
   continue branching. The graph contains its witness, so
   the conflict contains no member of `cut`. An inconclusive
   numerical test cannot close a branch. If none of the
   tests suffice the verifier stops on an assertion.

Every child adds a new absent word. The [record](results.json)
counts nodes, successful small-dimension tests by degree, their
reuse, containment checks and further conflicts. A node which
immediately branches need not be classified by another counter.
The digest uses the actual small-model certificates, in visit
order, and any further conflict strings.

## Dimension tests and uniqueness

For a deterministic outgoing digit graph with live states,
use the [transfer proof](../2026-12-29-edges/pressure.md)
and [integer polynomial inequalities](../2026-12-28-rational-variation/bounds.md).
One can count all paths, since each emitted word has at most
one lift per initial vertex. In the upper tests the graph need
not be irreducible. A positive vector satisfying the strict
super-eigenfunction inequality gives exponential decay of
the word sums at that exponent by comparison with constants,
hence a strictly smaller dimension by the pressure slope.
At the winning graphs also use a lower test, giving strict
exponential increase in the opposite direction. The integers
in the two tests are generated by shifted iteration. Every
coefficient and analytic tail entering the sign proof is bounded
separately. The cache of Taylor columns stores exact rational
data for fixed exponent, digit and degree.

For pruning use degree 11 with 55 iterations, then at a leaf
if needed degree 16 with 115 iterations. Only a successful
strict upper sign test allows that deletion. For an optimizer
use degree 30 and 190 iterations at the two endpoints of the
dimension bracket. The tests for the chosen models and the
exhaustions are separate. In particular the winner's certified
lower bound is above the comparison threshold.

All winning languages come from strongly connected graphs,
so every proper subshift has strictly smaller dimension by
[the missing-word argument](../2026-12-28-components/support.md).
Indeed fix a finite graph path spelling a missing word, and
choose a common long length in which any two vertices can
be joined through this path, using the self-loop. Conditioning
on the rest of a long weighted path leaves at least a fixed
positive chance for this joining choice on each such block,
by bounded continuant distortion. Avoidance costs an exponential
factor. The winner and its reversal always have equal dimension,
and different minimal bans detect different languages. These
facts give precisely the claimed multiplicities.

## Separate checks of the optimizers

[direct.py](direct.py) builds all $3^n$ candidate words and
retains as edges the words avoiding the specified bans.
It prunes those lacking bilateral extensions. Rebuilding from
the minimal list yields the same edges, and reversal is checked
on this actual set. Use prefix and suffix of length $n-1$ as
vertices and the final digit as the edge label. Reachability in
both directions verifies strong connectivity.

For each vertex enclose the minimum in $[a,c]$ and maximum
in $[d,b]$, initially both $[0,1]$. Given transitions $k$ to
vertices $j$, the new four entries are
$$
 \min F_k(b_j),\qquad \max F_k(a_j),\qquad
 \min F_k(d_j),\qquad \max F_k(c_j)
$$
in the stored order $a,b,c,d$. Round the first and last down
and the other two up on the $10^{-30}$ lattice. These enclosures
follow from monotonicity and need no identification of maximizing
paths. Use 69 iterations on both the forward and reversed edge
graphs. For every edge add the digit and the two maximum
intervals. The resulting largest lower and largest upper
endpoints give the same floor after scaling by $10^{18}$ as
the suffix calculation.

For the optimizer pressure brackets the second check keeps the
original trial vector on the compressed graph and computes a
fresh sign test by [the differential recurrence](../2026-12-28-rational-variation/residual.py),
expanding through degree 77. The graph exhaustions use the first
pressure test only.
