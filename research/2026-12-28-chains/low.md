# Maximal chains of 131

Use [the common notation](README.md). A center is a 3 with both
neighbors 1. Join consecutive marked sites at displacement three
when both intervening digits are 1. A finite chain is a maximal
such connected string. The exterior condition in this definition
is local. Below the cap used here, two centers displaced by three
necessarily have these intervening digits.

## Forced continuations

It suffices to consider $H\le4.127$. At every center, both
outward fractional arms start with $113$. Indeed for any other
length-three prefix starting with 1, its minimum plus the minimum
of a 1-arm and the central 3 is greater than $4.13397$.
This uses just the endpoints of $J$ and eight alternatives.

The 3 at distance three is another center exactly when the next
digit in that direction is 1. At a finite end the outward arm
is therefore $f(t)$ where $t$ starts with 2 or 3. We claim
$$
           t\le [0;\overline{231113}]=T.
$$
For a maximum the alternating greedy order prefers small digits
at odd positions and large digits at even positions. At the first
position, 1 is excluded. Within the period $231113$ the only
possible improvements, including its repetition, are as follows.

* After $231$, prefer 2 or 3 to 1. This makes the last 3 have
  inward arm beginning $23$ and outward arm beginning $12$ or
  $13$. Even the first combination gives more than $4.127$
  by the digit hulls.
* At the start of any further period, prefer 1 to 2. Then the
  3 just read has an inward $111$ and outward 1, also impossible.

The comparison is strict at a first difference. Since
$f(t)=(4+t)/(7+2t)$ decreases, every outward exit value is
at least $c=f(T)$. A purely periodic chain has $z=f(z)$,
and $c>z$.

## Endpoint argument

Let $L,R\ge c$ be the two exits of a chain of length $n$.
At its first and last centers the heights are
$$
  3+L+f^{n-1}(R),\qquad 3+R+f^{n-1}(L).
$$
For odd $n$ the iterated map is increasing, giving the result
immediately. For even $n$ take $R\ge L$ by reversal. Then
$R+f^{n-1}(L)\ge R+f^{n-1}(R)\ge c+f^{n-1}(c)$.
The last function of $R$ is strictly increasing since
$|f'|\le1/49$ on $[0,1]$. In both cases equality requires
$L=R=c$. This fixes the entire bilateral word.

Realize this by using $3(113)^{n-1}$ as the core, with the
exterior word $113\,\overline{231113}$ read outward on each
side. Interior centers have two terms from positive iterates of
$c$ under $f$. The largest such term is $f^2(c)$, since the
iterates alternate around $z$ with strictly decreasing distance.
Thus for $n\ge3$ the sum of the two terms is at most
$2f^2(c)< c+f(c)\le c+f^{n-1}(c)$. The strict inequality also
follows from $|f(c)-z|\le(c-z)/49$ and
$|f^2(c)-z|\le(c-z)/49^2$. Any noncentral 3 outside this
chain has one arm starting $11$ and the other starting 2,
giving height below $4.085$. The 1s and 2s have height below 4.
Finally $3+2c<4.127$, so the initial cap loses no candidate.

For a one-ended chain the inward arm at the end is $z$. The
same argument proves the bound $3+c+z$ and equality for the
stated exterior. The other centers have terms $z,f^j(c)$ with
$j>0$, giving strictly lower height. In a doubly infinite chain
$H=3+2z=\sqrt{17}$. The two subsequences and the second minimum
now follow from alternating contraction. Since $A_2$ is the
strict minimum among finite and one-ended chains, its equality
case exhausts every minimizing word other than the periodic orbit.
