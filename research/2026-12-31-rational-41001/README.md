# An exact paired-return Cantor fiber at denominator 10,000

31 December 2026. Base main
`9e90aac272dc7edb2042875b62eaced861c62c2d`.

**Result.** At the rational $t=41001/10000=4.1001$, there is a
Cantor set K with Hausdorff dimension $>1/11388$ for which

    t+(K−K) ⊂ L₃ ∩ M₃,

and in fact the same inclusion holds in the dimension-growth
support S of the existing [component-refinement theorem](../../theory/verified/2026-12-28-component-refinement/mesh-support.md).
In particular this exact rational is approached from both sides
by distinct points of both spectra and of S. It cannot be a
one-sided endpoint of a positive-length open spectral gap or a
flat interval of the arm dimension. No open interval inclusion
from this result is claimed.

This is a single high-denominator example, not a full extension
of the earlier exhaustive [denominator-220 certificate](../2026-12-14-balanced-rational/README.md)
of 6,184 rational levels. It uses the same five short ordinary
forbidden words as that construction:

    131, 2132, 2312, 2313, 3132.

## Exact certificate

The two initial outward stems and the two distinct paired
return words are recorded literally (not generated on the fly)
in certificate.json.

| item | left length | right length |
|---|---:|---:|
| stem | 5,723 | 5,759 |
| paired return 1 | 5,864 | 5,852 |
| paired return 2 | 5,852 | 5,864 |

Both initial stems begin with two binary digits. Their longest
suffixes among proper prefixes of the forbidden words are both
the single digit 1. Each return word is legal and returns to
the same suffix state on the respective arm. The first digit of
the left return is 2 for the first option and 3 for the second.

For $C_w=\prod_{d\in w}\begin{pmatrix}0&1\\1&d\end{pmatrix}$,
and with initial stems u,v, define the exact residual matrix

    H = C_u^T [[0,10000],[10000,−11001]] C_v
      = [[−9867,−6458],[−6458,5908]].

For both paired returns p,q the independent checker verifies

    C_p^T H C_q = ±H.

This is exact integer equality, even though the stem and loop matrices
themselves have thousands of digits.

Let the two choices be repeated in any infinite sequence, using matched
choices on the two arms. At each completed return block the transformed
residual matrix is ±H. Evaluating against arbitrary remaining tails
in J=[5/19,19/24] bounds its numerator uniformly. The denominator
is 10000 times the product of the two positive prefix Möbius
denominators, which tends to infinity as both stem and return
lengths grow. Thus the central height is exactly t for every
infinite matched choice, by continued-fraction contraction.

Let K be the set of all complete left outward tail values formed by the common
stem followed by an infinite sequence of the two left returns. Their two
continued-fraction cylinder maps have disjoint images of J
(first digits 2 and 3), and the same strict separation propagates
under each common prefix. Each derivative on J has magnitude at
least $(c+d)^{-2}$. The exact integer bound in the checker gives
$(c+d)^2<2^{11388}$ for both left and right return words.
Consequently the equal-cylinder-weight Cantor measure has lower
dimension strictly greater than 1/11388: if two codes first
differ after k shared return blocks, their distance is at least
the fixed first-level separation times $m^k$, where
$m>2^{-11388}$ is the minimum derivative of the two left maps.
The uniform mass of each level-k cylinder is $2^{-k}$;
the separation estimate gives the usual mass-distribution bound
$\dim_H K\ge\log2/\log(1/m)>1/11388$.
The fixed initial stem is a bi-Lipschitz Möbius map on J, so it
does not change dimension.

The matched right arm corresponding to x∈K has value t−3−x.
Cross-pairing the left arm for x₁ and the matched right arm for x₂
therefore realizes the central height t+x₁−x₂.

## Guard and ordinary return

The five forbidden words are reversal invariant. Every noncentral
digit-3 site has its complete radius-two window in one arm, because
both arms begin with two binary digits. The exact audit enumerates
all 60 legal radius-two windows centered at 3 and computes the
largest upper height using outward interval evaluation on J:

    139957/34155 < 4.097702 < t.

Other sites have digits at most 2 and height <4. The checker also
proves that the entire left-stem cylinder width is strictly below
t−139957/34155. Thus every cross-paired central height is still
strictly above the uniform guard, and hence equals its actual
Markov maximum.

For each possible ordinary suffix state the audit finds a legal
finite padding (at most one extra digit) to an infinite all-2
tail. Truncate each outward arm increasingly far from the center
and apply this padding; the two new exterior tails are all 2.
All noncentral sites in these finite padded words retain the same
guard, and their central heights tend to the cross-paired value.
The finite-defect return criterion gives the same height in L:
concatenate increasingly long copies of these padded words with
long all-2 separators. Every late noncentral site has the
uniform guard, and the marked heights approach the desired
value. The support theorem cited above promotes the finite padded
maxima and their limits to S. This proves all the stated inclusions.

Two distinct choices after arbitrarily many common returns give
two distinct elements of K with arbitrarily small difference;
both signs occur in K−K. This proves the two-sided accumulation.

## Bounded gap search and why it stopped

The exact rank-gap sieve from
[the previous all-path checker](../2026-12-26-rank-gap-sieve/README.md)
was separately run at 4.1001, starting from no bans. It reached
round 66, with 388,999 viable states, 24,497 ordinary bans before
that round, and displayed cap between 4.1001000000347023 and
4.1001000000822874. It had not stopped and produced no gap.
We interrupted the run after discovering the paired-return
certificate. Since the result above proves common points
arbitrarily close strictly above this rational, the abstract
right-gap stopping condition is in fact impossible here.
The log is a computational diagnostic, not part of the proof.

## Reproduction

The certificate discovery uses a balanced depth-first projective
fiber search with finite rational hulls and exact integer corner
tests. It first found a cycle after 24,970 visited states, then
found the second return at the first tested alternate branch.
The proof does not depend on the completeness or resource
behavior of that search.

From this directory:
```sh
python3 -BS audit.py certificate.json > audit-replay.json
python3 -c 'import json; assert json.load(open("audit-replay.json")) == json.load(open("audit.json"))'
# Optional discovery replay (prints one first-cycle and one two-return row):
python3 -BS rational_return.py 41001/10000 300000 121 212
sha256sum -c SHA256SUMS
```

The independent audit imports neither discovery script. It checks
literal safe words and seam automata, exact integer return
identities, direct Fraction reciprocal bounds, padding,
mixed-entry guard and derivative weight bounds.
No registry, figure, upstream, or Lean changes.

### Second independent audit and simpler all-2 cuts

`audit_alt.py` is a second checker, using direct digit-by-digit
bilinear recurrences rather than multiplying the long prefix and
loop matrices. Both exact identities reproduce. Its literal
seam check tests all six possible stem/return and return/return
concatenations per arm (12 total), as well as all six cuts after
a stem or a return. Every cut permits an immediate infinite 2-tail
without even a single padding digit. Since maximum forbidden length
is four and all pieces have length at least three, every crossing
factor is contained in last-three plus first-three, so these tests
cover arbitrary mixtures of the two loops, not just their two
periodic repetitions or synchronized choices.

This checker separately evaluates the entire independent initial-stem
rectangle by rational Möbius matrices with tail interval J, proving
that its minimum central height exceeds the ordinary bound by
more than 0.00239 and its full image is within (4.082,4.52173).
Thus even finite all-2 truncations at completed returns have the
marked central maximum and lie directly in the support theorem's
range. The same bound holds for any independent left and right
mixtures, giving the uniform guard for K−K without a limit-dependent
guard estimate. Every such cross pair is the limit of these explicit
all-2 padded finite maxima, so the relative-closure characterization
indeed puts it in S.

The exact first-digit cylinder separation on J is 215/4154 and the
four squared-continuant bit lengths independently reproduce as
11388 each. These two positive constants justify the dimension
lower bound for arbitrary mixtures (uniform separation of coding
cylinders and a uniform lower derivative bound). Both arms grow
without bound under every infinitely repeated sequence of returns,
because all four return words have positive length; thus every
finite bilinear identity passes to the exact infinite sum in the
matched case.

```sh
python3 -BS audit_alt.py certificate.json | diff -u audit-alt.json -
```
