# Deterministic outer approximation

Let the trimmed graph be deterministic in its outgoing digits
and present $Y\supseteq X$. We use the [same cuts](probes.md)
and the same upper bound $c_0 L N/4$ on the number of vertices.

## A set of vertices reading every protected word

From the whole vertex set take the image by any finite
concatenation of protected words, including the empty one.
Every such image is nonempty since these strings are in $X$.
Choose an image of minimum cardinality $m$, and take the union
$S$ of all images of that size. Applying any protected word to
one of those sets gives an image of size at least $m$, hence
exactly $m$ by determinism. In particular from **each** vertex
of $S$ every protected word is readable and ends in $S$.

## High words returning to this set

Fix $v\in S$. Consider the vertex after every designated cut on
the original words read from $v$. For alternatives the vertex
there is unchanged. A splice at any collision between cuts
gives a path from $v$ ending in $S$, since its final part
comes from a protected word readable from $v$.

* If a collision involves different groups, take a single
  high word specified by the probe construction. Give it
  effective weight equal to its actual weight divided by $L^2$.
  The result is $\gg h$ because of the power saving.
* Otherwise each attained vertex corresponds to only one group.
  At that vertex set aside the **largest** index. Every other
  index $i$ there can use that larger index $j$ to produce
  $L_j R_i$ with its forced high site. This counts at least
  $3c_0 LN/4$ available cuts. With at most $L$ per index there
  are $\gg N$ distinct choices of $i$. Keep one per $i$.
  These words are distinguishable by the high center and
  decoded right flank. With their actual weights their sum
  is $\gg Nr^{2s}=h$.

Do this separately at each vertex. Every listed word has length
at most $C_1 L$, and at least one high site under all exteriors.

## Counting labels

Use the protected pieces from the
[outer insertion argument](../2026-12-29-loss/switch.md#insertion-without-a-factor-growing-with-n),
of lengths from a large constant times $L$ through $K/h$, in
disjoint length ranges, total weight $\gg K/h$. Starting at
one vertex of $S$, alternate a protected piece and one of the
high words available at the resulting vertex, $j$ times.
The sum of products of weights, with the effective weights at
high insertions, is at least $(c_2K)^j$.

For a fixed resulting digit string pad both sides by twos.
The first high position must lie in the first inserted high
word, since a protected piece is safe for all exteriors. For
the second type above the high position gives the exact
boundaries of that inserted word by the two scale stops.
For the first type at most $(C_1 L+1)^2$ endpoint pairs need
be tried. For either choice, knowing the boundaries fixes the
preceding piece and its path by determinism, and the high word
and path are then determined as well. Continue from its end,
using the next high position **after** that end. In particular
if an altered insertion has additional high sites inside, no
uniqueness of its high center is required.

Thus the sum over all parsings of the multipliers $L^{-2}$
for each first-type insertion is at most $C_3^j$, by induction
at each parsing branch. The weight of a concatenation is at
least $4^{-2sj}$ times the product of actual piece weights.
Distinct labels of lengths at most $2Kj/h$ therefore have total
weight at least $(4^{-2s}c_2 K/C_3)^j$. All are in the
language of $Y$ by trimming. Choose $K$ fixed to make the base
greater than 2. Letting $j\to\infty$ gives
$P_Y(s)\ge h\log 2/(2K)$ by the pressure limit. The pressure
slope bound yields $d(Y)-s\gg h$.
