# All finite-marker orbits at an irrational upper end

Let $(a,b)$ be an actual gap of the Markov spectrum with $4<a<b$.
Use $h_i$ for the Perron heights, $H=\sup h_i$ and $X_t=\{H\le t\}$.
Use the marker of the [endpoint proof](../../theory/verified/gap-endpoint-fibers.md#1-a-finite-local-marker-and-the-left-endpoint).
It is a finite set of centered words, of some radius $k$, over
$1,\ldots,\lfloor b\rfloor$. A marked site has height $>a+\eta$,
an unmarked one has height $\le a+2\eta<b$. The shift avoiding
the markers is exactly $X_a$.

**Claim.** For irrational $b$ there are only finitely many shift
orbits in $X_b\setminus X_a$ with finitely many markers. This
includes words with two peaks at odd distance. If $b\notin L$,
these are all the orbits in that difference.

Indeed a word in this difference has $H=b$. With finitely many
markers the maximum must occur at one of them. Both limiting
one-sided periodic comparisons below have height at most $a$.
The [finite-marker theorem](../../theory/verified/right-end-finite-markers.md)
gives eventual periodicity of both arms. There are at most two
maxima by the [three-height theorem](../2026-12-25-height-multiplicity/README.md),
since a periodic word cannot have a finite positive number of
markers. When $b\notin L$, both one-sided upper limits are at
most $a$ by the characterization of $L$ by forward heights and
reversal. There can then be only finitely many markers.

At a maximum write $b=d+x+y$ with $x,y$ the two outward fractional
arms. Write $z'$ for the conjugate of a quadratic irrational $z$ and
$D_z=z-z'$. We use
$$
                              D_x,D_y\le a.                         \tag{1}
$$
If $x'\ge-1$ this is immediate. Otherwise $1/x$ is reduced and
purely periodic. Its periodic extension has phase height $D_x$ by
the [single-arm comparison](https://github.com/K-Yamada-2002/Berstein/blob/a8a0a7d04a77d5b416247963109833c03adff97a/research/2026-12-28-conjugates/README.md#1-a-comparison-for-a-single-quadratic-arm).
That extension is a limit far out the arm, so belongs to $X_a$.
The argument for $y$ is the same. In particular if $b$ is quadratic
irrational, both arms must belong to its field. Distinct quadratic
fields would give degree four by independent conjugations. We have
$b+b'=2b-D_x-D_y>0$.

## Two peaks

Suppose the maxima occur at $i<j$, with exterior fractions $x$ to
the left of $i$ and $y$ to the right of $j$. Form the matrix on the
digits strictly between them,
$$
 \begin{pmatrix}p&q\\r&s\end{pmatrix}
   =\prod_{i<l<j}\begin{pmatrix}0&1\\1&w_l\end{pmatrix},
 \qquad \sigma=ps-qr=(-1)^{j-i-1}.
$$
Include the empty word. Put $U=w_i+x+q/s,\ V=w_j+y+r/s$.
Then $h_i=U+\sigma/(s^2V)$ and $h_j=V+\sigma/(s^2U)$, so $U=V$
by $U,V>1$. In particular $b$ belongs to the field of $U$.
For rational $b$ the [odd tie bound](https://github.com/K-Yamada-2002/Berstein/blob/a8a0a7d04a77d5b416247963109833c03adff97a/research/2026-12-28-conjugates/ties.md#1-rational-ties-in-arbitrary-markov-words)
gives $\sigma=1$ and $s^2\le4/(b^2-a^2)$, by (1).
For irrational $b$ we give a finite test **independent of the gap
width and of the marker radius**.

In the quadratic case write $A_z$ for the positive leading
coefficient of the primitive integral minimal polynomial of $z$.
Take $Z=sU$ and $\lambda=ZZ'$. Then
$$
                   Z+\sigma/Z=s b .
$$
If the primitive polynomial of $Z$ is $lX^2+mX+n$, $l>0$, we have
$$
          \lambda=n/l,\qquad l\,|n|=A_{sb},\qquad A_{sb}\mid A_b .
                                                                    \tag{2}
$$
For the middle identity take the primitive polynomial of $sb$,
substitute $X+\sigma/X$ and multiply by $X^2$. The result is
primitive, since the leading coefficient, the cubic coefficient
and the middle coefficient determine all three original coefficients
by integer operations. It has the same roots with multiplicity as
$$
               (lX^2+mX+n)(nX^2+\sigma mX+l).
$$
This product is primitive by Gauss's lemma. Comparing leading
coefficients proves the identity. For the divisibility, substitute
$X/s$ in the primitive polynomial of $b$ and multiply by $s^2$
before removing content.

Write $\mu=\sigma/\lambda$. Since $b=U+\mu U'$,
$\mu=1$ would make $b$ rational and $\mu=-1$ would give $b+b'=0$.
In particular, $A_{sb}=1$ is impossible. An algebraic integer $b$
of degree two admits no such tie. For a general quadratic $b$ the
whole test is to enumerate the reduced signed fractions $\mu$ whose
absolute numerator times denominator divides $A_b$, omitting $\pm1$.
For each take
$$
            U=\frac{b-\mu b'}{1-\mu^2},\qquad
            \frac{\sigma}{s^2}=\mu U U'.                          \tag{3}
$$
These tests are necessary. They do not assume that a candidate
is a maximum. Also
$$
       s^2 U(b-a)-\sigma\le s^2 U U'=\lambda\le A_b
$$
by $U-U'=D_x\le a$, giving a separate size check.
For each surviving $s$ there are only finitely many intervening
words, since continuants grow at least as fast as the Fibonacci
numbers. Both exterior fractions are then determined by the
two digits and $U=V$. Thus the list of tied words up to translation
is finite even when $b$ is rational.

The test (2)–(3) also applies without the gap assumption to any
pair of equal heights with quadratic exterior fractions when $b$
is quadratic irrational and $b+b'\ne0$. The size check involving
$a$ requires (1).

## One peak

There is a **common finite set of periods** for the two arms of
all words with only one maximum. We spell this out since eventual
periodicity by itself would be insufficient.

In the graph of unmarked windows take the state of $2k$ digits
immediately preceding a cut far past the last marker on an outward
arm. Retain the cut parity as well. Any infinite unmarked extension
from there may be substituted. Every new window through or after
the splice is unmarked, and each old marker other than the maximum
has positive slack. For a given word, take the cut so far away that
those finitely many slacks are preserved and the central height
stays above $a$, uniformly over substitutions. If the central
fraction could be reduced, the new maximum would lie in $(a,b)$.
Consequently the original continuation is extremal for this state
and parity. There are finitely many such choices. The alternating
first-digit rule on live edges makes each extremal continuation
eventually periodic. The distance at which we start using this
argument is allowed to depend on the word.

Form a finite list $\mathcal D$ of the discriminants of the
primitive integral quadratic polynomials of the pure periodic
tails just obtained. Any finite prefix acts by an integral
unimodular transformation. The induced substitution on binary
quadratic forms preserves primitivity by the integral inverse
and preserves discriminant by the square of the determinant.
Hence each arm $z$ satisfies
$$
                      |D_z|=\sqrt{\Delta}/A_z,\qquad
                                  \Delta\in\mathcal D .            \tag{4}
$$

Let $g>0$ be the minimum distance from $b$ to another conjugate.
For quadratic irrational $b$ we have $D_x+D_y=b-b'$, so at least
one arm has $|D_z|\ge g/2$. For degree four, flipping each field
separately shows that **both** arms have $|D_z|\ge g$.
There are no other irrational degrees with such a representation.
Equation (4) bounds the leading coefficient of the chosen arm
in terms of $b$ and $\mathcal D$. Its middle coefficient has
absolute value at most $2A_z+\sqrt\Delta$ since $0<z<1$.
The discriminant then determines the constant coefficient.
There are finitely many choices of this arm. The other is fixed
by the digit and $b$. This proves the claim.

## Consequences and limitations

For $b\notin L$ irrational the preceding lists give a finite
enumeration given $b$ and a suitable marker graph. For each
candidate pair of quadratic arms check digit bounds and finitely
many markers by their periodic ends. For finite markers compare
the heights just at those sites, by exact algebraic arithmetic.
The hypotheses about the gap are inputs to the completeness proof.

Every new orbit is isolated **pointwise in $X_b$**. A sequence
of unbounded translates of one of finitely many such orbits can
only limit on one of its low periodic ends, and $X_a$ is closed.
Also $X_b$ is sofic. Take a presentation of $X_a$ and for each
new orbit add a separate graph with its two end cycles and a
fixed directed path from the first cycle to the second. The end
cycles already belong to $X_a$.

For rational $b$ the cancellation $D_x=-D_y$ removes the bound
in (4). The tied list is still finite and the owner proposes a separate
[rank and covering bound](https://github.com/K-Yamada-2002/Berstein/blob/a8a0a7d04a77d5b416247963109833c03adff97a/research/2026-12-30-conjugate-bounds/scales.md) for the other words when
$b\notin L$. The argument here does not remove the odd-distance
assumption in the [sharp residual formula](https://github.com/K-Yamada-2002/Berstein/blob/a8a0a7d04a77d5b416247963109833c03adff97a/research/2026-12-29-bridges/rate.md).
