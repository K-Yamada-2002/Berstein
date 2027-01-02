# Corner obstruction for the 222-block induced chart (2 January 2027)

Base main: `fc286dd659fa88c04f62a494f01a9790dd8aa263`. This is an obstruction to a specified **finite uniform cover representation**, not a gap in L or M. No main interval change.

## Setting

The previously independently verified 222-block ordinary SFT with cap `4 sqrt(10)/3` has the one-state induced return menu

```
2 3 12 112 132 133 1112 1132 1133 11112 11132 11133
```

at its all-2 quotient state. The literal matrices, invariant rational tail hull [a,b], and reverse-past hull [l,h] are in `alt222-0.graph` (byte-identical to the main source `research/2026-12-31-induced-return-obstruction/n5-222-loop5-0.graph`). The prior independent loop-pressure audit proves dim_H > 3/5. The previously tested optimistic midpoint relaxation retained 488,092 of 524,288 cells at a fixed point, suggesting no obstruction at that one parameter sample.

We keep the same menu, the same chart (unsubdivided past shapes [l,h] on each arm), both relative orientations, and ratio bins Q=32 equal closed cells on [1/20,19/20]. For each row the admissible common target is a union of elementary closed height cells [z/Z,(z+1)/Z], Z=8192. A move independently chooses one loop word or the identity on each arm, not both identities. Uniform coverage must hold for **every** parent shape and ratio in the closed box; even a pointwise choice of move at a particular parameter is allowed by our necessary test. The successor ratio must remain in [1/20,19/20]. At a ratio boundary the test allows a move to use either incident child bin (an optimistic relaxation).

## Exact necessary corner deletion

For each row sample all eight corners of its (left shape, right shape, width ratio) box, not only the midpoint. For normalized arm coordinate

    A_r(x) = (x-a)/(b-a) * (1+r b)/(1+r x),

a loop with CF Möbius matrix F has exact normalized hull endpoints u=min A_r(F(a)),A_r(F(b)), v=max of these. The next past shape is the reversed word matrix, namely F^T acting on r (verified by the symmetric one-digit matrices). With child arm widths L=v-u, R=d-c, parent right-width proportion q, and reflected right endpoints [c,d] if relative sign is 1, the map to parent height is

    off=(1-q)u+q c
    width=(1-q)L+q R
    next_q=q R/width.

For odd left word the normalized child height coordinate is reflected, so a child band [A,B] projects to [off+width(1-B),off+width(1-A)], otherwise to [off+width A,off+width B]. Relative sign updates by xor of the two word parities. In all cases every endpoint is a rational number at a selected sample. The rational bin test computes all child bins which contain the exact next_q (including both at exact boundaries). No forbidden child ratio is used.

Starting with every height cell, at each sample take the union of all projected child bands from all allowed moves and all child bins, using outward dyadic arithmetic. Retain a parent cell only if the **entire closed cell** lies in that union at **each** of the eight samples. The test always enlarges each move's true projection. It can accept more than a genuine common uniform table because it permits unrelated choices at the eight samples and ignores requirements between sample points. Nonetheless every genuinely accepted parent cell must survive every round by monotonicity and induction, beginning with the full mask.

The new full-cell exact test loses all cells in nine rounds. This excludes a nonempty closed uniform *cell table* in this particular chart and menu. It does not exclude non-grid bands, alternative parameter grids, further loops or multistate induction.

## Arbitrary-subset control

It is important not to overstate full-cell erosion. A separate necessary variant retains every cell that **meets**, even at a boundary, any outward projected band at each sample; the true common subset, if arbitrary, is contained in the union of those retained cells by induction. This more optimistic test retains 448,400 cells, so it gives **no exclusion** of arbitrary subsets or bands. In particular the full-cell vanishing is not an obstruction to the actual sum set or to all uniform band methods.

## Exact source

Primary geometry `necessary_shape_input.py` uses Fraction with original literal Möbius matrices. Each exact off/width is rounded outward to 2^-56; `necessary_shape.cpp` uses signed 128-bit products and outward interval union before requiring whole parent cells. `necessary_outer.cpp` instead marks every cell touching a projection using an exact integer difference-array union.

The independent geometry `independent_input.py` evaluates original words digit-by-digit, reverse words for child past shapes, checks literal matrix values against recurrence, uses a different normalized expression x/(1+rx), calculates exact projected **two hull endpoints** instead of offset/width, determines all closed child bins by ordered-grid comparisons, and outward-rounds to 2^-52. Independent C++ replays use convex endpoint interpolation and sorted runs plus dense cell masks. The two independent variants are `independent_full.cpp` and `independent_outer.cpp`.

Reproduction commands (in a scratch copy of this package):

```sh
g++ -O3 -std=c++17 necessary_shape.cpp -o necessary_shape
g++ -O3 -std=c++17 necessary_outer.cpp -o necessary_outer
g++ -O3 -std=c++17 independent_full.cpp -o independent_full
g++ -O3 -std=c++17 independent_outer.cpp -o independent_outer
python3 -BS necessary_shape_input.py alt222-0.graph 1 32 1/20 corners > primary.input
./necessary_shape 8192 100 primary-full.sparse <primary.input >primary-full.log
./necessary_outer 8192 100 primary-outer.sparse <primary.input >primary-outer.log
python3 -BS independent_input.py alt222-0.graph 1 32 1/20 corners > independent.input
./independent_full 8192 100 independent-full.sparse <independent.input >independent-full.log
./independent_outer 8192 100 independent-outer.sparse <independent.input >independent-outer.log
```

The input files are regenerated and need not be committed. Results from the independently coded replay will be appended after completion.

## Independent matched receipt

Both exact programs completed. The retained-cell count trajectories agree, not just their terminal counts:

| iteration | full-cell necessary retained | arbitrary-subset outer retained |
|---:|---:|---:|
| initial | 524288 | 524288 |
| 0 | 492290 | 492778 |
| 1 | 476196 | 479458 |
| 2 | 446622 | 463382 |
| 3 | 396310 | 451828 |
| 4 | 317876 | 448622 |
| 5 | 193496 | 448418 |
| 6 | 46894 | 448402 |
| 7 | 288 | 448400 |
| 8 | 0 | 448400 |

The final sparse masks are byte-identical across the independent full-cell replays, and separately across the independent arbitrary-subset outer replays. The latter still contains runs as long as 3862/8192 in a row; it is not evidence of an arbitrary-band obstruction. The exact certificate establishes absence only for the specified fixed-cell model (and any aligned coarser height grid dividing 8192, which gives the same sets as unions of cells in this model).

## Matched axis-variation diagnosis (independent exact)

The combined-corner obstruction is not merely an interaction between variation on both axes. Exactly the same Q32/Z8192 chart and move menu were tested with two distinct, still optimistic sample subsets:

* **Ratio-only:** each parent left and right shape is sampled at its hull midpoint; its width ratio is sampled at both closed bin endpoints. Exact zero after 22 rounds (iteration index 21). Thus variation in q alone is sufficient to exclude the original shape-independent fixed-cell table.
* **Shape-only:** q at the ratio-bin midpoint, both shapes at their two hull endpoints (four samples). Exact zero after 16 rounds (index 15). Thus variation in the past shapes alone is also sufficient.

For each variant the direct-matrix primary and independently coded literal-word endpoint replays have identical retained-count sequences and byte-identical empty final masks. First-round retained counts are 496,568 (ratio only) and 498,842 (shape only); compare the earlier one-sample midpoint fixed point of 488,092 and eight-corner zero in nine rounds. These are deliberately weaker necessary tests on the **same** unsubdivided shape chart, not proofs about a shape-subdivided or actual-history dependent table. In particular the ratio-only test cannot exclude shape-conditioned donors.

Reproduce each axis (same executables as above):

```sh
for mode in ratio_only shape_only; do
  python3 -BS necessary_shape_input.py alt222-0.graph 1 32 1/20 "$mode" > primary-"$mode".input
  ./necessary_shape 8192 100 primary-"$mode".sparse <primary-"$mode".input >primary-"$mode".log
  python3 -BS independent_input.py alt222-0.graph 1 32 1/20 "$mode" > independent-"$mode".input
  ./independent_full 8192 100 independent-"$mode".sparse <independent-"$mode".input >independent-"$mode".log
  cmp primary-"$mode".sparse independent-"$mode".sparse
done
```

The diagnosis indicates that merely improving rectangular shape bounds while retaining fixed horizontal ratio-bin cells may be insufficient; moving bands, ratio-conditioned subboxes or finer/adaptive partitions deserve separate investigation. It does not prove such alternatives work.

The archived exact source and receipts are in `axis-bundle.tar.zst` (SHA256
`9b431969e167e9176a19e5851123695d1a3a2ba32f1a8e6e953e7b307c3e1c44`).
Unpack in a scratch directory and check the included `SHA256SUMS` before
running the commands above. The literal graph was compared byte-for-byte to
the pinned main-branch graph. The [affine-band algebra](affine-bands.md)
is a verified local reduction and a proposed alternative only.
