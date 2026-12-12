# A predecessor cut and repaired ratio-band seed

Put
$$
h=\frac{19900228285-5423609\sqrt{10}}{4546289982}
 =4.373473184980353027630422\ldots .
$$
Then $[h,4.37347324127]\subseteq M_3\cap L_3$. The old lower reach
$g=4.373473241262008878706334\ldots$ lies strictly in this interval.
This extends the component containing 4.52 to the left by about
$5.63\times 10^{-8}$. It does not determine the true component endpoint.

## Marked language and its noncentral guard

Use the six base bans
`1313, 3131, 21312, 311131213, 312131113, 131212131` and the B18
outward restrictions
`3121213, 13111312121213, 31113121212131113121212, 131212121311131212`.
Add `1323121212131113121212121` to each outward arm. The 3 at the mark
has outward prefixes `11133/12132`, and an outward rule is not imposed
on a word that crosses the mark. The successor graph splits the B18
outward state using the longer word's proper prefixes. It has 170
side states, rather than 126, with unchanged band/ratio coordinates.

The exact marked-language graph bounds all noncentral values by $h$.
Two critical positions give the same quadratic expression through their
eventual tail periods; the other positions are strictly below. The
checked cap enclosure rounds to
(4.373473184980353027630422\ldots). The forward and backward branches
include windows crossing the mark. As a separate guard, two radius-34
audits with rational and directed-integer arithmetic verify a redundant rational bound of 4.373473185 without assuming
any restrictions beyond the checked window. Unmarked digits 1 and 2 have local values at most 3.6.

## Fixed central certificate

The audited physical entrance uses geometry 14,839, ratio bin −3,
atom 14. It covers the closed rational interval [4.37347318498, 4.37347324127]
on the same fixed bitmap used for the closure check. Its lower end
is strictly below $h$, so the physical interval contains the entire
claimed spectral interval. The unchanged independent C++
checker visits all 28,900 geometries and all 3,613,048 adopted rows.
For each row it covers the whole parent band by legal successor bands
and certified overlaps. The ratio stays in a fixed bounded positive
grid. Each successor extends at least one word; since the derivative
shrinks when the corresponding word grows and their ratio stays in
this grid, both lengths must go to infinity. The nested cylinders
therefore give the required central value. The noncentral guard makes
it the Markov value.

The projection from B18 was only a search seed. At a precisely
identified failed row, the needed type was present in neighboring
ratio bins but missing inside a hole. The discovery run restored
one- and two-bin holes bounded on both sides by the same type, then
selected only a closed reachable family. Filling a hole is **not** a
certification rule: each adopted row in the final bitmap is checked
again without using its provenance, any saved witness, or the old
bitmap.

## From M to L and overlap

Use [Matheus, Moreira, Pollicott and Vytnova, Theorem 3.1](https://doi.org/10.1016/j.aim.2022.108693),
which gives `dim_H(M \\ L) < 1`. Since L is closed, any nondegenerate
closed interval in M lies in L, including the endpoints. Below 4.4
a witness for L is eventually ternary: recurring digits at least 5
are excluded by height, then a recurring 4 with adjacent digits at
most 4 gives height at least 4.4. Finite-prefix changes do not affect
the limsup. The verifier encloses the earlier exact algebraic g to
check the strict overlap.

## Periodic values approach the new bound from below

The unmarked right-arm automaton is strongly connected. Copy longer
windows of its maximizing path and close their ends by legal finite
connections. The periodic Markov and Lagrange values are at most $h$,
and the specified center heights tend to $h$. Equality is impossible
for a periodic word: the exact guard identifies just one maximizing
right-arm edge, and its unique maximizing forward ray starts with
`111` but is eventually periodic with period `2313`. No two-sided
periodic path can have this ray, since a repetition of `2313` never
contains `111`. Thus there is no gap immediately adjacent to $h$ on
the left. Smaller gaps can still accumulate toward it.

## Replay

Run `bash research/2026-12-12-predecessor-ratio-holes/verify.sh` from the
repository root. It regenerates the audited input, decodes the fixed
bitmap and verifies its hash, checks the physical entrance and both
guard routes, and runs the unchanged exhaustive stock checker.
`--prepare-only` stops before successor closure and is not a full
replay. This certificate has not been checked in Lean.
