# Y70 conditional-31 clone comparison

This freezes the same prior 2253 residual P53 atoms under Y58 and Y70.
Copy donor rows to every Y70 clone combination with identical base
geometry; test every target clone combination separately (3542 queries
instead of 2253). Both controls are repeated: only old donor rows
populated, or new bridge outer candidate donor rows populated too.
The original fixed verifier is used without instrumentation for replay.
With only old donors, Y58 accepts 492, Y70 all-clone acceptance 495
(any-clone 514). With new candidate donors, Y58 accepts 729, Y70
all-clone 729 (any-clone 730). No old acceptance is lost in any clone.
Thus this strict language expansion offers only small local benefit
on the same fixed residual dataset, and no closure is implied.

The original full old candidate mask was projected onto the union of
all old donor rows consulted by the preceding five P53/X57/Y58
comparisons and both new full-mask Y70 comparisons. This retains 56,208
old rows, of which 40,273 are nonempty. The independently replayed
projected input exactly preserves the four frozen result arrays
recorded here, not arbitrary other queries. All new donor rows are
generated anew from the same finite outer seed-mask algorithm.

    bash replay.sh /path/to/Berstein /path/to/Y58/receipts /path/to/Y70/receipts /fresh/output-dir

The two static packages supply the frozen charts; all 2x2253 plus
2x3542 exact local results and their aggregation are reproduced.
