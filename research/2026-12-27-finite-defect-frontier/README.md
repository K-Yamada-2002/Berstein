# Short ternary defects with binary exteriors at the 4.3118 frontier

27 December 2026 JST. Baseline main `dbf9314fea862b1a4e91f3987b9f0fe8dc0c4102`.
This is a restricted-model obstruction and two new common spectral
points, **not a gap in either classical spectrum, nor an interval
extension**. It investigates whether very short finite ternary defects
in a binary background are enough near the frontier.

Let $C_2=\{[0;a_1,a_2,\ldots]:a_i\in\{1,2\}\}$. For $r\geq 1$ define
$E_r$ to consist of all marked central heights $3+x+y$ at a central
3 in bilateral ternary words whose other digits 3 occur only within
distance $r$ from the center, with **at least one** such other digit 3.
There is no requirement in $E_r$ that the center attain the Markov
maximum. Let $F_r\subset E_r$ be the subset where it does attain that
maximum.

## 1. Exact radius-four obstruction

The interval

```
(a,b) = ((8076578-2746 sqrt(3))/1872133,
         (10455+43 sqrt(3))/2442)
      = (4.311564289760618429861539555334062737...,
         4.311825628470705046528124567028973182...)
```

is a **maximal gap of the restricted set $E_4$**. Both endpoints in
fact belong to $F_4\cap L\cap M$. In particular this excludes all
finite ternary defects of radius at most four with an additional 3
as explanations of a whole neighborhood containing the current lower
reach $B_*$ and proposed stronger guard $4.31174415261938$. The
single-central-3 model $3+C_2+C_2$ is different, as are defects with
additional 3s farther away.

The proof is finite. Each outward arm has a length-four ternary prefix
followed by a binary tail. The binary extremal tails are
$(\sqrt3-1)/2$ and $\sqrt3-1$, realized respectively by repeating
21 and 12. After reading three further binary digits each arm lies in
the exact hull of one of $3^4 2^3=648$ cylinders. Exactly 128 of
these prefixes contain no 3. Take all ordered pairs of the 648 hulls
except the 128² both-binary pairs. Each corresponding sum hull is
either at or below $a$, or at or above $b$.

The independent matrix audit `audit_radius4.py` checks all **403,520**
pairs: 370,632 below and 32,888 above. It first evaluates rationalized
quadratic extremal values using integer reciprocal matrices, then
scaled square-root brackets at denominator $2^{100}$; four possible
ties are resolved by exact quadratic integer sign comparisons.
The pairs attaining the endpoints (up to reflection, outward arms
written from center away) are:

| Endpoint | Left prefix | Right prefix | Remaining tails |
|---|---|---|---|
| $a$ | 1111112 | 1231221 | alternating 21 on each arm |
| $b$ | 1111112 | 1231112 | alternating 12 on each arm |

The length-seven arm maps are decreasing, explaining the extremizer
choice. Both pairs have the same central finite marker
`1111|3|1231` (written left to right). For *all* binary continuation
tails, the marker's central height is at least $3797/882>4.30$;
the only other 3 has height at most $3797/924<4.20$, by reciprocal
recurrence starting with the broader rational binary-tail bounds
[1/3,3/4]. Every other digit is at most 2 and has height <4.
Thus the endpoint constructions realize their Markov maxima.

For Lagrange membership one may use the finite-defect return criterion
in [verified finite-defect return criterion](../../theory/verified/finite-defects-and-returns.md), with the full
binary shift as transitive low background. Equivalently concatenate
longer copies of the finite center and its binary buffers separated by
binary words; all late 3s occur in copies agreeing on radii tending
to infinity with the original bilateral word. Their central heights
tend to the given maximum and all other positions remain uniformly
below it. This gives the same limsup. The attained endpoints and
complete all-pair exclusion prove the *maximal* model gap. A previous
global periodic point 4.3116677321378263... and the verified continuous
interval cross this gap, so it is emphatically not a gap of L or M.

## 2. Radius-five obstruction near the proposed stronger guard

$F_5\cap[4.311743,4.311746]$ is empty. Unlike the radius-four result, this uses the requirement
that no other 3 has a larger height than the center. We certify the
entire window, not merely the rational guard value.

The independent rational-matrix test `audit_r5.py` checks all
$3^{10}-2^{10}=58,025$ eligible ordered length-five prefix pairs.
For each pair it encloses each binary exterior by a rational bracket
of the binary extremal interval, and tests central-height inclusion.
There are eight initial pairs intersecting the test window. It
subdivides by appending one binary digit on one arm, covering all
possible continuations; choice is based only on prefix length. A node
is removed only when its central-height enclosure is disjoint from the
closed window, or when a noncentral 3 in its actual finite word has a
strict lower bound exceeding the window's upper endpoint. All such
noncentral heights are bounded using the finite prefix and suffix up
to the binary exteriors. The 238 visited nodes give 115 central
disjoint leaves and eight noncentral lower-guard leaves. No undecided
nodes, maximum prefix length 11. This does not exclude the single-3
binary model, and is not a maximal-gap assertion.

## 3. Positive controls: the next radii do escape

Two explicit finite words padded with infinite 2s on both ends defeat
the relevant restricted exclusions at the next radius. Independent
integer matrix certificate `audit_escapes.py` checks every 3 and the
strict comparison to the target; all other positions have height <4.
As above, low binary background and the return criterion give $L\cap M$.

| Radius | Height | Relation |
|---|---|---|
| 5 | 4.3118015905030852701404493945573151255... | less than $B_*$, by <1e-13 |
| 6 | 4.3117441526194394361928012418117968502... | above rational 4.31174415261938 by <1e-13, within radius-five excluded window |

The outward prefixes, followed by all-2 tails, are:

```
r=5: 121331211222211211221 |3| 11212121221112121221212
r=6: 1211231121211122221112 |3| 1123121111122122221111
```

Here the first string is written center-outward (reverse it to get
the bilateral word in physical order). The highest noncentral heights
are separately bounded by 4.004294 and 4.114485 respectively. The
radius-five witness is independently compared to the exact algebraic $B_*$ from the main active-run-obstruction proof; it lies strictly below the latest algebraic lower
reach (the gap to that reach is about 8.3e-14), and radius six shows
the guard neighborhood can be attained by a defect with one further
position. These results do not imply any positive interval or global
gap, only that increasingly complex finite defects genuinely add
points in these narrow local models.

## Reproduce

```sh
python3 -BS nonbinary_gap.py 4.311801590503168318 4 3 | diff -u radius4-gap-B.json -
python3 -BS audit_radius4.py | diff -u radius4-audit.json -
python3 -BS - <<'PY'
from audit_r5 import *
z=run(F('4.311743'),F('4.311746'));assert z['closed']
print(json.dumps(z,indent=2))
PY
# compare with radius5-audit.json
python3 -BS audit_escapes.py | diff -u escapes-audit.json -
```

`binary_gap.py` and `nonbinary_gap.py` reproduce the discovery using
rational arithmetic in Q(sqrt(3)); `short_marker.py` provides the
alternative width-based exploration near the guard; `find_escape.py`
uses that search to find padded witnesses, not trusted by the proof.
All independent audits use only standard-library exact arithmetic.
No registry or figure changes.
