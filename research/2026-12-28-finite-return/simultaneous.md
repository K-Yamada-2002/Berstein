# Effective continuity for every determinant

Fix an integer $N\ge1$ and a bounded range $t\le T$ with $T$
an integer. Write
$$
 \Lambda_N(x)=\max(\lambda(x),\lambda(Nx)),\qquad
 d_N(t)=\dim_H\{x\in\mathbb R\setminus\mathbb Q:\Lambda_N(x)\le t\}
$$
with empty-set dimension zero. Here $\lambda$ is the ordinary
limsup of continued fraction heights. Use base two logarithms.
Choose an integer $A\ge\max(2,T+3)$ and put
$$
 B_0=16(A+1)N,\quad P=(2B_0+1)^4,\quad
 h=16+2\lceil\log(B_0+2)\rceil .
$$

## The finite graph

Take all primitive integer matrices $M=(a,b,c,d)$ in row order
up to sign with $|\det M|=N$ and entries bounded by $B_0$ in
absolute value. Keep a vertex if
$$
        P_M(X,Y)=cXY-aX+dY-b=0
$$
somewhere on $[0,1]^2$. Test by the four corner signs. Choose a
zero on the boundary by testing corners first and then interpolating
on the first edge with opposite signs in a fixed perimeter order.
At this chosen zero read from $X$ if $D=|cX+d|<\sqrt N$ and
otherwise from $Y$. Use a squared comparison. For each digit
$j=1,\ldots,A$ update to $MF_j$ or $F_j^{-1}M$ respectively,
up to sign, with $F_j$ the matrix of $z\mapsto1/(j+z)$. Keep
the edge if that vertex exists.

At any zero, $|(P_M)_Y|=D$ and $|(P_M)_X|=N/D$. Thus
$$
                 N/(2B_0)\le D\le 2B_0 .
$$
Over any path fragment with words $u,v$, pull any terminal zero
$(X',Y')$ back along the fragment by $(F_u,F_v)$. This gives
zeros in the square at every intermediate cut. With
$p=F_{u^*}(0)$ and $r=F_{v^*}(0)$ one has
$$
       \frac{D_{\rm end}}{D_{\rm start}}
        =\frac{Q(u)(1+pX')}{Q(v)(1+rY')}.                     \tag{7}
$$
This follows by composing matrices or taking one digit at a
time as in the [two-stream calculation](../2026-12-28-double/graph.md).
Consequently the ratio of continuants is within $8B_0^2/N$
of one in the multiplicative sense, hence within $2^h$.
Both arms are read indefinitely on infinite paths. Pulling
zeros back from later cuts and using shrinking of both
cylinders proves $Y=M(X)$ at every cut. At a fixed vertex,
two such pairs satisfy
$$
                 |Y_1-Y_2|=\frac{N|X_1-X_2|}{D_1D_2}.
$$
This gives the factor $2^h$ in the first condition of the
[return estimate](coding.md). The [geometric checks](geometry.md)
give all its remaining input for fixed initial pasts.

For a bi-infinite path the second relation
$-1/r=M(-1/p)$ also holds for the **infinite** pasts at
each cut. To see it, start at a remote earlier cut with any
projective pair related by its matrix and uniformly separated
from the actual two futures there. Such a pair exists uniformly
by finiteness, using for each matrix three different points with
three different images. Push this pair forward by inverse
prefix maps. For matrix $(a',b',c',d')$ of a long prefix,
$(d'x-b')/(a'-c'x)$ tends uniformly to $-d'/c'$ away from
the shrinking interval of the future, by the unit determinant
and $c'\asymp d'$. The latter ratio $-d'/c'$ is the negative
reciprocal of the finite past. Take the projective limit.

## Why the graph suffices without an a priori bound on early digits

Start with the fractional parts of $x,Nx$ and the primitive
matrix $(N,-\lfloor N\{x\}\rfloor,0,1)$. Run the same deterministic
rule on the actual digits with the entry and digit bounds temporarily
removed. At any new cut **every** zero in the square pulls back to
a zero at the initial cut, where $D=1$. Hence for the cumulative
ratio $R=Q(u)/Q(v)$,
$$
                        R/2\le D\le2R .
$$
Below $\sqrt N/2$ the rule must increase the numerator and
above $2\sqrt N$ it must increase the denominator, in the
weak sense that the designated arm advances. Each arm must
therefore grow indefinitely. For $\Lambda_N(x)\le T+1$ both
digit streams are eventually bounded by $A$. From then on,
the interval
$$
           [\sqrt N/(2(A+1)),\,2(A+1)\sqrt N]
$$
is absorbing and invariant for $R$. Indeed a selected denominator
multiplier is at most $A+1$, and repeated readings of just one
arm eventually exceed any fixed multiplier.

Use the actual futures and the two pasts $p,r$ reversed since
the initial cut. The initial matrix maps infinity to infinity,
so $-1/r=M(-1/p)$, with zero past interpreted projectively.
Expanding $P_M$ at the actual zero gives
$$
 c=(P_M)_Y\,p/(1+pX)+(P_M)_X\,r/(1+rY).
$$
Each partial derivative is bounded by $4(A+1)\sqrt N$ from
the interval for $R$. Thus $|c|\le8(A+1)\sqrt N$, then
$|a|,|d|\le12(A+1)\sqrt N$ and
$|b|=|(cX+d)Y-aX|\le16(A+1)\sqrt N$. This proves eventual
entry into the finite graph, with no further departures.

Conversely, at an arbitrary vertex the equation $Y=M(X)$
suffices for the dimension problem. The [unimodular reduction](../2026-12-28-double/graph.md#two-versions-of-the-paired-problem)
gives $M=U\operatorname{diag}(N,1)V$. Hence
$$
             \max(\lambda(X),\lambda(Y))=\Lambda_N(V(X)).
$$
Projective $V$ preserves dimension on irrationals by a countable
decomposition into compact intervals off the pole. Adding fixed
initial words also preserves dimension.

## A two-sided numerical bracket

For integer $m\ge64h$ use $u,L$ in the [return estimate](coding.md#parameters-and-claim).
Put
$$
      e=(h+12)/m,\quad \eta=2^{-u-hL-4},\quad H=u+hL+10.
$$
Take any rational $z$ with $|z-t|\le\eta/4$. The following
finite procedure defines $D_m(z)$.

* Enumerate all nonempty lists without repeats of loops of a
  common length at most $L$, at one common vertex. Fix positive
  common lengths on the respective arms. Require distinct first
  words. Lists can be treated as subsets.
* Check every site of every middle loop in every block of
  $2H+1$ loops from that list. Use the upper end of the range
  of its height obtained by allowing free fractional tails
  in $[0,1]$ beyond the block in both directions. Require this
  rational upper bound to be at most $z-2\eta$.
* Take the largest of zero and the [scores (4)](coding.md#parameters-and-claim)
  of all passing lists. The finite maximum of these computable
  reals can be approximated to arbitrary accuracy without making
  equality decisions for logarithms.

Then
$$
   \boxed{\quad
   D_m(z)\le d_N(t-\eta)\le d_N(t+\eta)\le D_m(z)+4e .
   \quad}                                                     \tag{8}
$$

Indeed any bi-infinite concatenation from a passing list has
both height bounds at most $z-2\eta<t-\eta$ at every digit.
The loop score bound and unimodular reduction give the first
inequality. For the upper bound, after dropping a sufficiently
long prefix of each stream, the pair is in the graph forever
and every height there is at most $t+2\eta$. This uses the
definition by limsup. Keep the real finite pasts at entry.
Group by entry matrix and finite prefixes, countably many
choices, and restrict the initial $x$ to $(0,1)$ by translation.

In each group take all distinct $n$-edge paths with such a
continuation, one representative per path, for $n\ge L$.
Use the return estimate at threshold $t-\eta$ with slack errors
$e_i=3\eta$. These satisfy (3). Each list it supplies has height
at most $t-\eta-2^{-u-1-hL}=t-9\eta$. It also passes the finite
test. In fact each outer direction contains at least $H$ digits
on the relevant arm from neighboring loops. The diameter of
the range of either fractional part is at most $2^{1-H}$,
since any two successive digits multiply the continuant by
at least two. Any finite block can be extended on both sides
by the list. Thus the upper test adds at most $2^{2-H}$ to
the true height.

All scores in (6) of the return estimate are consequently
bounded by $D_m(z)$. The sum of the $(D_m(z)+4e)$-powers of
first-coordinate cylinder diameters tends to zero, by the last
bound there and the factor $2^{3h}$ in [geometry](geometry.md).
Their maximum diameter also tends to zero. Restoring the initial
words and taking the countable union proves (8).

For a desired positive error choose $m$ so that $4e$ is smaller
than half that error and evaluate the finite maximum to the
remaining precision. This proves uniform computability in $N$
and in a real input $t$ given by an approximation oracle (first
obtain an integer upper bound). It also gives a modulus of
continuity on $(-\infty,T]$ by (8). The sizes in this algorithm
are too large for practical estimates. The small examples use
different, much shorter certificates.
