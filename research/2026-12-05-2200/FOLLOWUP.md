# Follow-up controls from the same numerical slot

The sharp R7 result is recorded separately in [PR #50](https://github.com/K-Yamada-2002/Berstein/pull/50). Nothing in the controls below is an additional interval certificate. They separate limitations of some numerical charts from limitations of the actual sets.

## A physical entrance can be valid when the uniform parent row is not

For the only-131 language at the fixed root **11121 / 11112** on [4.24589, 4.24591], the deliberately compact 8-state chart admits one initial physical atom (g42, bin +1, type 13). The exact independent stock checker accepts that atom with the permissive child mask, but rejects it with either of the two frozen masks after 12 necessary ratio-slice rounds. The one-slice control leaves 337,488 rows; the three-slice control leaves 273,264. Both still contain the requested root bit, so passing these necessary tests does not provide a positive certificate. The extra failure near the low end of the ratio bin disappears in a separate Fraction outer test using the actual physical root's much narrower ratio range.

The more discriminating test **does not** assume that a uniform rule on the parent cell holds. It evaluates every proposed child in the exact physical prefix coordinates and checks actual child ratio enclosures against the frozen atlas. After one sufficient-pruning round removed the ordinary root, a single actual continuation still covers the entire target using the prefixes **111212 / 11112**, g2, bin +67, and the two contiguous child types 4 and 5. This assertion means that the target is a strict inner union of available child bands, not that those children close recursively. An independent fixed-entry replay checks both child-atom bits, their true shape and ratio, and their exact physical interval. Clearing an indicated bit rejects the emitted witness.

We attempted to close the children and rerouted the entrance whenever the uniform rule eliminated its selected child atom. After eight reroutes, the surviving chart moves leave an actual-prefix outer hole of width about **1.46e-7**, inside (4.245895112460981…, 4.2458952582933716…). This is not even a gap of the original rooted language: 438 of our independently checked exact points lie strictly inside that frozen-mask hole, from exactly the **same** root. For example, outward arms **111211222113323(2)∞** and **111122112231113(2)∞** give 4.2458951854997515…. Thus collapsing the concrete children onto the coarse charts, rather than a lack of physical realizations or a noncentral competitor, breaks this route.

## The Newhouse product bound is not a substitute for the ternary table

See [THICKNESS.md](THICKNESS.md). A first-branching argument shows that the thickness of **any** Cantor subset of the full ternary continued-fraction set is at most 21931/24725. The bound remains valid after an arbitrary fixed continued-fraction prefix. Hence an argument using a product of the two ordinary Newhouse thicknesses cannot directly prove the inclusion, even if one selects smaller ternary sub-Cantor sets. This does not preclude the intervals already verified by more refined successor covers, nor does it turn the high-dimensional sums into intervals by itself.

## Transfer of the exceptional-period method

For O6 the background supremum is ((1159-43sqrt{10})/234). At 14 digits per arm the unrestricted-window tree leaves just one exceptional pair, in both a Fraction and a directed integer implementation. Its two optimizing tails are eventually periodic and neither contains the relevant fixed motif that must occur before crossing the mark, for roots **11133 / 12132**, **11133 / 12133**, and **121212 / 111311**. Their 28 near positions pass below the algebraic background value. A finite chunk of the bulk extremizer may be grafted arbitrarily far into one arm using the checked directional padding, so the upper bound is sharp as a supremum.

That transfer is **not** automatic even within the same language: root **121213 / 111311** has a legal eventual-2 counterexample at a near position, about 4.371889679436056, strictly above the bulk value. Its coarser guard at 4.372 remains valid. The two-copy crossing argument and the near-position check are separate obligations.

In the previously excluded two-root O6 band [4.372846, 4.372849], the other root **121212 / 111311** has 22,000 independently checked values with spacing upper bound **1.508e-10**. This is a finite lower net from a different root in the same language, not an interval proof.

## Exact value of the extremal tails

For the principal R7 exception (the other swaps the arms) the two greedy
tails simplify to
[
 rac{-1075+7sqrt{53295}}{739}
 quadhbox{and}quad
 rac{-1142+7sqrt{53295}}{739}.
]
Adding the central 3 cancels the rational terms. The O6 tails similarly
simplify to ((7-sqrt{10})/6) and
((92-2sqrt{10})/117). These are optimistic bulk extremizers;
they are **not** claimed as the actual rooted R7 arms at the new lower
endpoint.

For the actual released R7 root, the unchanged accepted bitmap gives
a sample of 12 successive exact physical refinements around
(14sqrt{53295}/739). The last outward prefixes are
**11133221121311232313213111** and **12132111111221121111211111212231**;
their unrestricted cylinder-height enclosure has width less than
(9.30	imes10^{-18}). This is an illustration, not an independent
proof of infinite descent. A finite search up to 8 additional digits
using cyclic and reversed copies of the extremal period did not find
an exact eventually periodic marked representation in that small menu.
It does not exclude a different periodic suffix or a longer prefix.
