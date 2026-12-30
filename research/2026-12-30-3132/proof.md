# Proof of the thresholds

Use [the notation and conditions of the statement](README.md).
Throughout the search for a lower bound we may suppose
$H\le b=4.126046$ since all claimed minima are smaller.
Digits larger than 4 are then impossible, and a 4 would have
height at least $4+2/5$. Thus all digits are in $\{1,2,3\}$
and all arms lie in $J=[1/4,4/5]$. The digit maps preserve
this interval with disjoint ranges and reverse the order.
Comparison at a first difference is therefore strict.

## 1. A core is forced

Mark the third digit of `3132`. Its left and right arms start
with `13` and `2`. In the following list replace the star by 3.

```text
31*1         21*1         31*22          121*22
321*23       221*23       3221*221       2221*2213
11221*2213   21221*2213   23122*122133
223122*1221321            223122*1221322
```

Each word and its reflection are impossible. At the star the two
outgoing arms are bounded by applying their prefixes to $J$.
The smallest of the 13 lower bounds for the height is
$3565874/864235>b$. Now consider six digits on either side of the
mark, separately disallowing the above factors on each side with
the mark included. Unless the left arm starts with `133132`, the
height is at least $33421/8100>b$. This is a finite comparison
of $3^4$ left and $3^5$ right choices before the exclusions.
See `force` in [threshold.py](threshold.py). Hence every
`3132` is at the right of $2C2=23133132$, and by reflection
each `2313` is at the left of the same configuration.

Adjoin as forbidden factors all first deviations from this
implication (see `force`) and their reversals. They have length
at most eight. The maximum forbidden length is still 14.
Call the new list $\mathcal B$.

## 2. The least arm and the extremal single core

For each $2C2$ let $x,y$ be the outward arms just beyond the
two ends of $C$. Both start with 2. Then
$$
            h_{\rm left}=3+x+f(y),\qquad
            h_{\rm right}=3+y+f(x),\qquad f=F_{13313}.
$$
Both arms are at least $r$. To verify this, take the candidate
$V3\overline{3133}$ on the right. At a first difference making
the value **smaller**, the new digit must be larger at an odd
position and smaller at an even one, counting from one.
Read from the last 3 of $C$ and impose $\mathcal B$. Once the
preceding 14 digits are inside the period, one period of tests
suffices. The check `prove_minimum` treats 18 such deviations
after the initial 2, 17 excluded immediately and the remaining
one excluded within four more digits. For the periodic comparisons
the exclusion is also verified using only the length-14 suffix.
Reversal gives the other side.

Since $f$ is decreasing with $|f'|<1$, the larger of the two
displayed heights is at least $3+z+f(z)$ for $z=\max(x,y)$,
a strictly increasing function of $z$. Thus $T_1$ is a lower
bound, with equality requiring $x=y=r$. The word with these
exteriors attains the bound. The two equal heights use the
positive fixed point $(-45+\sqrt{2805})/30$ of $F_{3133}$.
Every other position has height below 4.125. Indeed it suffices
to check the remaining 3s on one half by reflection, retaining
16 digits on either side. Beyond the initial exterior segment
and 16 further digits the window is periodic, so four more
places suffice. The 22 checks and the exact radical are recorded
in [threshold.json](threshold.json). This is also a length-one
maximal chain, since the exterior does not start with $VC$.

## 3. The last possible departure below the periodic value

For this part adjoin to $\mathcal B$ the following factors and
their reversals, each independently excluded by a height exceeding
$b$ at the star.

```text
32*13     121*23     111*1     1*112
```

For an outward arm $x$ call the side linked if it starts with
$VC2$. This gives a core at distance 23 by the final 2 of $V$.
The first 20 digits of $VC$ alone force this link. They are
$V313$, ending with `2313`, so section 1 forces `23133132`
there. If the side is **not** linked, then
$$
                        x\le s\quad\text{or}\quad
                        x>p+10^{-13}.                          \tag{1}
$$
Indeed in the increasing direction, the first differing digit
within the first 20, after the initial 2, gives the lower bound
in [links.json](links.json) by $J$ alone. In the decreasing
direction a first difference before position 20 gives a value
less than $s$, which shares the first 19 digits of the periodic
word. At position 20 the largest possible exit digit is 2.
To maximize thereafter use $V312132\overline{113231}$.
The routine `departure` in [links.py](links.py) tests all
improving first differences after that 2. Nine are blocked
immediately and three within one extra digit. The final period
of tests again uses only the suffix of length 14. This proves
(1) with exact equality on its smaller side to be realized below.

The derivative bounds on $[0,1]$ from the bottom rows of the
matrices give
$$
           10^{-4}<|f'|<1/2,\qquad |A'|<10^{-17}.
$$
Both maps are decreasing. Also $r<s<p$, $p-s<10^{-15}$.
The periodic comparisons in [links.py](links.py) use the
hulls after 17 full periods. In particular
$T_2-T_{\rm per}<10^{-18}$ and $T_2<b$.

It suffices now to treat $H\le T_2$ for the remaining lower
bounds since all candidates are at most $T_2$ by monotonicity
of the even iterates of $A$ on the two sides of its fixed point.
At any core, $3+z+f(z)\le T_2$ gives
$z\le p+2\cdot10^{-18}$. Since $r$ and the periodic arm share
18 digits, (1) and the first-difference comparisons imply that
both actual arms start with $V3$. In detail, between $r$ and $p$
this follows by order convexity of the cylinder. Above $p$ the
first 20 digits must match. There is no other core at distance
1 through 22 by the overlap check on $2CV3$. Hence every core
at distance 23 is linked by exactly $V$. Nonlinked exits must
be on the smaller side of (1). These statements are symmetric
in the two directions.

## 4. A maximal chain

For a finite chain with $n\ge2$, denote the two nonlinked ends
by $x,y$. The inward arms at the first and last cores are then
$A^{n-1}(y)$ and $A^{n-1}(x)$. Consider the right end of the
first core and the left end of the last. The average of their
heights equals
$$
   3+\tfrac12\bigl[f(x)+A^{n-1}(x)+f(y)+A^{n-1}(y)\bigr].
$$
The derivative of $f+A^{n-1}$ is strictly negative by section 3,
regardless of parity. Since $x,y\le s$, this gives $T_n$ as a
lower bound, with equality only at $x=y=s$. At a finite end of
a one-ended infinite chain the inward arm is $p$ and the height
at that inner position is at least $3+p+f(s)$, again with the
same equality requirement. A two-ended infinite chain fixes the
whole word.

For attainment, place $s$ at each finite exterior. The period
on any infinite linked end is $VC$ when read from the previous
core. Put $d=p-s>0$ and $\mu=10^{-17}$. At an exterior core
the inward arm is within $\mu d$ of $p$ and thus greater than
$s$. The peak there is precisely the specified inward one.
For any interior core both arms are within $\mu d$ of $p$.
Its two heights are at most $T_{\rm per}+2\mu d$, less than the
end peak, which is at least
$T_{\rm per}+(10^{-4}-\mu)d$ when there is a finite end.
In the two-sided periodic case both heights are $T_{\rm per}$.

All sites outside the designated core endpoints have height
below 4.125. To check this, take three cores with two bridges and
two $s$ exteriors. The windows of radius 8 not centered on these
endpoints include every required pattern. Indeed a diameter-16
window cannot meet two different bridge interiors separated by
a full period start distance of 23 without being a window around
their common middle core. The three cores include that middle,
each type of exterior interface, the bridge interiors and a full
period far out on each tail. More directly the two exterior
regions outside the extreme cores are separated by at least
$2|C|+|V|=29$ digits even for $n=2$. A window within 8 digits
of either exterior is independent of whether more cores were
added on the other end. The rest are covered by the middle
period. The routine `competitors` does these 44 checks at 3s.

The strict ordering in [the statement](README.md) follows from
the alternating convergence of $A^k(s)$ to $p$, $s<p$, and the
bounds just proved. In particular $T_3$ exceeds $T_{\rm per}$.
A word containing $CVC$ with $H<T_3$ has two linked cores by
section 1 at its two internal occurrences of `3132` and `2313`.
No finite or one-ended infinite chain through these two is
possible. This proves the stated periodic forcing and the second
minimum, with no assumption of periodicity in the original search.

## 5. Limsups

Each finite extremizer can be repeated with arbitrarily long buffers
of its periodic exterior, with lengths tending to infinity. The
reversals of both exterior periods are rotations, so the phases
at successive joins can be matched exactly far out on the two
sides. Every fixed window sufficiently far along the concatenation
is then a window of the corresponding extremizer or of the pure
exterior period. Continued-fraction errors outside the window
vanish uniformly. The repeated peaks approach the claimed
maximum, and the specified finite chains remain maximal by their
exit digits. This gives $T_n\in L_3$ as well as $M_3$. For
$T_\infty$ concatenate chains of finite lengths tending to
infinity using the same $s$ buffers and $T_n\to T_\infty$.
The two-sided periodic value is immediate.

Conversely, center sequences of occurrences far out on a one-sided
word of finite limsup. Its digits are eventually bounded. A
subsequence gives a bilateral limit with all heights at most that
limsup. Infinitely many `3132` therefore require limsup at least
$T_1$, and infinitely many maximal chains of a fixed finite length
$n$ require at least $T_n$ since maximality uses only finitely
many digits. For unbounded finite chain lengths use the first
core of each, retaining the missing link immediately before it.
The limit has a one-ended infinite chain, giving $T_\infty$.
These arguments use no gaps in the unrestricted height sets.

## 6. Removing words in an interval proof

For a finite forbidden list $F$ let $L_3(F),M_3(F)$ use the ternary
sequences avoiding $F$ throughout. Both spectra here are closed.
For suprema, center a word within $1/j$ of its supremum and pass
to a limit. For limsups, take the finite overlap graph on words of
length $2k+1$ which omit the forbidden factors, for $k$ larger
than all their lengths. Give a vertex the height at its center
using any fixed continued-fraction completion on both sides. These
weights approximate the actual heights uniformly to $o_k(1)$.

For a convergent sequence of limsups with limit $t$, at each $k$
the sufficiently late path uses just vertices and edges occurring
infinitely often on that path. They form a strongly connected
subgraph in which the maximum weight differs from the limsup
by at most the uniform error. Use a diagonal subsequence on which
these finite subgraphs stabilize for each $k$. The larger graphs
project into the smaller ones by truncation. In the $k$-th graph,
walk through a maximum-weight vertex and then to the projection
of a chosen initial vertex of the next graph. Lift there and
continue. This is concatenation around common central windows,
with arbitrarily long walks available by inserting cycles. The
common digits of the smaller window agree at each lift. The
constructed forward sequence therefore omits $F$, every fixed
small window eventually stays in its subgraph and the selected
maxima approach $t$. For the last observation the $k$-th peak
can be kept at least $2k+1$ steps from the ends of its walk.
This proves the closure assertion.

Below $T_1$, an infinite occurrence of `3132` or `2313` would
contradict section 5. Below $T_3$, a bilateral word with an
occurrence of $CVC$ is periodic by section 4. For a one-sided
word with limsup below $T_3$, every sufficiently late occurrence
of $CVC$ forces the next occurrence 23 steps later. Otherwise
take a bilateral limit about infinitely many failures. Thus
infinitely many occurrences give eventual periodicity and
limsup $T_{\rm per}$. These conclusions apply to positive
integer digits because an initial finite part can be dropped
and the ceilings force ternary digits in the tail.

It follows that for $E=L$ or $M$, with $E_3(F)$ as above,
$$
 \begin{aligned}
 [4.1,T_1]\subset E
     &\ \Longleftrightarrow\
     [4.1,T_1]\subset E_3(\{3132,2313\}),\\
 [4.1,T_3]\subset E
     &\ \Longleftrightarrow\
     [4.1,T_3]\subset E_3(\{CVC\}).
 \end{aligned}
$$
Indeed the necessity follows first away from the upper endpoint
and the possible isolated periodic value, then by closedness.
The other implication is inclusion. The same proof allows all
direct bans from sections 1 and 3 in either restricted spectrum.
No equality of spectra at a deleted value is assumed.
