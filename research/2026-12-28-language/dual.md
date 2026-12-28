# Two orientations at every rational of denominator at most 300

Let $t$ be any of the 11,508 reduced rationals in $[4.1,4.52]$ of
denominator at most 300. Use $g_t(\epsilon)$ as in
[the grammar theorem](README.md), replacing 4.1 by $t$.
The alphabet may here include 4. We prove, uniformly over this list,
$$
 g_t(\epsilon)\ \gtrsim\
 \frac{\epsilon^{-\theta}}{(1+\log(1/\epsilon))^2},
 \qquad
 \theta=\frac{\log 2}{\log(1124485240415280)}>\frac1{50}.
$$
In particular $g_t(\epsilon)\gtrsim\epsilon^{-1/50}$, and the
language of finite factors of $X_t$ is not context-free. The latter
holds even after restricting to ternary factors, whether they
must extend in the ternary alphabet or may extend in the classical
sublevel. The proof also works with a strict inner condition.
The sharper exponent at 4.1 uses the full equality fiber.

This extends [the finite graph obstruction](../2026-12-25-rational-sublevel/README.md)
in two ways. It uses the larger [rational list](../../theory/verified/2026-12-27-rational-extension/README.md)
and permits arbitrary context-free productions. There is no
extrapolation to untested denominators or conclusion about the
minimum number of rules for selecting just one realization.

## 1. The second orientation

Write $M_w$ for a continued-fraction matrix, $\widetilde w$ for
reversal and $S(z)=t-3-z$. The original data provide outward
stems $U,V$ and paired returns $P_0,Q_0$ and $P_1,Q_1$.
The letter $Q$ here names a word. Write $d(w)$ for its continuant
and $\ell_w=d(w)^{-2}$. In projective coordinates
$$
 T=M_U^{-1} S M_V,\qquad
 M_{P_i}T=T M_{Q_i}.
$$
Use the matrix of the affine reflection for $S$. The new data
provide stems $U',V'$ satisfying
$$
 M_{U'}^{-1} S M_{V'}\sim T^{-t},
$$
where the superscript denotes inverse transpose. Thus
$M_{\widetilde P_i}T^{-t}=T^{-t}M_{\widetilde Q_i}$ by transposition.
For a bit string $w$ use $P_w,Q_w$ for the ordered products, as
digit words. The second relation then uses
$\widetilde{P_w},\widetilde{Q_w}$ in reverse bit order.

An infinite sequence of matched returns after either pair of
stems gives central height exactly $t$. Indeed this holds for
periodic repetitions by conjugacy of the attracting eigenlines
of the two positive matrices, taking a square if necessary.
The stem maps convert the relation into the sum $t-3$.
Approximate an arbitrary sequence by periodic repetitions
of increasing prefixes. Also
$$
 \ell_{P_w}\asymp\ell_{Q_w}
$$
uniformly in $w$. Both norms are comparable to the bottom-right
entry and the matrices are conjugate by a fixed invertible matrix.
The comparison holds for the reversals as well.

[dual.py](dual.py) checks the following facts with integers and
rational arithmetic. It reads the original matched pairs, the
compact replacements on the additional list and [dual.txt](dual.txt).

* The new row `t 0 e f` means
  $U'=U P_0^6 e\widetilde P_0^6$ and
  $V'=V Q_0^6 f\widetilde Q_0^6$. A hyphen is the empty word.
  For $139/31$ and $480/107$ the row `t S h k` gives $U'=h,V'=k$
  directly and uses the single ban `131`. Both orientations and
  all four matrix identities per level are checked anew.
* On each arm from either entry, arbitrary concatenations have
  a strict noncentral guard. For the five bans
  `131 2132 2312 2313 3132` the bulk radius is 2, for `131`
  it is 1. Every center 3 in a legal bulk window is bounded by
  the rational maximum over all such windows with exterior
  $[5/19,19/24]$. The script verifies invariance of this hull.
  No ban can end beyond the stem, by a direct walk on all
  reachable suffixes. Since the stem length is at least the
  radius and the shortest ban is longer than the radius,
  every 3 beyond it has a legal bulk window. Every reachable
  suffix can be continued with at most two digits and then 2s
  indefinitely, preserving this condition.
* For each 3 in the stems either its bulk window within the
  fixed central block suffices, or we evaluate both arms out
  to the ends of the stems and through all possible first
  four appended digits, independently. The two arms may use
  different choices after those stems. Digits 1 and 2 have
  height below 4. The common guard margin in
  [the replay](dual.json) is at least $19/12900$.
* Both $P_0P_1\ne P_1P_0$ and $Q_0Q_1\ne Q_1Q_0$, and the
  first letters of $P_0,P_1$ differ. If $c,d$ are the bottom
  entries of a matrix, the maximum row sum is $c+d$. The
  product of these norms for $P_0,P_1$ never exceeds
  $C=1124485240415280<2^{50}$.

## 2. Two neighboring marks with independent exterior changes

For $n\ge1$ let $w$ run through all strings with $n$ zeros and
$n$ ones. Then $\ell_{Q_w}\gtrsim C^{-2n}$ by the norm bound.
The words $Q_w$ all have the same number of digits and are
distinct. Indeed the $P_w$ are distinct by the initial-letter
test, and equality of two $Q_w$ matrices would imply equality
of the corresponding $P_w$ matrices. Distinct digit words of
the same length have disjoint fractional images of the invariant
hull. The reversal words are distinct too.

Introduce long **fixed** buffers of zero bits, using the bit
blocks
$$
 H=0^a X 0^b,\qquad J=0^b Y 0^a,\qquad X,Y\in\{01,10\}.
$$
Here $a,b$ will be large positive even integers independent of
$n$. In the bilateral word, write the following digits between
the two marked 3s, from left to right:
$$
 V Q_H Q_w Q_J\widetilde{V'}.
$$
The exterior at the left mark, read outward, begins with
$U P_H P_w P_{0^b}P_{Y'}P_{0^a}$, followed by a legal pad and
then all 2s. Here $Y'$ is the other choice of the two bits.
The exterior at the right mark begins with
$$
 U'\widetilde{P_J}\widetilde{P_w}
       \widetilde{P_{0^b}}\widetilde{P_{X'}}\widetilde{P_{0^a}},
$$
where $X'$ is the other choice for $X$. Use a legal pad and
then all 2s on this arm too. All sites except the two marks
satisfy the strict guard. Interior returns are read legally
in both directions. Every bulk window beyond a stem is covered
by at least one of the two readings, since the central product
is long. The first four appended digits for every stem are
available inside the fixed buffers.

Here are details on the signs and constants. At the left mark
compare with the exact matched expansion with bits $H w J$
followed by all zero bits. The swap $Y\to Y'$ can be made to
**decrease** the exterior fraction, by choosing $Y$ according
to the parity before the differing block. The two possible
blocks have distinct words of the same length. Their images
are strictly separated, even allowing all exteriors on four
digits in $J_4=[1/5,5/6]$. The order depends only on the parity
of the common prefix and their own first mismatch. At the right
mark choose $X$ in exactly the same way with the two reversed
blocks. These choices are independent: neither parity depends
on the order of the two bits in the other block. The parities
depend at most on $n\bmod 2$. Thus we may use a fixed choice
for all $w$ at each $n$.

Let $L=\ell_{VQ_H}$ at the left mark. The decrease is between
constant multiples of
$$
 L\,\ell_{Q_w}\,\ell_{Q_{0^b}}.
 \tag{1}
$$
Use the prefix derivative bounds, the fixed separation and
the uniform conjugacy comparison for each product. The actual
interior differs from the exact one only after $Q_J$ and the
error is at most
$C_1 L\ell_{Q_w}\ell_{Q_{0^b}}\ell_{Q_{0^a}}$.
At the right mark the same estimates hold with
$L=\ell_{V'\widetilde{Q_J}}$. Constants can be taken independent
of $a,b,n$ since only boundedly many products are joined. Choose
$a$ large enough to keep the net deficits positive and comparable
to (1). All comparisons hold under arbitrary completion on four
digits after the retained exterior blocks. The actual all-2
padding is used to certify the guard, not for determining
the signs at the two marks.

## 3. Counting rules

Apply the [two-terminal transformation](lower.md#3-grammar-interchanges),
using the fixed left block $\widetilde U\,3\,V Q_H$ and right
block $Q_J\widetilde{V'}\,3\,U'$. This leaves precisely $Q_w$
between the two new terminals. The transformation has cost bounded
independently of $n$ since there are only two parities. Retain the
finite word through the exterior pads.

In each accepting parse record the binary production at the
lowest common ancestor of the new terminals and the position of
its cut within $Q_w$. Suppose two distinct strings give the same
record. If their suffixes after the cut differ, swap the right
subtrees. In one of the two words the fractional arm at the
left mark increases by at least
$$
 c L\ell_{Q_w}.
$$
Indeed the first changed digit is within $Q_w$, so separation
after the common prefix gives this bound for the particular
word whose fraction increases. The two cuts have the same
position. The direction of comparison is fixed by the first
changed digit, irrespective of any later digits. If the suffixes
coincide, interchange the left subtrees and apply the same
argument from the right. These increases dominate (1) upon
fixing $b$ sufficiently large. The earlier comparison was uniform
in completions, so the increased height is forced above $t$
by a fixed positive multiple of $C^{-2n}$ for **every** completion.
Digits larger than 4 are already impossible in the outer shift
for small $\epsilon$.

Thus for some $c_0>0$, whenever $\epsilon<c_0 C^{-2n}$ all
original words must be admitted, but a shared record would
admit a word that cannot be extended in $X_{t+\epsilon}$.
The number of possible cut positions per rule is $O(n)$.
The number of input words is $\binom{2n}n\ge4^n/(2n+1)$.
Taking the largest such integer $n$ proves the displayed bound.
All constants may be taken uniform over the finite list. No
estimate on the effective onset of the asymptotics is intended.
