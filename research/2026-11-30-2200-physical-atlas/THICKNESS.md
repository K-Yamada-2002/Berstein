# Why ordinary Newhouse product thickness does not suffice here

This is an obstruction to one proof criterion, not a spectral exclusion. It concerns the *complete continuation Cantor set after any legal prefix*, not arbitrarily redesigned sub-Cantor sets or the multi-state interval certificates.

For each of the four symmetric languages with bans empty, {313}, {131}, or {1313,21312,3131,31113}, every live automaton state reaches a state c where reading 3 is a self-loop and 2 is also legal with a live successor. The finite transition table and concrete routes are replayed in thickness-collar.mjs. Each allowed prefix has a perfect continuation set: reach c after any legal infinite prefix and choose between at least two live next digits. Adjoining another 3 after reaching c is always possible.

Write f_d(x)=1/(d+x). At state c let [A,B] be the hull of the next-digit-3 cylinder and C the minimum of the next-digit-2 cylinder. The 3–2 gap is (B,C); 3 is the extreme permitted digit. Apply this at c and then again in the 3 child, where the automaton is still in c. Before any outer continued-fraction map, the two gaps are (B,C) and f_3((B,C)). They face each other across the entire 3 sub-cylinder f_3([A,B]), and there are no other cylinder gaps of an earlier prefix between them. This placement follows because f_3 reverses order, so f_3(A) is the endpoint of the parent 3-cylinder nearest its sibling 2. The open intervals are actual gaps in the full prefix Cantor set, not holes of a truncated table.

Let F be the continued-fraction map for the prefix that reaches c. Its derivative varies by a factor at most 4 on [0,1] (write its denominator as d(1+r x), 0≤r≤1). Since |f_3'|≤1/9 there, the F-image of the inner gap is strictly smaller than the F-image of the outer gap. For any gap presentation, whichever of these two gaps is removed second has a bridge no longer than the segment between them, while its own denominator is at least the length of the smaller gap. Thus thickness is bounded by the ratio of the F∘f_3 image of [A,B] to its image of (B,C), independently of the presentation order.

The normalized shape r' of F∘f_3 is in [0,1/3] by the continuant update. Its ratio is
`(B−A)/(C−B) × (1+r'C)/(1+r'A)`.
It is increasing in r', increasing in B, and decreasing in A and C. Use exact dyadic outer enclosures of the alternating lexicographic extremal tails (the universal tail box [1/4,4/5] separates all three possible next-digit hulls). The resulting upper bounds in the four respective cases are approximately 0.845820, 0.750571, 0.787278 and 0.805051; the integer check proves each < 85/100. This applies after an arbitrary finite legal continued-fraction prefix, including unbalanced prefixes and their reflections. Translation and scaling do not change thickness.

Consequently the usual sufficient criterion “product of the two thicknesses > 1” cannot be met simply by choosing longer prefixes in these four languages. It neither precludes the arithmetic sum from containing an interval, nor applies to specially chosen proper sub-Cantor sets, pair-coupled covers, or interval-local versions of Hall's argument.

## Sharper uniform bounds, including both 4.1 modes

There is no need to use the simple repeated-3 pair. Search two genuine gaps (A,B), (C,E) of the same continuation set, with A<B<C<E, and require a finite route from every live starting context to that continuation context. In every presentation the bridge between them bounds the relevant bridge length from above. For an arbitrary preceding continued-fraction map F of shape r∈[0,1], the two ratios of this bridge to the gaps are exactly

- (C−B)/(B−A) × (1+rA)/(1+rC), decreasing in r;
- (C−B)/(E−C) × (1+rE)/(1+rB), increasing in r.

It is enough to bound the first at 0 and the second at 1, using outward CF endpoint enclosures. The gap witnesses are actual because the ordered next-digit intervals are disjoint and the adjacent live children have compact sets containing their extrema.

| Language | Reachable context | Upper bound for every prefix cylinder |
| --- | --- | ---: |
| 313 | 31 | 3/4 |
| 131,132,231 | 13 | 71/1000 |
| 255328 mode | 12 | 2/125 |
| 259392 mode | 2 | 4/125 |
| Shared 4.1 ambient language | 13 | 71/1000 |
| Four-word 31113 language | 213 | 311/1000 |

The actual two gaps, witnesses and routes are in thickness-two-gap.log. thickness-two-gap.mjs generated them; audit-thickness.py independently recomputes the chosen gaps and overbounds using exact rational arithmetic (not the dyadic values printed by the discovery script). The 4.1 ambient language is the intersection of the two ban sets, i.e. the shift that allows more words than either mode alone. It is also the digit-language projection of the original switching graph when its initial mode is free. Restricting to a fixed initial mode is not the same as changing the ambient language, and no universal conclusion about arbitrary proper sub-Cantor sets is claimed.

For the classical definition/criterion, see [Newhouse, Publ. Math. IHÉS 50 (1979)](https://www.numdam.org/item/PMIHES_1979__50__101_0/). These are upper bounds on thickness and do not imply that any arithmetic sum lacks interior. They explain only why using the ordinary product-thickness criterion on two complete prefix cylinders cannot by itself establish an interval in these particular grammars.

## A uniform obstruction for every ternary sub-Cantor set

The restriction to complete cylinders is not needed for a weaker uniform bound. **Every Cantor subset of the continued fractions over digits 1, 2, 3 has Newhouse thickness less than 9/10**, as does its image under any additional finite continued-fraction prefix. This also covers arbitrary proper sub-Cantor sets, but only in that fixed alphabet and with ordinary real-line thickness.

For a Cantor set K, take the longest common prefix of all its digit sequences, concatenating any fixed initial prefix into the same Möbius map F. Such a prefix is finite since K contains distinct points. At the next split let m be the largest digit used and n the next largest. The m-child is extreme because every digit-m hull precedes the digit-n hull and no other active digit is larger. All remaining tails are in J=[5/19,19/24]: the elementary [1/4,4/5] bound gives J by applying one more digit bound. Write
`A=f_m(19/24), B=f_m(5/19), C=f_n(19/24)`.
Then its exact extreme-child width after F is at most |F(B)−F(A)|, and the gap from K's extreme branch to its neighbor is at least |F(C)−F(B)|. The bridge toward the extreme endpoint of K never extends beyond that child, in *any* gap presentation. Reflection of F poses no problem. The ratio is at most
`(B−A)/(C−B) × (1+C)/(1+A)`,
by the monotonic dependence on the nonnegative shape r=c/d≤1. Evaluate the three possibilities for (m,n)=(2,1),(3,1),(3,2): respectively 0.8253003, 0.2092529, 0.8869970, all strictly smaller than 9/10 by exact rational evaluation (universal-ternary-thickness.py). No prefix brute force or extremal tail search is needed for this theorem.

This excludes a positive result via the classical global product-thickness test for **any** two independent Cantor subsets of the ternary continued fractions (product <0.81). It is not a theorem about interior of their sums: the criterion is sufficient, not necessary. It does not rule out Hall-type local covering with many allowed successor pairs, which is exactly what the current certificates try to establish.
