# Short-ban Hall splitting: a finite obstruction, not a spectral gap

At the 4.2 candidate the exact marked chart and all-position bound can
both work with just two length-three bans. A full closed successor
cover is harder. This tests a different possible shortcut: make the
language sparser by deleting allowed edges, then attempt a stationary
one-digit binary Hall presentation in every remaining state.

Each state keeps the hulls of its selected child cylinders. Try either
binary split if it has three children (one split if it has two);
recursively split the residual group of two before going inside a
child cylinder. At each cut the left and right remaining bridge
lengths must both be at least the open gap. States with one child
add no cut. We take the best split tree separately at every state.

For a parent prefix with shape `r=c/d ∈ [0,1]`, ratios of physical
widths follow from its fractional-linear action. For three ordered
adjacent endpoints a < b < c, the ratio of the left bridge and the
gap is multiplied by `(1+r c)/(1+r a)`. For b < c < d, the right
bridge ratio is multiplied by `(1+r b)/(1+r d)`. Thus test an upper
bound allowing the *most favorable* shape for the left, while the
right can never improve. Exact directed enclosures of the true hull
endpoints feed all comparisons.

| Starting bans | Branching strongly connected subgraphs | Upper bound on best presentation score (rounded up) |
|---|---:|---:|
| 131,313 | 835 | 0.633975 |
| 131,323 | 964 | 0.633975 |
| 131,313,212 | 2,193 | 0.382794 |
| 313 | 54 | 0.782624 |
| 131 | 54 | 0.633975 |
| 323 | 54 | 0.822021 |
| 313,323 | 117 | 0.782624 |

### One-digit presentation test

Every selected directed edge mask is enumerated and each distinct
branching strongly connected restriction is tested. The second
implementation verifies the counts independently, then verifies that
every graph has some state where every tested binary split tree fails
at least one necessary comparison for this certificate. This rules out
obtaining a sufficient product of thickness lower bounds >1 *by this
one-digit recipe on these pairs of restricted systems*. It does not
upper-bound the true thickness, rule out multilevel cuts, or say that
there is no interval around 4.2. The existing depth-four closure test
uses a different form of cover and is not implicated by this result.

### Stronger: actual thickness in the same stationary graphs

For all 4,271 graphs we also found an honest **pair of gaps** in one
state, of depths at most six. Call the smaller gap G, the larger gap H,
and the distance between them d. For every possible prefix shape we
checked that the same gap remains larger and that d < |G|. In any
gap presentation, whichever gap is removed second has bridge length
at most d on the side facing the first gap. Its denominator is at
least |G|. Hence the actual thickness is <1, irrespective of the
presentation. This proves a genuine obstruction to obtaining the
Newhouse condition from two systems in this particular stationary
family, even by changing the presentation.

For a fixed finite path the cylinder gap is between adjacent licensed
digits; disjoint digit cylinders ensure other paths cannot fill it.
Strong connectivity makes the witness state's gaps occur inside a
cylinder of every root. The rational Möbius estimates handle arbitrary
prefixes, including those that reverse the order. The BigInt checker
rebuilds the admissible edge lists and the actual endpoint enclosures,
checks gap adjacency and both inequalities, and checks that the SCC
witnesses are distinct and exhaustive. This still neither rules out
memory beyond the tested starting automata nor rules out any interior
point or a different covering method.

## Reproduce

    python3 hall-state-exhaust.py 131,313 131,323 131,313,212 313 131 323 313,323 > mine.jsonl
    node hall-state-independent.mjs mine.jsonl

The Python output includes exact rational upper bounds and the edge lists
achieving the maximal scores. Node uses a different directed scale and
recomputes graph and SCC counts by independent reachability searches.

To regenerate the full pair certificates and independently check them:

    mkdir -p mid-root-matrix
    python3 hall-bridge-deep.py 131,313 131,323 131,313,212 313 131 323 313,323
    (cd mid-root-matrix && sha256sum -c ../bridge-witnesses.sha256)
    node hall-bridge-independent.mjs mid-root-matrix/bridge-witnesses-*.json
