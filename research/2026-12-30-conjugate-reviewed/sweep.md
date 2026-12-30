# Classification by the leading coefficient of the height

**Result.** Consider all words with maximum $b$ satisfying the
following conditions.

* $4.1\le b\le4.32$ is a quadratic irrational of nonzero trace.
  Its primitive integral minimal polynomial has positive leading
  coefficient $A_b\le512$.
* There are two positions attaining $b$ and both exterior arms
  there are eventually periodic.

There are exactly **349 words up to translation and reversal**,
with **347 distinct maxima**, all in $L_3\cap M_3$. Each maximum
is a point of positive lower density from both sides for
$L_3\cap M_3$, also for the support of variation of arm dimension
in this range. The density assertion uses a separate
[analytic input](density.md).

Consequently, if $(a,b)$ is a gap of the full Markov spectrum
with $4<a<b$, $4.1\le b\le4.32$ and $b$ quadratic irrational
of leading coefficient at most 512, no finite-marker word at
$b$ has a tie. Indeed the [arithmetic argument](arithmetic.md)
gives the quadratic arms and positive trace. When $b$ is outside
$L$ the exclusion applies to all witnesses. The same exclusion
holds at a **left** endpoint in this height and coefficient range
with nonzero trace by the
[left endpoint theorem](../../theory/verified/gap-endpoint-fibers.md).
It does not exclude single maxima or address a purely periodic
witness of trace zero.

The [list](maxima.txt) gives $\lfloor10^{18} b\rfloor$, the
three primitive coefficients $A,B,C$ and the choice of sign in
$(-B\pm\sqrt{B^2-4AC})/(2A)$, followed by the outward head and
period on the left, the word strictly between the two 3s, and
the outward head and period on the right. A dot is an empty word.
The four remaining columns specify cuts and exits in the order
left decrease, left increase, right decrease, right increase.
See below for their use.

## A divisor bound before the height is known

Use $U,s,\sigma,Z,l,n,\mu$ of [the tie calculation](arithmetic.md#two-peaks),
writing the primitive polynomial of $Z$ as $lX^2-tX+n$.
Here $t$ is a temporary integer. The digits must all be at most
3 since even a 4 with all digits $\le4$ has height at least
$4+2/5$. Both peaks have digit 3, since a digit $\le2$ has
height below 4. In particular $3<U<5$. Both quadratic roots are tested.

Write $A=A_b$, and $AX^2+B X+C$ for the primitive polynomial of
$b$. We have $\mu=\sigma l/n$, $n\ne0$, $|n|\ne l$.
Let $h=A/(l|n|)$, a positive integer by (2). The product
calculation there gives a primitive polynomial of $sb$, up to
overall sign, with coefficients
$$
             ln,\quad -t(n+\sigma l),\quad
                        c=(l-\sigma n)^2+\sigma t^2.
$$
Substituting $sX$ and removing the content gives the polynomial
of $b$. That content is
$$
            g=\gcd(s^2,s t(n+\sigma l),c),\qquad h=s^2/g .       \tag{14}
$$
Indeed replacing $s^2$ in this gcd by $lns^2$ cannot change it.
A prime factor making the gcd larger would divide $ln$, the
middle coefficient before substitution, and $c$, contradicting
primitivity.

In addition, taking the norm of the first equation of (3)
and using the second gives
$$
 \left(\frac{h(n^2-l^2)}s\right)^2
           = h\,\operatorname{sgn}(n)(n+\sigma l)^2 C-\sigma B^2 .
$$
A rational number whose square is integral is itself integral.
We therefore have
$$
      s\mid h\,|n^2-l^2|,\qquad
      s\le h\,|n^2-l^2|< A^2 .                                  \tag{15}
$$
For the last inequality use $h(l|n|)^2\ge h\max(l^2,n^2)$.
There is no cutoff coming from a chosen search depth.

## Exhaustive integer enumeration

[enumerate.cpp](enumerate.cpp) runs independently for each sign.

* Take $1\le l,\ 1\le |n|,\ 1\le h$ with $h l|n|\le512$.
  A negative $n$ can occur only for $\sigma=1$ and $n>-l$.
  Indeed each limiting period has maximum strictly below $b$,
  since periodic maxima have zero trace. The single-arm
  comparison in (1) thus gives $D_x<b$ without assuming any gap.
  Hence $U'=U-D_x>U-b=-\sigma/(s^2 U)$, so $n/l>-\sigma$.
  Some extra positive cases are allowed. Take all divisors in
  (15) and check $h\mid s^2$.
* Since $Z=sU$ and $t=l Z+n/Z$, the inclusive bounds
  $3sl-\lfloor l/(3s)\rfloor-1$ and
  $5sl+\lfloor |n|/(3s)\rfloor+1$ suffice.
  Require $s\mid h t(n+\sigma l)$ by (14), the divisibility
  $s^2/h\mid c$, primitivity of the polynomial of $Z$, and
  the full gcd in (14).
* Set $D=t^2-4ln$. Take both signs $e=\pm1$ for $D>0$
  nonsquare. Test $3<U<5$ and the height range by the formulas
  $$
    U=\frac{t+e\sqrt D}{2ls},\qquad
    b=\frac{(n+\sigma l)t+(n-\sigma l)e\sqrt D}{2lns}.
  $$
  The strict comparisons with the rational endpoints are exhaustive
  for these irrational numbers.
* To find the middle product $(p,q;r,s)$, enumerate the reduced
  fractions $q/s$ and choose the expansion of required parity.
  For $s>1$ there are exactly two regular expansions and their
  lengths have opposite parity. The canonical expansion with
  last digit $\ge2$ may have a 4 only at the end, where it can
  become $3,1$. Check all digits and form the matrix explicitly.
  For $s=1$ use the empty word and `1`. A reversal transposes
  the matrix, so require $q\le r$.
* Test the first 64 digits of $x=U-3-q/s$ and $y=U-3-r/s$.
  A digit outside $1,2,3$ is fatal. This step only discards.
  [exits.py](exits.py) recomputes the **entire** continued
  fractions for all survivors by exact repetition of a quadratic
  state. It also recomputes $A$ and brackets $b$ with width $10^{-18}$.

For the C++ digit calculation put $d_0=2ls$ and multiply numerator
and denominator by $d_0$ to start with a fraction
$(P+e\sqrt{D_*})/d$ where $D_*=d_0^2D$ and $d\mid D_*-P^2$.
Its reciprocal is $(-P+e\sqrt{D_*})/((D_*-P^2)/d)$.
Make the denominator positive, then subtract the digit. This
preserves divisibility. In the numerator use $P+\lfloor\sqrt{D_*}\rfloor$
or $P-\lfloor\sqrt{D_*}\rfloor-1$ for taking floors. The argument
being divided is positive after the previous range test.

### Integer ranges

Use signed 64 and 128 bit integers. With $N\le512$, $s\le N^2$,
$ls\le N^3$, $|t|\le6N^3$ and $|l|+|n|\le513$.
The squared quantities in (14), the product $st(n+\sigma l)$
and $D$ fit in 64 bits. We have $D<10^{18}$, $d_0\le2N^3$ and
$d_0\sqrt D<3\cdot10^{17}$. In the height comparisons the integer
part before squaring has magnitude below $2\cdot10^{13}$ and the
radical coefficient below 13000. The squares and multiplication
by $D$ use 128 bits. In the digit test $P$ before initial scaling
has magnitude at most $14N^3$ and both it times $d_0$ and
$d_0^2$ fit in 64 bits. Assertions on each pass bound $|P|,d$
by $3\cdot10^{18}$, and $|D_*-P^2|$ fits in 128 bits. The
reciprocal and the digit subtraction are checked before
narrowing. All assertions were enabled. Other loops use at most
the indicated small coefficient, divisor and continuant bounds.
The same output was obtained with a second compiler and with
undefined-behavior checks.

## Removing the surviving candidates

|Peak distance|Bases $(l,n,h,s)$|Primitive tests passed before discriminant|Roots in range|Middle words|First arm passes|Both pass|
|---|---:|---:|---:|---:|---:|---:|
|Odd|273,198|6,869,458|732,848|1,808,034|132|128|
|Even|182,132|7,222,498|765,610|2,495,255|325|306|

In 85 of the 434 cases the [second check](exits.py) exhibits a
higher site. At a 3, take 41 digits in both directions and
allow arbitrary tails in $[0,1]$. Evaluate the prefix matrices
at both endpoints, rounding outwards in units of $10^{-18}$.
The lower bound already exceeds the upper bound for $b$.
Absence of such a rejection is not taken to imply maximality.

For the other 349, `prove_maxima` checks **all** other 3s with
the upper bound of the same window test. It uses both heads,
including the middle, with at least $2\cdot41$ plus one period
on each exterior side past the head. Thus it includes every
possible such window on the whole word. The pair of peak heights
is exactly $b$ by the equations for $U=V$. All other sites have
a uniform strict margin. The order $q\le r$ accounts for reversal.
If $q=r$, the parity gives the same expansion after reversal and
the two arms agree. The primitive polynomial of $sU$, the chosen
root and the middle word are recovered from the word at the
two peaks, so two distinct retained rows cannot give the same orbit
up to reversal. The [multiplicity check](exits.json) uses the exact
primitive polynomial of $b$ and its root sign. Two heights, with
$A_b=191,350$, each occur twice, with middles `22` and `1111`.
We next construct changes on the two arms.

Write an exterior fraction as $[0;H,\overline P]$. For a large
positive integer $j$, keep $H$, $2j$ copies of $P$, and $k$ more
period digits. Continue with a finite word $v$ and all twos.
The [check](exits.py) compares the old and new fractional tails
at the cut, using 60 digits or more with outward bounds. Apply
the parity of $|H|+k$ to verify a strict increase or decrease
in the original exterior fraction. The four choices of $k/v$
found by `transition` in every row work for the stated direction.
For the two asymmetric odd cases below we additionally check
two simultaneous decreases with $k=0$ and $v=$ `3`.

Every site whose radius-41 window is affected by the new seam
has a height below $b$ by the check in `seam`. It tests all
3s from 41 positions before the cut through the last digit of
$v$, using the appropriate phase on the periodic side. Later
digits are 2. To see the uniform control for **all** remaining
sites, take any sequence of positions as $j\to\infty$. At bounded
distance from the two peaks the limiting word is the original
one. At bounded distance from a seam the limiting word is the
tested periodic-to-constant connection. For positions at least 42 digits before
that seam but still at bounded distance from it, the check in
`seam` covers all phases of one full period with 41 digits on
each side. These bounds allow every more distant exterior,
including the splice. At distances
tending to infinity from both the peaks and seams all limits
are original limiting periods or all twos.

* For even peak distance, in 234 cases use a decrease on both
  sides. An even number of digit maps preserves each sign, so
  both peaks decrease. Two increases raise both peaks.
* For odd peak distance, 113 cases have the same exterior arms
  and a palindromic middle. Use the same change on both sides.
  The two heights remain equal and decrease as
  $U\mapsto U+1/(s^2 U)$ is strictly increasing for $U>1$.
* In the last two cases both arms are purely periodic from
  the start. Keep $2j$ copies of the respective periods and
  take $v=$ `3`. The two squared period matrices have equal
  trace (5474 in one case, 128162 in the other) and determinant
  one, so they have the same expanding eigenvalue. The new
  terminal fraction $z=[0;3,\overline2]$ is below both original
  fractions $x,y$. If $(c,d)$ is the bottom row for $2j$ periods
  on the first arm, the decrease there is
  $(x-z)/((cx+d)(cz+d))$. The factor $cx+d$ is the common
  eigenvalue raised to $j$. Also $0\le c\le d$, so the ratio
  of the two decreases is between $1/4$ and 4 times
  $(x-z)/(y-z)$. The [record](exits.json) bounds the ratio
  and its reciprocal strictly below $9s^2<s^2 U^2$.
  Thus both heights decrease for large $j$ by (11) of
  [the local calculation](https://github.com/K-Yamada-2002/Berstein/blob/a8a0a7d04a77d5b416247963109833c03adff97a/research/2026-12-30-conjugate-bounds/one.md). There is no limiting
  equality of the two competing first-order terms.

In either odd case, increasing the left fraction and decreasing
the right raises the first peak. Thus each of the two directions
of change of the maximum is realized by words eventually all 2
at both ends, with maxima converging to $b$. Such maxima are
Lagrange values by repetition with growing pads of 2s. Their
limit is in $L_3$ as well, by the same construction using longer
and longer approximants. This gives accumulation on both sides
without the analytic density argument.
