# Testing the direct interval method at 4.1

**Finite obstruction.** For the three full-menu inputs tabulated below, no nonempty Boolean
mask can pass the uniform successor-cover test of the
[November 29 fixed auditor](../2026-11-29-evening-palindrome/src/audit-closure.cpp).
This rules out obtaining even one positive-length band under those
particular rules, at any root. It leaves open both the
[uniform-band criterion in draft #64](https://github.com/K-Yamada-2002/Berstein/pull/64)
and interior at 4.1. No exclusion from either spectrum follows.

## Why the existing masks cannot simply be grafted

For example, both the [mixed-floor language](../2026-11-27-mixed-floor/README.md)
and the [latest predecessor language](../2026-12-12-predecessor-ratio-holes/README.md)
allow an isolated 3 surrounded by arbitrarily many 1s in the background.
Its height tends to $3+2[0;\overline{1}]=2+\sqrt 5>4.1$.
Thus the old all-continuations guard does not transfer. This example
does not assert that a particular choice of covering successors must
produce that pattern.

We tested two different guards, each applied along the outward arms.

| Language | Forbidden words | Radius | Legal centered windows | Upper bound at a background 3 |
|---|---|---:|---:|---:|
| [Five](../2026-11-27-tight-4p1/README.md) | 131, 2132, 3132, 2312, 2313 | 2 | 60 | 6073772037/1482243547 |
| [Nine](../2026-11-24-near-4p1/exact-fiber.md) | 131, 2313, 3132, 23121, 12132, 22312, 21322, 21323, 32312 | 5 | 29,703 | 350033285565/85383284104 |

[guards.py](guards.py) uses the invariant interval [0.2637,0.7914]
for the two unseen tails at each window. Both bounds are below 4.0999.
Every legal suffix of length one less than the longest ban can be
padded by at most one digit before an infinite run of 2s. With at least
the given radius of binary digits immediately outward on both arms,
all noncentral 3-windows are within a single arm. Other digits give
height below 3.6. These are useful guards for a prospective construction.
There is no closed table here to which one could attach a root.

## Completed finite runs

Two direct searches used the unmodified pinned
[deletion kernel](../../upstream/Markov_interior/old/kernel.cpp) with
the five bans, depth two, no extra spine, ten shape steps and the
original overlapping types. With memory 1, 32 types and 57 bins of
pitch 11/10 the live count reached zero on sweep 11. With memory 2,
64 types and 141 bins of pitch 26/25 it reached zero on sweep 14.
Neither reached the 24-sweep cap. These are search outcomes only.
In particular the kernel keeps a bounded frontier of candidate edges.

For the stronger obstruction we used the
[selective generator](../2026-11-29-evening-palindrome/src/generate-selective.py),
elementary types and balanced moves. Memory 2, ten shape steps,
pitch 51/50 and 281 bins indexed from −140 to 140 are fixed. The
menu includes total lengths 1 through 4, equal-length spine moves
through length 10, and the 1,547 additional balanced pairs of total
length at most 7 from [add-balanced.py](../2026-11-29-evening-palindrome/src/add-balanced.py).
The independent [input audit](../2026-11-29-evening-palindrome/src/audit-input-unfolded.py)
checked the transition data for each run.

| Bans | Side states | Offered pairs before legality checks | Subdivisions | Initial rows | Sweeps to zero |
|---|---:|---:|---:|---:|---:|
| Five | 24 | 14,783 | 32 | 5,179,392 | [12](rounds-32.txt) |
| Five | 24 | 14,783 | 64 | 10,358,784 | [14](rounds-64.txt) |
| Nine | 40 | 23,207 | 32 | 14,387,200 | [13](rounds-w9.txt) |

As a positive control, starting with the known
[mixed-floor mask](../2026-11-27-mixed-floor/README.md), a complete
sweep kept all 4,644,327 adopted rows. This control checks consistency
with a known accepted mask. It does not repeat that interval proof.

## Why zero is conclusive for these fixed inputs

[necessary.cpp](necessary.cpp) uses the auditor's input reader and
directed dyadic operations. It relaxes the positive test in three ways.

1. **One point per box.** A certified connected cover works everywhere in
   its parameter box, hence also at the selected dyadic midpoint of each
   rounded shape and inside each ratio bin. This is a condition on the
   auditor's uniform inequalities. An actual continued-fraction prefix
   attaining the midpoint is not needed. At shape $r$ and lower anchor
   $a$, use the normalized coordinate
   $(-1)^p(x-a)(1+ra)/(1+rx)$ for parity $p$. This is the same
   Möbius difference identity as in the auditor. Interpolate the two
   endpoints of each extension at each elementary knot, then add the
   two sides with the fixed ratio.
2. **Fewer required child bins.** Suppose the derivative intervals of
   the left and right extensions are $A,B$ and the pitch is $P$.
   Write $L=B_-/A_+$, $H=B_+/A_-$. For a parent bin with cuts
   $P^k,P^{k+1}$ the stock image contains
   $[P^k L,P^{k+1}H]$. Its required inclusive indices therefore include
   $k+\lfloor\log_P L\rfloor$ through $k+\lceil\log_P H\rceil$.
   At an exact cut the first bin starts at the left endpoint and the
   last bin ends at the right endpoint, respectively.
   [powers.py](powers.py) encloses the relative powers in units of
   $2^{-48}$. Comparing their lower bounds to $L$ can only raise the
   first index. Comparing their upper bounds to $H$ can only lower the
   last. If even that range leaves the grid the stock move cannot pass.
   Powers through either sign of the bin count suffice for this test.
   Matching nonzero constant tags use the stock exception of keeping
   the parent bin. Intersect the current masks over the required bins
   and merge contiguous atoms. Dropping bin requirements can only enlarge
   the donors.
3. **More permissive coverage.** Enclose each donor outwards and each
   parent atom inwards. Union all donor intervals without requiring a
   uniform overlap proof, preserving touching endpoints. Delete a row
   only if even this union misses part of the inward parent. An early
   return may keep unnecessary rows and never deletes any.

Starting with all rows, any stock-acceptable mask is a subset. Assuming
that inclusion before one cell update, every donor that mask can use
is still covered by the enlarged donor union. All its parent rows
therefore survive. Induction works with in-place updates. The empty
final set excludes every nonempty acceptable mask. Positive survivors,
a stationary nonempty set or a sweep limit would give UNKNOWN.
In particular, changing traversal order or the initial mask alone
cannot rescue these inputs. The obstruction also applies to subsets of
the menu and to bands with endpoints on the same knots, keeping the
same shapes, ratios and common-band rule. Indeed marking every elementary
atom contained in an adopted band preserves the union in each bin and
replaces each parent's coverage obligation by weaker ones on its parts.
Changing the permitted moves, shape boxes,
ratio partition or knots can change the conclusion.

## Reproduction

Run from the repository root.

```sh
bash research/2026-12-12-direct-41/replay.sh
```

The script binds all five generated inputs and the control by SHA-256,
checks the short searches and positive control, audits the full inputs,
and compares the deletion histories. The optional `--quick` skips the
three full-menu eliminations. The new sieve is single-threaded, with
an 18-sweep limit. The first exploratory runs allowed 20 sweeps for
the smaller short search and 25 and 21 for the two five-ban sieves,
respectively. All stopped at zero before those limits.

Recorded 2026-12-12 against Berstein `88870cc9570fb14eced40600f8026471eecb5768`
and pinned verify-freiman-constant `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`.
No edits to upstream, interval registry or figures. No Lean claim.

**Next question.** Can a table with locally subdivided ratio bins
recover a closed family by changing the child-bin intersections?
The current obstruction is specific to the common-band rule on these
fixed bins. Any positive answer still needs the full verifier, a
reachable root or a uniform entrance argument, noncentral bounds
and infinite descent.
