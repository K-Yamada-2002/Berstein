# Connected interval [4.50720882, 4.52] in L ∩ M

From a checkout with the pinned upstream submodule initialized, run:

```sh
bash research/2026-11-22-connected/verify.sh
```

This runs the original length-four replay (including all 900 geometries of the independent checker), both concrete-root reuses and their two required bridge files, and the double-four bridge. It merges the exact endpoints **emitted by successful checkers**, rejecting a missing record or an uncovered span. The new computations cover [4.50720882, 4.51125527] in M. The last unit of 10⁻⁸ at the upper end comes from the original length-four graft: the reuse certificates alone reach 4.51125526.

The runner adds the earlier [4.51104888, 4.52] as a separately labelled, pinned result, not as a new replay. See the [upstream proof](https://github.com/K-Yamada-2002/verify-freiman-constant/blob/3d149dc34f94e67fee0bd2a9a51642a9ba8fd537/Markov_interior/old/PROOF.md#L26) and the [research guide](../../docs/research-guide.md) for its separately runnable verification.

## Proof map

1. [Length-four table and infinite descent](../2026-11-22-length4/README.md): the same independent cover checker audits the enlarged input; no change to its C++ implementation or to the upstream pin.
2. [Concrete grafts and all-position bounds](../2026-11-22-reuse/README.md): start from other concrete prefixes while reusing the same certified table. Show that the chosen center is a global maximum.
3. [Double-four core](../2026-11-22-twofour/README.md): one adopted row bridges the remaining 7×10⁻⁸ span; an exact comparison controls the adjacent 4.
4. [Direct Lagrange argument](../2026-11-22-twofour/LAGRANGE.md): use a 22 separator to build a continued fraction without creating forbidden words. This is an analytic argument, not a new Lean formalization.
