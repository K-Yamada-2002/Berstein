# Signed digits and regular digits

We use five letters with a sign pointing **towards the next digit**.

|letter|$d$|$\epsilon$|
|---|---|---|
|A|2|$+$|
|B|3|$+$|
|C|3|$-$|
|D|4|$+$|
|E|4|$-$|

Put $\delta_i=(1-\epsilon_i)/2$. Define
$$
 z_i=1/(d_i+\epsilon_i z_{i+1}),\qquad
 r_{i+1}=\epsilon_i/(d_i+r_i),\qquad
 h_i=d_i+r_i+\epsilon_i z_{i+1}.
$$
These are well defined by contraction. Indeed
$J=[.224,.45]$ for $z$ and $P=[-.382,.619]$ for $r$ are
strictly invariant by [nearest.py](nearest.py) and the absolute
derivatives are at most $(2-.382)^{-2}$ for the second recursion
and at most $.45^2$ for the first. In particular $d_i$ is the
nearest integer to $1/z_i$.

Replace letter $i$ by the positive digit
$$
                   a_i=d_i-\delta_{i-1}-\delta_i
$$
followed by a single 1 if $\delta_i=1$. We call $a_i$ the retained
digit. Positivity uses $\epsilon_i=+$ at $d_i=2$.
If the preceding sign is positive, $a_i\ge2$.

**Identity.** The Perron height at the retained digit is $h_i$.
The right fraction there is $\delta_i+\epsilon_i z_{i+1}$.
The left fraction is $\delta_{i-1}+r_i$. For example if
$\delta_i=1$ then on the right the next ordinary digit is 1 and
the next retained digit equals $d_{i+1}-1-\delta_{i+1}$. Therefore
the right fraction is
$$
        \frac{1}{1+1/(d_{i+1}-1+\epsilon_{i+1} z_{i+2})}
        =1-z_{i+1}.
$$
For a positive sign one simply gets $z_{i+1}$. In reverse, if
$\delta_{i-1}=1$, then $a_{i-1}$ plus the left fraction there is
$d_{i-1}-1+r_{i-1}$, giving
$1-1/(d_{i-1}+r_{i-1})$ at $i$. Without a negative sign
the left fraction is $1/(d_{i-1}+r_{i-1})$.
These recursions with fractions in $(0,1)$ give the actual
tails by the regular cylinder bound. Inserted 1s have height
below 3. In particular any signed word with all heights at
most 4.1 gives a regular word of height at most 4.1, using
only digits through 3 since $4+2/5>4.1$.

## Completeness at the threshold

Every bilateral regular word with all heights at most 4.116 is
ternary and avoids `131`. Indeed the common ternary interval
$[.263,.792]$ gives $3+2/(1+.792)>4.116$ at the middle of
that word. Starting at any retained digit, if the next digit
is 1 skip it and set the sign negative, otherwise set the
sign positive. This can be done bilaterally by starting
arbitrarily far to the left and taking a subsequential limit.
Every non-1 is retained, and wherever the preceding retained
digit has positive sign the next retained digit is at least 2.
Recover $d_i=a_i+\delta_{i-1}+\delta_i$. It is at least 2
and at least 3 for an outgoing negative sign. The only way to
obtain 5 would have $a_i=3$ and both signs negative, exhibiting
`131`. Thus the five letters suffice. The same coding
works on a forward tail when the limsup is strictly below 4.116
and bounded digits 1 through 3 with this exclusion hold from
some point onwards. Indeed after the digits become at most 4,
a 4 sufficiently far along has height above 4.116, and then
the strict ternary test excludes `131` by contraction.

Throughout this coding $d_i\le3$ implies $h_i\le 3+.619+.45<4.07$.
When both adjacent signs are negative we also have $h_i<4$.
If both are positive and $d_i=4$, the ordinary retained digit
would already be 4. Thus near 4.1 only two types of comparison
are needed, at D after a negative sign and E after a positive one.
One takes a difference of two positive fractions at such a position.

## Dimensions

For a shift defined by forbidden words on the five letters, its
dimension here is that of the forward $z$ projection. Each
$f_c(z)=1/(d_c+\epsilon_c z)$ maps $J$ into a disjoint first
level interval. Indeed reciprocal coordinates are the five
separated translates $d_c+\epsilon_c J$ (in order A,C,B,E,D).
There is bounded distortion on $J$ by summing the Lipschitz bounds
for log derivatives along contracting prefixes. Therefore its
dimension is given by the critical exponent for the sums of
the $s$ powers of the derivative magnitudes over length-$n$
words. The proof of the [regular criterion](../2026-12-28-components/support.md#1-dimension-facts)
carries over. In the finite cover argument multiply sums by a
fixed distortion constant when passing from the length of
a cylinder to the supremum derivative, then use submultiplicativity.
Disjointness and the bounded ratio at each stop justify replacing
ordinary intervals by cylinders there. This also proves equality
with upper box dimension.

The regular one-sided continued fractions obtained by the above
replacement, allowing any starting position, have this same
dimension. From a position beginning a retained digit the fraction
is $(d_i-\delta_{i-1}+\epsilon_i z_{i+1})^{-1}$, which is $z_i$
or $z_i/(1-z_i)$. From an inserted 1 the fraction is $1-z_{i+1}$.
These are finitely many bi-Lipschitz changes, and every $z_i$
occurs in the correspondence. Taking the maximum over the two
possible preceding signs also gives the lower bound. The
dimension is unchanged under reversal of the regular words by
reversal invariance of continuants.
