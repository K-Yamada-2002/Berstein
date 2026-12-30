# An isolated worst shift

Use $s,P,Q,X,Y,b_*,C$ as in the [statement](README.md). Write
$F_d(t)=1/(d+t)$ and compose in word order. Let $r=s^4=2-3s$.
The following argument uses the [finite outer estimate](lower.py) and
its [record of counts](result.json).

## A compulsory pair of beginnings

Suppose $|b-b_*|\le10^{-17}$ and $0<x,y<1$ satisfy $x+y=b\bmod1$
and $V(x),V(y)\le C$. They are irrational. Reflect both if the
sum is $b$, and sort by **digit strings** in lexicographic order.
The two target sums are now $1+b,2-b$.

Each partial quotient is at most 4. Indeed the height of the convergent
just before digit $d$ is $d+v+z$ with $v$ the finite reversed past
and $z$ the remaining tail. Thus all tails are in $[1/5,5/6]$.
For any prefix $w$ with bottom row $(c,d)$ suppose the unused tail
is in $[l,h]$. After appending digit $j$ intersect
$$
 [1/5,5/6]\cap [1/h-j,1/l-j]\cap(-\infty,T-j-c/d]
$$
and apply $F_{wj}$ to the result to enclose the arm itself.
Here $T=4.54707696691988331684075761595134269>C$.
This rule loses no legal arm, since its previous unused tail was
$1/(j+z)$ and the new height tested is $j+c/d+z$.

Start with the empty prefixes for both targets. At each length try
all sixteen extensions, retain lexicographically ordered words, and
discard an empty intersection or a sum hull disjoint from the target
interval. Use centers $1+B,2-B$ of radius $1.01\cdot10^{-17}$ with
$B=0.48438298420832455163436078048138219$. The test in
$\mathbb Q(s)$ gives $0<b_*-B<10^{-35}$. All 329 pairs left after
32 digits use $1+b$ and begin with $P1^8,Q1^8$ respectively.
In particular no reflection occurred. In this order $y>3/4$.
The bound for the rational $3/4$ gives
$$
 C\ge V(y)\ge\frac{1}{4(4y-3)},\qquad y\ge Y.
$$

## A mismatch of scales

An arm with one of these beginnings either continues by ones forever
or has the form $F_W F_1^{2k}(z)$ on the side of interest, with
$W=P$ or $Q$, and $k\ge4$. Indeed at the first departure the digit
is at least 2 so $z<s$. To have $x<X$ or $y>Y$ requires an even
number of extra ones since $P$ has even length and $Q$ odd.
Digit 4 there would have height at least $4+1/2+1/5>C$.
Thus $z\ge1/(3+5/6)=6/23$. When the digit is 2 the next digit has
past at least $1/3$, so its complete quotient is at most $T-1/3$.
Consequently in either case $z\le1/(2+1/(T-1/3))<.447$.

Put $D(z)=(s-z)/(z+1+s)$. Then $D(F_1^2(z))=rD(z)$, and
$.082<D(z)<.191$. For the bottom row $(c_W,d_W)$ write
$L_W=c_Ws+d_W$, $N_W=d_W-c_W(1+s)$. Direct subtraction gives
$$
 |F_W F_1^{2k}(z)-F_W(s)|=
 \frac{\sqrt5\,r^kD(z)}{L_W^2(1+(N_W/L_W)r^kD(z))}.
$$
Here $0<N_W<L_W$, $r<.146$, and $.347<(L_Q/L_P)^2<.348$.
The last parenthesis lies between 1 and 1.001.

If $y>Y$ and $x<X$, let $k,l$ count the pairs of ones for $x,y$.
The ratio $(X-x)/(y-Y)$ is at most
$.348\cdot(.191/.082)\cdot1.001<.99$ when $k\ge l$.
When $k<l$ it is at least
$.347\cdot(.082/.191)/(.146\cdot1.001)>1.01$.
In all cases $|b-b_*|\ge .01(y-Y)$, including $x\ge X$ or $y=Y$.
At $b=b_*$ this forces $y=Y$ and $x=X$. [Attainment](upper.md)
shows equality is possible. Finally
$$
 C-\max(V(x),V(y))\le C-\frac1{4(4y-3)}
 \le16 C^2(y-Y)\le34000 |b-b_*|.
$$
Apply this to a minimizing pair and reflect to handle $-b_*$.
The numerical constant is asserted only within the stated radius.

## Separate check near the point

The routine `exclude` in [audit.py](audit.py) uses a smaller
radius $10^{-23}$ about $B$ and does not use the prefix sieve.
It takes upper enclosures for $C$ by evaluating both words with
200 extra ones, and uses the resulting lower bound $u$ for $1/C$.
For $j=0,1$ and any integers $p,q$ with $q>0$, the open interval
$$
 \left|x-\left(p/q+jB\right)\right|<u/q^2-j10^{-23}
$$
excludes simultaneous admissibility throughout that window.
At the current endpoint, continued fractions supply proposals
for $p/q$ on either arm. The check requires strict containment
and strict advance for each chosen interval. Chains of 55, 2 and
50 intervals cover the three closed parts of $[0,1]$ outside two
boxes of radius $10^{-18}$ around rational approximations to $X,Y$.
These boxes, even enlarged by $10^{-23}$, lie inside the two
specified cylinders. Their centers sum to $1+B$, so putting
the first arm in either box also places the other in the opposite
cylinder. The calculation uses no completeness assumption about
the proposed approximants.
