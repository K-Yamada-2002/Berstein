# Chains forced by 1313 and 3131

Use [the common notation](README.md). Call a 3 with outward
prefixes $1$ and $13$ a mark, oriented towards the $13$ arm.
A pair consists of a left-oriented and a right-oriented mark
in that order at spacing three, with intervening $11$.
A chain joins pairs with right marks at $i$ and $i+8$ when
the word from $i$ to $i+8$ inclusive is $313313113$. A finite
chain has no such extension at either end. In the low-height
range below there is no ambiguous orientation, and the indicated
pairs are forced. Equivalently one can impose the two specified
oriented patterns and the finite nonextension test as a word
condition even at higher heights.

## Forced pairing

It suffices to consider $H\le4.3243$. For a mark, call the
$13$ arm long and the other one short. The following tests use
[the rational digit hulls](verify.py).

* The short arm must start $11313$. Every other length-five
  prefix starting with 1, tested against $13$, gives a lower
  bound exceeding $4.32443$.
* The long arm must start $133$. The other two choices after
  $13$, tested against 1, give more than $4.32858$.

Thus each mark has a unique partner at distance three on its
short side. In particular the short arm through that partner
has value $f(y)$ for the long arm $y$ of the partner.
On the outward side of a right mark at $i$, a long arm starting
$133131$ creates a left mark at $i+5$ with inward $13$ and
outward 1. The forced pairing gives its right mark at $i+8$.
The original arm is exactly $g(y')$ for the new right arm $y'$,
since the first eight outward digits are $13313113$.
The picture to the left is identical by reflection.

## The least terminal arm

At the end of a chain the long outward arm is at least
$e=[0;13,\overline{3132}]$. To minimize a fraction, choose
large digits at odd positions and small ones at even positions.
After the forced $13$ the only improvements over the candidate
would change a 2 to 1.

* On the first occurrence it would give the extension $133131$
  which was excluded by maximality.
* At every later occurrence it would give a suffix $23131$.
  The second 3 of this word is a mark with its long arm
  beginning $132$, which violates the second forced-prefix test.

The map $g(s)=(111s+395)/(145s+516)$ is increasing with
$0<g'\le1/516^2$ on $[0,1]$. Its fixed point
$p=(5\sqrt{629}-81)/58$ is strictly less than $e$.
Large enough numbers of pairs therefore force arbitrarily close
approach to $p$ from above along the corresponding long arms.

## Optimal chains

With terminal long arms $L,R\ge e$, the two outward end marks of
a chain of $n$ pairs have heights
$$
      3+L+f(g^{n-1}(R)),\qquad 3+R+f(g^{n-1}(L)).
$$
Use the larger of $L,R$. Since $f\circ g^{n-1}$ is decreasing
and strictly contracting, the larger expression is bounded below
by $3+e+f(g^{n-1}(e))$. Equality requires $L=R=e$.

For the realization take $3113$ for one pair, adding $13313113$
after the last digit for every additional pair. Append
$13\,\overline{3132}$ at both ends, read outwards.
The long arm at each mark is $g^j(e)$ for $0\le j<n$,
in decreasing order from $e$ to $g^{n-1}(e)$. The short arm
is $f$ of a term in the same list. Therefore the sum is at most
$e+f(g^{n-1}(e))$, attained at the two outward end marks.
Every remaining 3 touches a 2 or a 3, giving height below
$4.235$, and 1 or 2 gives height below 4. This proves attainment
and uniqueness up to shift. The heights $B_n$ increase strictly
to $3+e+f(p)<4.3243$.

For a one-ended chain the incoming infinite continuation has
long-arm value $p$ at each pair pointing into the chain. The
terminal mark yields $3+e+f(p)$ at minimum. The argument with the
closed range $[p,e]$ proves attainment and uniqueness up to
reflection and translation. A doubly infinite chain is the
periodic word with period $31331311$. Its maximum is
$$
  3+p+f(p)=5\sqrt{629}/29.
$$
All other marked words have a chain with an end, so the next
minimum is exactly $B_1$.
