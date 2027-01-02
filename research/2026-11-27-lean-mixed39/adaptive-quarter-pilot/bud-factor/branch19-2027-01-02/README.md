# 2 January 2027: correlated geometry and rooted histories

This is work on the conditional branch-19 proof, not a newly verified
spectral interval. The latest fully replayed Lean left endpoint remains
4.3118997824499431300111733. The ordinary row 1095431 is still open.

The following kernel-checked lemmas are independent of the large data
replay. All three files use only the standard foundational axioms
`propext`, `Classical.choice`, and `Quot.sound`.

* [HazelCommonSource19](source/HazelCommonSource19.lean): compare two
  coordinates in a common source cylinder using the exact width
  formula (and the already certified Bernstein enclosure). Couple the
  weights of two normalized knots into three signed same-source
  differences rather than bounding four endpoints independently.
* [HazelCommonAxis19](source/HazelCommonAxis19.lean): specialize that
  comparison to the actual certified quadratic Hazel chart and legal
  descendant words, including reflected normalized knots.
* [HazelSeedDecode19](source/HazelSeedDecode19.lean): a finite prefix
  over digits 1,2,3 and its terminal entrance seed (8/13 or 10/13) are
  uniquely determined by the exact shape. The seed exclusion is an
  unbounded inductive proof over the finite word, not a search to a
  fixed depth.

The actual remaining ordinary leaf is not closed merely by improving
the adjacent-band comparison. Further selected-safety replay is
ongoing; separate numerical experiments are not Lean acceptance
receipts.
