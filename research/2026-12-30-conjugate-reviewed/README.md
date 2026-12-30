# Quadratic tied maxima and irrational Markov gap caps

Independent review of the bounded-coefficient classification and arithmetic
finite-orbit argument from [owner PR #152, pinned a8a0a7d](https://github.com/K-Yamada-2002/Berstein/tree/a8a0a7d04a77d5b416247963109833c03adff97a/research/2026-12-30-conjugate-bounds).
The full near-height covering and general cutoff-rate arguments in that
owner directory are not claimed by this package.

## Conclusions and scope

* For maximum height b in [4.1,4.32], quadratic irrational with
  nonzero trace and primitive leading coefficient A<=512, there are
  exactly 349 bilateral words up to translation and reversal attaining
  b twice with eventually periodic exterior arms. There are 347
  distinct b; two occur twice. All these b are two-sided accumulation
  points of L3 intersect M3, from strict signed exits into binary
  tails. The [positive lower density argument](density.md) uses
  the independently reviewed uniform binary smoothing theorem.
  None of this asserts interior at these heights.
* For an actual Markov gap (a,b), a>4, irrational b, every centered
  representation with finitely many high markers comes from finitely
  many shift orbits. In particular if b is outside L, all new orbits
  above a are finite in number and X_b is sofic. The proof uses the
  finite-marker periodicity theorem and primitive discriminants;
  see [argument](arithmetic.md). For rational b only the finite
  two-peak part is obtained by this mechanism.
* In the bounded-coefficient range, an actual gap right endpoint
  outside L cannot have a tied maximum, by the enumeration. The same
  excludes two peaks for scattered Markov values outside L in this
  range by the [global scattered theorem](../../theory/verified/2026-12-29-global-scattered/README.md)
  (all centered representations eventually periodic). Gbur's criterion
  further requires at least one non-semi-symmetric end, as detailed
  in the [local dimension review](../../theory/verified/2026-12-30-local-dimension/proof.md).
  The restriction does not prove that any gap or scattered value exists.

## Exact checks

[Divisor bounds, completeness and exits](sweep.md) derive the finite
enumeration without an artificial depth cutoff: write Z=sU with
primitive quadratic coefficients l,-t,n, then l|n| divides A and
s divides h|n^2-l^2|. Both quadratic roots and both parities are tested.
At two equal highs U=V; the two tied heights and their exact quadratic
values agree. Nonzero trace rules out periodic height and the prior
three-height theorem therefore rules out a third equality.

GNU C++17 with UBSAN reran the full original search, all 434 candidates
(128 odd,306 even), original outputs byte-identical for maxima and
exits; 85 have a higher site. An independent C++ implementation
(`cross_full.cpp`) enumerates A directly, uses complete raw polynomial
content, directed dyadic root bounds with an exact radical fallback,
recursive enumeration of middle matrix products, and GMP direct
cylinder comparisons, not reciprocal state updates. Both agree for
every one of 434 rows, up to order. A separate Python reconstruction
(`independent_exit.py`) expands quadratic tails using exact sign
comparisons, tests rational cylinder endpoints at radius 48 for all
12,101 nonpeak windows and all 19,334 exit windows, verifies signed
exit order for 1,396 choices and both asymmetric paired cases.
It reproduces the 349 words/347 heights and 85 rejected words.

The finite original replay used 1m03.790s user CPU (1m10.791s wall)
and independent C++ 2m12.165s CPU (2m49.147s wall); the independent
Python final check used 10.182s CPU (23.756s wall). No paid compute.
No Lean formalization or literature priority claim.

## Reproduce

Run in this directory with g++ and GMP, assertions enabled:
```sh
set -e
out=$(mktemp -d)
g++ -std=c++17 -O3 -fsanitize=undefined -fno-sanitize-recover=all enumerate.cpp -o "$out/orig"
"$out/orig" 512 > "$out/rows"
cmp "$out/rows" rows
python3 -BS exits.py "$out/rows" --list | cmp - maxima.txt
python3 -BS exits.py "$out/rows" | cmp - exits.json
python3 -BS cross.py "$out/rows"
python3 -BS ties.py | cmp - ties.json
g++ -std=c++17 -O3 -fsanitize=undefined -fno-sanitize-recover=all cross_full.cpp -lgmpxx -lgmp -o "$out/cross"
"$out/cross" 512 > "$out/cross.rows"
sort "$out/rows" > "$out/sorted"
sort "$out/cross.rows" | cmp - "$out/sorted"
python3 -BS independent_exit.py "$out/rows" maxima.txt | cmp - independent_exit.json
```
