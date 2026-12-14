# Complete matched-state search for a fixed rational sum and guarded entry

This decides existence of a pair of infinite **legal tails** with
marked sum exactly a given rational, for specified nonempty initial
words and finite bans. The noncentral-height guard is separate.
This does not decide whether the rational belongs to the whole
spectrum or whether it is an interior point.

Let t=a/n and K=[[0,n],[n,3n-a]]. The two tail variables satisfy
the marked equation when (x,1) U^T K V (y,1)^T=0, with U,V the
initial/outward continued-fraction matrices. The exact current
matrix H=U^T K V has determinant of absolute value n². Retain
H up to sign, plus the two suffix automaton states, and allow
either arm to advance. Reject disallowed digits, a one-sign
bilinear form on J² with J=[5/19,19/24], and entries larger than
ceil(4n(R+1/R)) in absolute value. Here R is the maximum of 4
and the two initial denominator ratios.

**A real solution is never lost for want of a path.** Follow its
digits on the side with smaller denominator d. After any nonempty
ternary prefix, its bottom entries c,d obey d/4≤c≤d. Appending k
takes d to c+kd, which is at most 4d. Consequently the ratio
stays in [1/R,R], and both sides grow indefinitely. The extreme
fractional values on [0,∞] differ by 1/(cd)≤4/d². For any exact
solution u+v=t−3, varying the two coordinates separately to any
of these endpoints changes the sum by at most 4/d_U²+4/d_V².
Each entry of H is this signed deviation at a pair of endpoints
multiplied by n and the corresponding denominators (≤d_U,d_V).
Its magnitude is bounded by 4n(d_U/d_V+d_V/d_U)≤4n(R+1/R).
Every point of the solution path remains within the finite chart.

**Every reachable cycle gives a solution.** A repeated cycle
cannot advance one side only. If it did, invertibility of H,
and periodicity up to sign, would force a positive-length
continued-fraction product to equal ±I. Iteration of such a
product has an unbounded continuant. Thus a repeated cycle
extends both tails indefinitely. At every step its two
prefix cylinders contain some solution of the bilinear equation
by the corner sign check and continuity. Their diameters tend
to zero, and the nested cylinders recover an exact pair.
This proves the criterion, not that a reachable component
has two distinct useful return words. Its implementation reports
unknown if a state budget is exceeded.

## Size of the exact graph

For fixed initial words and bans, there are O(n²(1+log n))
candidate matrices, not O(n⁴). Write the first row as g(a,b)
with (a,b) primitive, k=max(|a|,|b|)≥1. Necessarily g divides
n² and k≤C n/g. For fixed (a,b), solutions for the second row
to either determinant equation differ by integer multiples
of (a,b); at most 1+2Cn/k fit in the chart. There are O(k)
primitive first rows of norm k. Summation up to Cn/g gives
O(n²/g²+n²/g), and summation over the allowed g is bounded by
the corresponding harmonic sum up to Cn. The fixed automata
multiply this by a constant. This is a pseudopolynomial
bound in the rational input size, not a proof of success
or of branching for arbitrary denominators.

## Controls

The independent H implementation matches the state counts of a
two-sided T variant of #71's finder on [three positive
entries](verification.json). For height 43/10 it also checks all
21 unordered starting pairs of the five-ban language with the
six allowed initial words. One has even a nonempty chart (484
vertices); there is no reachable cycle. In the one-ban language
the explicitly guarded 43/10 entry has 9,178 reachable vertices
and a cycle. The five-ban obstruction was already known from
a different cylinder proof, and is not a spectral gap. Neither
the sign nor the approximate size of a rational has been used
as a surrogate for this exact chart.

```sh
here=research/2026-12-14-balanced-rational
python3 -B "$here/graph.py" | diff -u "$here/verification.json" -
```

## Extension of the rational certificates

The [fixed certificate](pairs.txt.gz), independently checked by
two exact arithmetic implementations, treats **all 6,184 reduced
rationals** of denominator at most 220 in [4.1,4.52]. Previously
the corresponding bound in draft #71 was 100 (1,278 points).
The same argument in [#71's pinned proof](https://github.com/K-Yamada-2002/Berstein/blob/39cc648abfd5583aa80556b103e7749f1178748d/research/2026-12-13-rational-returns/README.md)
applies: two matched returns preserve the projective sum, and
cross-pairing gives t+(K−K) in both spectra for a Cantor set K.
The denominator product is at most 1,049,179,764,305,358
(at 841/190), still <2⁵⁰, so dim_H K > 1/50.
The bound does not imply an interval or settle any irrational
height. The complete graph above is a separate diagnostic
and was not required to find these word certificates.

The usual F/S regular and X exceptional entries stay as in #71.
For the new Y entries use five bans on newly completed words
after the stems, with actual suffix automata (not just the last
digit). Check every 3 in both stems, including their first and
last positions, against t−1/1000 with full free tails in J.
Every position farther from the mark has an ordinary radius-two
window, because its inward boundary reaches at most the last
two known digits and no ban has length two. Away from marks,
the same pad/splice argument for F gives the Lagrange limsup.
The two checkers use projective conjugacy versus bilinear
preservation, and independent tests of legal completions and
absolute rival bounds. The first unfiltered pass did not
satisfy the ordinary S ceiling for some X candidates; replacing
them by Y entries and independently checking every stem center
was necessary. Candidate enumeration is not part of the proof.

```sh
d=research/2026-12-14-balanced-rational
python3 -B "$d/verify.py" | diff -u "$d/den220.json" -
node "$d/audit.mjs"
```

Uncompressed certificate SHA256:
`41c30349a49a9335d9e60b69784059ddaf921f04d5431494b61bf641b368d26a`.
No formalization in Lean. The tangent density or relative
gap estimates from other branches are not needed here.
