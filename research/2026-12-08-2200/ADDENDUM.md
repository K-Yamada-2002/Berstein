# A gap of one entrance is filled by other entrances, even for the same language

For the fixed binary-tails entrance
`121221122122112 / 3 / 21221221122122`, the entire closed rational
test interval [4.0999999998581, 4.099999999907639] is excluded
from the central sum. This lies inside the depth-six physical
proposal of the companion note. This stronger statement is
independent of the finder and of the numerical rules of the
C++ checker: a 123-node outer tree using the literal [0,1]
residual enclosure puts every allowed continuation below or
above the entire test interval, with strict separation on both
sides. The knots and dyadic charts are irrelevant to this tree.

In the **same binary-tail language** and with the same marked
digit 3, switch the concrete prefixes to
`12122112212211112222 / 3 / 2122122112212112222`. With free
binary continuation on both sides, the resulting compact sum
has Hausdorff dimension 1 and fits inside the excluded box.
Its exact outer hull is in `inside-binary-hole-audit.jsonl`
(rank 22), approximately [4.099999999875624, 4.099999999877700].
The independent checker verifies the two prefixes, exact hull,
root-specific all-position guard and strict binary return weight.
This sum belongs to both L and M: its only 3 is marked, and
periodic approximants can be joined arbitrarily far into the binary
tails. There are also independently checked dimension-1 L∩M
subsets within the box for 13 other previously screened root
profiles. So the missing box is not a classical gap; it is
not even an omitted box for the full binary-tail construction
with different physical entrances. No claim that the union
covers the entire box is made.

Replay `bash run-hole.sh NEW_WORK_DIRECTORY`. The receipt contains
every exact rational bound used to claim a physical subset of the
small window. There is no Lean or Lebesgue-measure claim.

## Independent compact explanation of the numerical rejection

The original 295 requests had the independent stock replay in the
companion report. An optional deletion-minimizer uses the stock
cell checker to restore potentially unnecessary predecessor rows
and keeps only those it could not restore in its chosen search.
It cut those 295 requests to **12**, including the same three
original demanded atoms; an entirely fresh stock replay from the
same seed verified all 12 removals in order. This is a small
rejection trace, not a claim that 12 is optimal or that every
possible re-masking/search is monotone. The actual binary hole
above has a logically independent outer proof, and is the reason
the physical interval cannot hold on that entrance. On the same
physical interval, the separate 64-atom and narrower
ratio-pitch choices also rejected demanded atoms in independently
replayed traces (563 and 326 requests respectively). Finer
numeric bins cannot make the actual omitted box disappear
without changing the set being represented.

The optional loss cone is conservative: for a requested row,
consider all earlier removals in child cells reached by any
eligible move at that ratio bin. After filtering, the original
stock test still decides whether each retained removal is valid;
it is not an alternative mathematical verifier.

## Rebuilding the finder’s reverse index

A width-of-integer change (16-bit move IDs to 32-bit) was used
only in the short depth-six finder, never in stock. On a separate
late checkpoint, a reverse-index compactor discarded obsolete
parent links and rebuilt from the current witness dictionary.
The two matched 15,000-cell runs had byte-identical checkpoints
and output masks despite nine compactions. Sorting and unique-ing
the candidate parent IDs before requeue makes the daily run
independent of rebuild iteration order. This is evidence of
matching finder behavior on that run, not a certification of
the found mask or a measured reduction in peak RAM: peak RSS
was about 462 MiB versus 480 MiB in
that short test (473,048 and 491,260 KiB), and the threshold
was deliberately small to exercise the path. Use a larger
stale-link budget for a memory stress test.

## A guard-first short-word screen on the left frontier

From the two exact maximizing B18 noncentral rays, take the
intersection of their length-3-to-7 factor lists, including
both orientations. A new word absent from one of those
bi-infinite maximizing configurations cannot remove that
configuration by itself (factor presence is only a prefilter:
a word can occur across the protected mark). After excluding
already redundant choices, this gave 94 trial words. Try each
as an addition or in place of the 18-letter ban, and strip
redundant longer bans in the resulting language. Incompatible
fixed arms are rejected before making any claimed interval.

The independently rebuilt exact guard for the surviving root
`11133 / 12132` is below 4.372922904014 with just
`1313,312,3131` forbidden, and below 4.373327016775 with
`1313,21312,3121,3131`. The even simpler pair `131,3121213`
puts the guard below 4.216370213558 for the same fixed root.
These are noncentral guard values, not statements of how far
the fixed entry itself can reach. For example, the `312`
variant failed a depth-four successor closure attempt despite
its strict guard and accepted initial physical chart; the
independent stock replay confirmed its demanded atom loss
after the recorded 291 steps. There is no inferred spectral
gap from that rejection. This separates improvement in the
analytic guard from improvement in the successor certificate.
