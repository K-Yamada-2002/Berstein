# Arithmetic restrictions on exact constant-tail values, and short high-denominator witnesses

31 December 2026. Base main
`9e90aac272dc7edb2042875b62eaced861c62c2d`.

This distinguishes two very different roles of finite words padded
by infinite strings of 2s: they give dense finite approximations to
the dimension-growth support S, but they cannot attain many of its
rational levels **exactly**, no matter how long or complex the finite
word is. We also give explicit rational values of very large
denominator which do admit short such witnesses.

## 1. A denominator obstruction at every finite defect radius

Write $r_k=[0;\overline k]$, so $r_k^2+kr_k-1=0$.
For any finite positive-digit word $w$, the matrix
$$
C_w=\begin{pmatrix}a&b\\c&d\end{pmatrix}
=\prod_{j\in w}\begin{pmatrix}0&1\\1&j\end{pmatrix}
$$
is integral unimodular; the empty word is allowed. Define
$$
 N_k(c,d)=(cr_k+d)(cr_k'+d)=d^2-kcd-c^2,
$$
where $r_k'=-k-r_k$ is the other root. Both denominators
in this expression are nonzero: $r_k,r_k'$ are irrational
and $c,d$ are coprime integers with $d>0$.

Rationalizing gives the exact identity
$$
 F_w(r_k)=\frac{-ac-kbc+bd}{N_k(c,d)}
            +\frac{ad-bc}{N_k(c,d)}r_k.
$$
In particular the coefficient of $r_k$ is nonzero, because
$ad-bc=\pm1$. For $k=2$, $r_2=\sqrt2-1$; the coefficient
of $\sqrt2$ is the same nonzero number.

If two such tails $F_u(r_k),F_v(r_k)$ have a rational sum $s$,
the irrational coefficients must cancel. Because both numerators
are ±1, their norm denominators have equal absolute value:
$$
 |N_k(c_u,d_u)|=|N_k(c_v,d_v)|=N.
$$
The reduced denominator of $s$ therefore divides $N$.
The reduced denominator of any marked rational Perron height
$t=a_0+s$, with integer central digit $a_0$, equals that of $s$.

Now $\gcd(c,d)=1$ by unimodularity. Hence for an odd prime $p$
such that $p\mid N_k(c,d)$, one has $c\not\equiv0\pmod p$
(otherwise $d^2\equiv0\pmod p$, contradicting primitivity).
Thus $d/c$ modulo $p$ is a root of $X^2-kX-1$, so
$k^2+4$ must be a square modulo $p$, possibly zero.

Two particular consequences:

* For $k=2$, $N_2=(d-c)^2-2c^2$.
  No odd prime $p\equiv3,5\pmod8$ divides this primitive norm:
  2 is a nonsquare for those primes, while $p\mid c$ is impossible.
  Also $v_2(N_2)\le1$. Indeed if $c,d$ have different parity
  the norm is odd; if both are odd, then $d-c$ is even and
  $N_2\equiv2\pmod4$. Therefore **any rational exact
  all-2-padded height has denominator dividing an integer whose
  only odd prime factors are 1 or 7 mod 8 and whose 2-adic
  valuation is at most 1.**
* For odd $k$, the primitive norm is always odd: for each of
  the three nonzero parity pairs $(c,d)\bmod2$,
  $d^2-cd-c^2=1\bmod2$. Thus any rational exact all-1-padded
  or all-3-padded height has odd denominator.

If the two outward tails are eventually constant with **different**
digits $k,\ell\in\{1,2,3\}$, then they belong respectively
to two distinct real quadratic fields among
$\mathbb Q(\sqrt5),\mathbb Q(\sqrt2),\mathbb Q(\sqrt{13})$.
The displayed nonzero irrational coefficients show neither
tail is rational. The intersection of distinct quadratic fields
is exactly $\mathbb Q$, since an intermediate field of a
degree-two extension is either the whole extension or the base.
A rational sum would put each tail in that intersection, a
contradiction. This rules out rational sums in the mixed-constant
case as well.

### The analogous obstruction for a fixed periodic tail

The same argument applies to two outward tails eventually equal
to a fixed quadratic continued-fraction tail $r$ (possibly a
nonconstant periodic tail), whose primitive integer polynomial is
$A r^2+B r+C=0$. With unimodular word matrix as above, set
$Q_r(c,d)=Cc^2-Bcd+Ad^2$. Then
$$
 F_w(r)=\frac{Cac-Bbc+Abd}{Q_r(c,d)}
             +\frac{A(ad-bc)}{Q_r(c,d)}r.
$$
The coefficient is again nonzero. A rational sum of two such
values has denominator dividing the common absolute norm
$|Q_r(c,d)|$. If an odd prime p has discriminant
$\Delta=B^2-4AC$ a nonsquare modulo p, the primitive norm
cannot be divisible by p: p cannot divide A because then
$\Delta\equiv B^2$, and p dividing c would also force p dividing d.
Otherwise a zero of the norm gives a root of its quadratic over
$\mathbb F_p$, contrary to the nonsquare discriminant.
This specifies an arithmetic restriction associated with each
fixed eventual-periodic tail. It does not exclude combinations
of different periodic-tail orbits in the same quadratic field.

### Application to the newly proved rational fiber

Consider any bilateral sequence whose two far tails are constant
(possibly different) on digits 1,2,3. Its limiting remote heights
are $\sqrt{k^2+4},\sqrt{\ell^2+4}<4$. If its Markov value is
$t>4$, then it attains that value at a position in a finite
central block: the heights outside a sufficiently large finite
window are bounded strictly below $t$. At that position
the digit $a_0$ is an integer and the two outward tails have
exactly the form just analyzed, regardless of the length or
contents of the finite block.

In particular
$$
 t=\frac{41001}{10000}=4.1001,\qquad
 s=t-3=\frac{11001}{10000}
$$
has denominator $10000=2^4\cdot5^4$, the same for $t$ and $s$.
Neither same-tail possibility can occur: the odd-$k$ norms
are odd, and the $k=2$ norm cannot contain odd prime 5
(or 2-adic valuation 4). Mixed constant tails are also excluded.

Consequently **no bilateral word eventually constant on both
ends with constants in $\{1,2,3\}$ has Markov value 4.1001**,
regardless of defect radius. This is an exact restricted-model
obstruction, not a classical spectral gap. Indeed the
[separate paired-return proof](../2026-12-31-rational-41001/README.md)
proves 4.1001 itself in S⊂L∩M, with points of S arbitrarily close
strictly on either side. Its witnesses use nonconstant infinite
periodic/return tails. The same denominator obstruction applies
to the marked rational $4.1=41/10$; the remote-height argument
also works at $t=4.1$, since its remote heights are still <4.

This explains concretely why the theorem that S is the closure of
all-2 padded finite maxima does **not** imply that every rational
point of S itself is such a maximum. No finite defect radius,
even if allowed to grow without bound, resolves this exact
arithmetic obstruction. Arbitrarily close finite padded values
are fully consistent with it.

## 2. Positive high-denominator constant-tail examples

The obstruction is necessary, not sufficient. Conversely many
large denominators satisfying it are realizable with quite short
finite words. Use the ordinary safe language avoiding
`131,2132,2312,2313,3132`, with the first two outward digits
binary and the words legally continued by all 2s.

For each enumerated word $w$, compute $N_2$ and the determinant
$\epsilon=\pm1$. Its irrational coefficient is
$\epsilon/N_2=1/(\epsilon N_2)$. Therefore hashing by the signed
integer $\epsilon N_2$ and matching against its negative gives
an inexpensive exact search for rational sums. The search is
not a heuristic approximate collision on floating point heights.
We do not need or claim a completeness result for all words of
these lengths or all rational values in this range.

The independent audit uses direct reciprocal folds with rational
pairs in $\mathbb Q(\sqrt2)$, rather than the discovery's norm
formula. It checks exact coefficient cancellation and rational
value for each logged pair, confirms the first two digits are
binary, verifies the whole arm and its all-2 continuation avoid
the five bans, and enumerates all 60 legal radius-two windows
at noncentral 3s. The exact upper bound of those heights is
$139957/34155<4.097702$. Every other noncentral digit is at most
2 and has height <4. All the recorded rational central values
are above the guard and lie in (4.082,4.52173), hence each is an
actual finite all-2 padded maximum.

By the [support theorem](../../theory/verified/2026-12-28-component-refinement/mesh-support.md)
every such maximum lies in S⊂L₃∩M₃. One may also prove both
spectral memberships directly by the [finite-defect return criterion](../../theory/verified/finite-defects-and-returns.md).

Moreover each recorded point is a **two-sided accumulation point
of S and of L∩M**: replace a single 2 at an increasingly distant
location in one unmarked all-2 tail by 1, then continue with all
2s. The changed digit is beyond the last original 3 by more than
the maximum forbidden length; no forbidden word can be newly
created because all forbidden words contain a 3. The ordinary
guard remains unchanged. The first difference in the continued
fraction is now 1 instead of 2, so its change in value is strictly
positive at odd positions and strictly negative at even positions,
and its magnitude tends to zero by uniform CF contraction. For
sufficiently distant changes the central height is still above
the guard. These new finite padded maxima give the desired distinct
values on both sides; they do not assert a positive-dimensional
*exact* fiber at each rational point.

### Scope of the new computation

The search at maximum literal arm length 13 over [4.1,4.1261]
visits 462,428 prefixes, retaining 264,064 candidates. It outputs
94 certified pairs, 80 different rational values, of which 58 have
denominator >10^6. The largest denominator is 25,818,071:

    t = 106466266/25818071 = 4.123711101421946...
    left  = 222332121223
    right = 1223212322113

Both tails are read outward from the distinguished central 3
and then continue with infinite strings of 2s.

All certificates refer only to existing word maps and common
spectral points, not any new interval or arithmetic claim about
all possible rational levels.


The broader search at maximum literal arm length 15 over
[4.1,4.31135] visits 3,500,116 prefixes, retaining 1,998,714
candidates. The independent audit verifies all 69,639 returned
pairs, yielding **68,880 distinct rational values**, of which
68,131 have denominator >10^6. The largest denominator is
24,102,858,930,487:

    t = 99580549709547/24102858930487 = 4.131482908178601...
    left  = 113333333333331
    right = 113333333333323

Both arms have just 15 digits before their all-2 tails.
The [independent denominator audit](arithmetic-audit.json) also
verifies that every logged denominator divides the absolute norm
on both arms, using integer continuants. It checks the necessary
parity and mod-8 restriction and factors the maximum denominator
as a concrete control.

These are many individual rational points, not a claim about every
rational up to any denominator bound. They also remain strictly
below the main connected interval's then-current left endpoint
4.311350055452570359.

## 3. A simple infinite family of unbounded exact denominators

The largest-denominator example above has an especially simple
structure. In fact extensive searching is unnecessary for proving
the existence of arbitrarily large rational denominators in this
model. Let $r=\sqrt2-1$. Direct computation gives
$$
 F_{31}(r)=x=\frac{6-\sqrt2}{17},\qquad
 F_{23}(r)=y=\frac{6+\sqrt2}{17}.
$$
They are algebraic conjugates; $x+y=12/17$ and $xy=2/17$.
For every finite common prefix $w$, the two images
$F_w(x),F_w(y)$ are likewise conjugates and their sum is rational.

In particular set $w_n=11\,3^n$, for integer $n\ge1$, and
$$
 t_n=3+F_{w_n}(x)+F_{w_n}(y).
$$
The two outward words are $11\,3^{n+1}1$ and $11\,3^n23$,
followed by infinite strings of 2s. For every $n\ge1$, neither
contains any of the five ordinary forbidden factors. Indeed
both start 11, the interiors of their 3-runs contain no 1 or 2,
the left run has length at least two and is followed by 12∞,
and the right run is followed by 232∞. None of these interfaces,
including the n=1 case, contains one of the five banned factors.
Every noncentral 3 has its radius-two window entirely in a legal
arm and hence height at most $139957/34155$, by the same finite
guard proof as above.

For the central height, $x,y\in J=[5/19,19/24]$.
After at least one iterate of $F_3$ both are in
$[5/19,19/62]$, since $F_3(J)$ lies inside it and J is invariant.
The map $F_{11}(z)=(1+z)/(2+z)$ is increasing, and maps this smaller
interval to $[24/43,81/143]$. Thus uniformly
$$
 3+48/43\le t_n\le3+162/143,
 \qquad 4.116<t_n<4.133.
$$
The center is strictly above the noncentral guard, so each $t_n$
is itself an all-2 padded finite maximum in S⊂L∩M.

### Exact reduced denominators

Write $C_{w_n}=\begin{pmatrix}a&b\\c&d\end{pmatrix}$.
The transformed conjugates are roots of
$$
 17(dz-b)^2-12(dz-b)(a-cz)+2(a-cz)^2=0.
$$
The leading coefficient is $A=2c^2+12cd+17d^2$, the negative
linear coefficient is $B=4ac+12(ad+bc)+34bd$, and the constant
coefficient is $C=2a^2+12ab+17b^2$.
The determinant-±1 homogeneous binary-form substitution preserves
the discriminant, so $B^2-4AC=8$. Hence
$$
 t_n=3+\frac BA.
$$
No odd prime can divide both A and B, since it would divide the
discriminant 8. If d is odd, A is odd and gcd(A,B)=1. If d is even,
c is odd by unimodularity and A≡2 mod 4; B is even, so gcd(A,B)=2
exactly. Thus the exact denominator of $t_n$ is A if d is odd and
A/2 otherwise. Starting with $C_{11}$ gives $d=2$; each added
digit 3 changes $d$ to $c+3d\ge3d$. Consequently
$$
 \operatorname{den}(t_n)\ge A/2\ge\frac{17}{2}d^2
                          \ge34\,9^n.
$$
This proves unbounded (indeed exponentially growing) denominators
in the common spectra and S using short explicit defects.
The case n=11 is exactly the maximum-denominator example in the
bounded computation. The independent audit checks n=1,…,50 as
controls, but the proof is uniform in n.

### Explicit irrational limit and both approach directions

Since $F_3$ contracts to its positive fixed point
$p=(\sqrt{13}-3)/2$, we have
$$
 t_n\longrightarrow3+2F_{11}(p)
       =3+2\frac{\sqrt{13}-1}{\sqrt{13}+1}
       =\frac{16-\sqrt{13}}3.
$$
The sequence also alternates around this limit. Let $p'=-3-p$,
$h(z)=(z-p)/(z-p')$, and $\lambda=-p^2$. The elementary fixed-point
identity gives $h(F_3(z))=\lambda h(z)$. The exact rational square-root
brackets in the independent arithmetic audit give
$$
 -.01<h(x)<0,\qquad .03<h(y)<.04.
$$
With $A_0=(p-p')/(2+p)^2>0$, $B_0=(2+p')/(2+p)$ (absolute
value <1), direct substitution into $F_{11}$ gives
$$
 t_n-\frac{16-\sqrt{13}}3
   = A_0\lambda^n \,
 \frac{h(x)+h(y)-2B_0\lambda^n h(x)h(y)}
 {(1-B_0\lambda^n h(x))(1-B_0\lambda^n h(y))}.
$$
The two denominator factors are positive, and the numerator is
strictly positive: the first two terms sum to >.02, whereas
the last term has absolute value <.0008. Hence the sign is
$(-1)^n$. These are explicit rational members of S approaching
this irrational limit from both sides. This is still a sequence
of values, not an interval assertion.

### A flexible trace approximation on the guarded diagonal

The conjugate-pair construction also gives rational approximations
of unbounded denominator to an entire diagonal Cantor subset, not
just the preceding periodic limit. Let z be any ternary continued
fraction whose digit word begins with two binary digits and avoids
the five ordinary bans. Suppose $3+2z$ belongs to
$(139957/34155,\,4.52173)$. For each increasing finite prefix w
of its digit word, append a legal word of length at most one and
then 2222 to make a legal all-2 end. Such a pad exists at each
ordinary suffix-automaton state: use 3 after state 213 or 313,
use 1 after state 231, and no extra digit after any other
state. Appending 1133 after the 2222 block, and then either 31
or 23 followed by infinite 2s, is legal for both choices.
This is a finite boundary check, since the bans have length at most
four, independently reproduced in the arithmetic audit.

The two completed arms share the whole prefix $w\,\text{pad}\,22221133$
before their conjugate suffixes. Their central sum is a rational
trace as in the proof above. As $|w|\to\infty$, both arm values
tend to z by uniform cylinder contraction, so their rational
central values tend to $3+2z$. For sufficiently large $|w|$
the central height is in the support range and above the ordinary
guard, hence is an exact finite all-2 maximum in S. Its reduced
denominator is again $A/\gcd(A,B)\ge17d^2/2$, with d the common
prefix continuant, and tends to infinity. Thus **every such
diagonal height is approached by rational finite padded maxima of
unbounded denominators**. This is a statement about a diagonal
subset of the sumset, not a rational-density theorem for all of S
or an assertion that the diagonal subset contains an interval.

### Two other constant backgrounds (optional companion families)

There are parallel elementary conjugate pairs at the other two
constant CF backgrounds:
$$
\begin{aligned}
 F_3(r_1)&=(5-\sqrt5)/10,&F_{12}(r_1)&=(5+\sqrt5)/10,\\
 F_{21}(r_3)&=(13-\sqrt{13})/26,&F_{111}(r_3)&=(13+\sqrt{13})/26.
\end{aligned}
$$
Prepend the same $w_n=11\,3^n$ with $n\ge2$ on both sides
of either pair and continue with the indicated constant digit.
The interfaces of both pairs are legal for every $n\ge2$:
after the common 3-run, their finite suffixes are 3 or 12
(continued by 1s), and 21 or 111 (continued by 3s).
The $n=1$ exception for some suffixes is avoided deliberately.
The same uniform central rectangle and noncentral guard apply.
After truncating each sufficiently long constant tail there is
an immediate legal all-2 continuation (last-three windows
111 or 333 allow it), so the corresponding finite all-2 padded
maxima approach the marked value. These companion rational
families therefore also lie in S⊂L∩M, although their exact
marked witnesses are not all-2 padded.

Their conjugate-pair polynomials are respectively
$5z^2-5z+1$ (discriminant 5) and $13z^2-13z+3$
(discriminant 13). The transformed leading coefficients are
$c^2+5cd+5d^2$ and $3c^2+13cd+13d^2$.
The gcd of each transformed leading and linear coefficient
divides the corresponding prime discriminant (never its square,
since the discriminant itself has valuation 1).
Thus their exact rational denominators are also unbounded,
at least $d^2\ge4\,9^n$. Both converge to the same irrational
limit $(16-\sqrt{13})/3$. This illustrates how different
fixed constant background fields have different achievable
rational denominator restrictions.

## Replay

The positive word certificates and both independent audit receipts
are included. The larger JSONL is compressed deterministically
with gzip -n -9; its uncompressed SHA256 is
`416c906d569a7ff1fa7b70fb18716521fdc4739f5686a4df5d0f0a2ab9d9cd6d`.
The compressed certificate is about 1.5 MB.

```sh
sha256sum -c parts.sha256
cat points15.jsonl.gz.part-* > points15.jsonl.gz
python3 -BS audit.py points13.jsonl 4.1 4.1261 | diff -u audit13.json -
python3 -BS audit.py points15.jsonl.gz 4.1 4.31135 | diff -u audit15.json -
python3 -BS arithmetic_audit.py points15.jsonl.gz | diff -u arithmetic-audit.json -
gzip -dc points15.jsonl.gz | sha256sum
sha256sum -c SHA256SUMS
# Optional full exact collision discovery:
python3 -BS search.py 13 4.1 4.1261 > regenerated13.jsonl
cmp regenerated13.jsonl points13.jsonl
python3 -BS search.py 15 4.1 4.31135 > regenerated15.jsonl
sha256sum regenerated15.jsonl
```

The independent arithmetic checker additionally compares the general
constant-tail norm formula against direct reciprocal folds for all
ternary words of length 0–8, for each k=1,2,3; tests primitive rows
with c,d at most 256; and confirms the explicit family formula,
discriminant, exact reduced denominators and alternating approach
for n=1,…,50. These finite controls do not replace the uniform
analytical arguments.

No figure, registry, upstream, or Lean changes.
