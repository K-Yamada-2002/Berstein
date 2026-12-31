# Rational-hole peaks throughout Berstein's target

31 December 2026, base main `92d338f73e217600475597cf36b237d01e5b2ee9`.
This independently reconstructs necessary conditions for rational-hole exclusion certificates,
not an exclusion, inclusion or endpoint claim. The earlier owner note
[already stated forced initial 3 on the whole target](https://github.com/K-Yamada-2002/Berstein/blob/3ef5164734b67a055364158f544887b1540ae5b3/research/2026-12-29-rational-holes/README.md).
The [previous independent peak theorem](../../theory/verified/2026-12-30-rational-hole-peaks/README.md)
reconstructed it for t≥4.209. We give a separate checked proof down to
4.1 using correlated barrier radii, and newly restrict extensions
starting 32 near the present frontier. All calculations use exact
fractions in the proof; floating point merely proposes barrier words.

## 1. Every weak denominator peak forces a digit 3 on [4.1,4.32]

Use the previous theorem's notation. For `t ∈ [4.1,4.32]`, every
irredundant complete finite cover of the circle by rational-hole
components of the ordinary and reflected colors must have a weak
denominator peak. If the representative denominators on the two
neighboring components of the same color are `a≤b`, and that on
the middle component is `Q≥b`, then the representative of denominator
a is a proper canonical CF convergent of that of denominator b, and
the latter extends the former with a first digit 3. This conclusion
uses no upper limit on certificate denominators.

The previous independent peak audit checked this conclusion only for t≥4.209,
although the owner stated a stronger gap-length theorem for the whole target. The new
barrier table `barriers-4100.json` has 293 charts (586 sides), with
exact denominator-one, -two, and -three cases and 290 closed boxes
of reverse ratios θ in [.21,.50] for q≥4 (other side reflected).
For a fixed chart of representative p/q, the exact barrier point is
obtained by appending 3,w,all-2 to the appropriate finite CF
representation. As in the prior proof, the barrier point's distance
from p/q is D(θ)/q² where
`D(θ)=1/(3+θ+u)` and `u=[0;w,overline 2]`. At each proper
convergent on this extension the outward bounds show
`A²−tA+σ/n²<0`, hence the point is not in its rational hole.
The two barriers limit the component radii and remain valid for
larger t (holes shrink). All earlier convergents have smaller
denominator; they cannot belong to the component of p/q by the
definition of its representative. The alternative integer
expansion's other convergent is over 1/2 away, as before
(the new alternate-side distance is <.233). Legendre excludes
nonconvergent holes. Thus all components have representative radii
bounded by the two barriers, and each is strictly shorter than
1/2 on the circle, including q=1. The width bound in units 1/q²
is now .508, but **actual** width is <.5 because q≥2 scales it.

`low_proof.py` independently checks all chart coverage and barrier
hypotheses with exact rational matrix arithmetic; `independent_low.py`
uses only direct reciprocal interval updates with 100-bit square-root
enclosures and conservative products for denominators. Both check:

| uniform bound | rigorous rounded bound |
|---|---:|
| facing radius D, all q | <.265408376/q² |
| facing radius, q≥2 | <.253832532/q² |
| component width W | <.507665064/q² |
| combined radius + width | <.774 |

Use the previous peak center-distance inequality
`dr < D+(B+W e²)r²` with determinant d≥1, r=a/b, e=b/Q≤1,
and D,B the facing radii in units 1/a²,1/b². The new uniform
values D<.266 and B+W<.774 give dr<1/2 for r≤1/2. For r>1/2
and d≥2, `2r>.266+.774r²` at the endpoints of [1/2,1].
For d=1 and r>1/2, a,b are Farey-parent related. The two
smaller-denominator holes of the parent of b force r<.79
as in the previous proof (all β_n n²>.21 for t≤4.32).
Here a≥2 and `r>.254+.774r²` at both ends of [1/2,.79].
Concavity gives these inequalities over whole intervals, so dr<1/2.
Legendre again gives the proper convergent relation; the noncanonical
penultimate alternative has ratio ≥1/2 and is excluded.
The prior proof's finite canonical digit≤3 argument uses the
same upper bound t≤4.32 and is rechecked, independently of the
lower bound: any A≥5 violates the quadratic inequality; an initial
nonterminal 4 is impossible since A<4.08 (or θ=1), initial
terminal 4 gives overlapping denominator-one and -four holes;
for n≥2 a nonterminal 4 violates A<4.38, and a terminal 4 would
give the contradictory parent ratio ≤4/17. To handle the last
point use β_n n²>.228 for n≥2 and β_n n²>.22 for all n,
again exactly checked.

## 2. Preserve the correlation of barrier radius and reverse ratio

Write k for the first extension digit and z for its remaining finite
tail (0 for an empty tail); d is the reduced denominator of z,
S=k+θ+z and dr=1/S. As in the previous theorem the peak requires
`d²(S−DS²)< B+W e²`. Since the actual component is stopped at
the chart-specific barrier, we may use exactly
`D=1/(3+θ+u)`, not the independent extrema of θ and D.
The left side then has the form

```
d² (k+θ+z) (3−k+u−z)/(3+θ+u).
```

The quotient without d² increases with θ and u: its derivatives
are respectively `(3−k+u−z)²/(3+θ+u)²` and
`(k+θ+z)²/(3+θ+u)²`. As a function of z it is concave,
so the exact chartwise minimum over a tail range uses endpoints.
For k≤2,d≥2 we may enclose all finite tails in [0,5/6], and for
k=2,d=1 use z=0. The case k=1,d=1 has S≤2 contrary to dr<1/2.
The independent tests give strict lower bounds 0.882769954
(k=2,d=1), 2.938366499 (k=1,d≥2), and 1.632441868
(k=2,d≥2), all greater than .774. Hence k=3. This is the
alternate independent reconstruction over the whole conjecture interval; no first-digit
assumption is used to prove it.

## 3. Stronger restrictions on the 32 branch near the frontier

For t∈[4.25,4.312], use the earlier independently verified barrier
charts at t=4.25 (provided unchanged in `barriers-4250.json`).
Since k=3 implies b,Q≥3, B+W<.740 is unchanged.
Here the tail z is the value of a finite word w after the first 3.
For k=3 the correlated quotient above is decreasing in z, so
one can use the maximum tail in a prefix cylinder and the minimum
possible denominator d. A continuing canonical finite tail has
all digits ≤3, last digit ≥2, hence is in [1/4,5/6]; its denominator
is at least that of the prefix with digit 2 appended. This covers
both one-digit completions and every longer continuation by the
continuant recurrence.

Two more necessary checks are applied to each chart after the
correlated peak test. Every prior convergent p/n along the extension,
including a, has n<b, so the representative of denominator b
lies outside this previous hole; otherwise its own hole would
intersect a smaller-denominator hole. If A is the sum of next digit,
reverse ratio and remaining fractional part, then necessary
`A²−t A−1/n²≤0` follows from the hole criterion for either sign.
The test at maximum t=4.312 uses an outward lower bound of A
and lower bound of n; if A>t/2 this is conservative by monotonicity.
For a completed finite expansion we additionally test the
nonintersection of the two holes, requiring

```
1/A > beta_n n² + (beta_b b²)(n/b)²,
```

where weakening strictness to ≥ does not alter exclusion. The
uniform weaker constants .22 (n=1) or .228 (n≥2) and .228 (b≥3)
are derived from t≤4.32 in section 1. Distance between these
convergents is exactly 1/(n² A), so using weaker constants and
lower bounds on A and n/b is safe. This terminal-only test
does not discard any actual finite representative.

Starting at w=2, the exact trie to length nine visits 28 nodes.
It separately tests termination at every node with last digit ≥2,
and extensions by all three digits unless the continuing cylinder
is excluded on every chart. All possible finite extensions
of the smaller representative starting 32 are therefore:

* if length ≤10: only 32, 323, 32313, 323132, 3231323,
  323132313, 3231323133, 3231323132,
  323132312, 3231323123, 3231323122;
* if longer than 10: begin 3231323133, 3231323132,
  3231323122, or 3231323121.

Fifteen cylinders were eliminated. In particular the branch
323131 cannot continue. This is a **necessary** condition, not
a sufficient construction of a peak, and other first extensions
starting 31 or the single 3 may remain. For the retained length-10
branches all viable charts have the same barrier tail word
2313231 followed by twos. No claim that this forces eventual
periodicity or proves a spectral gap.

`filtered2.py` uses exact matrices for prior reverse-ratio bounds
and denominator ratios. `independent_filtered.py` independently
updates reciprocal intervals and products, using direct
difference-of-squares instead of the correlated product formula.
It checks all input charts and is byte-identical on the terminal,
open and eliminated word lists. The 293-chart bounds in
section 1 are also independent of this second experiment.

## Reproduce

From this directory with Python 3, assertions enabled:
```sh
python3 -BS low_proof.py | diff -u low-proof.json -
python3 -BS independent_low.py | diff -u independent-low.json -
python3 -BS filtered2.py 4.25 4.312 9 | diff -u filtered2-9.json -
python3 -BS independent_filtered.py 9 | diff -u independent-filtered9.json -
python3 -BS compare.py
```
The barrier table at t=4.1 can be generated with the supplied
discovery script `search.py`: call `run(4100)` and retain first
five fields of each row. Generation is floating point only;
the two exact methods are what validate its use. Table at
4.25 is copied unchanged from the prior peak theorem.
No upstream, figure or interval-registry change.
