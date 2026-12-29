# Exact decision for each rational sample

For $g=M/m^2\in\mathcal H_m$ in [the box](density.md),
or in the tests below with box radius up to $1/4$, start with
the two graph states and $M$. After reading two prefixes $U,V$
the state has the two terminal vertices and
$$
              H=[V]^{-1}M[U]
$$
up to common sign. Appending $k$ to one side multiplies $H$ by
$[k]$ on the right or $[k]^{-1}$ on the left. Discard a state if
$$
   (H_{11}x+H_{12})-y(H_{21}x+H_{22})
$$
has just one strict sign on the four corners of $J^2$ with
$J=[1/4,4/5]$. This is a necessary test by bilinear interpolation.
At an actual zero the denominator cannot vanish by invertibility.

One may also restrict every matrix entry in absolute value to
$32m^2$. Indeed follow a true pair $x_*,y_*=g(x_*)$ by extending
the arm with smaller denominator, breaking ties in favor of $U$.
This keeps $1/4\le d_U/d_V\le4$. Each column $(p,q)$ of $[U]$
satisfies $q\le d_U$ and $|p-q x_*|\le1/d_U$ by the determinant
identity and $x_*=F_U(x)$ with $x\in J$. Similarly for $[V]$.
Each entry of $H$, up to sign, is the determinant of a column of
$[V]$ and the $M$ image of one of $[U]$. In the two approximations
the main vectors are parallel. The two mixed terms and the error
product are bounded in total by
$$
  4m^2(d_V/d_U+d_U/d_V+1/(d_U d_V))<32m^2 ,
$$
using $g(x_*)=y_*$ and $\max|M_{ij}|\le 5m^2/4$.
The bound also holds when the pair is drawn from arbitrary
$J$-tails at the current prefixes satisfying the exact equation.
In fact $x_*,y_*$ can be just the corresponding two images.

Every infinite path of bounded states gives a true pair. Both
arms must grow, since with one arm fixed the other matrix or
its inverse tends to infinity, and multiplication by a fixed
invertible matrix preserves divergence in norm. With both
denominators tending to infinity the determinant of
$[V]\,(0,1)^t$ and $M[U]\,(0,1)^t$, divided by $d_Ud_V$, tends
to zero by the matrix bound. Taking limits gives the required
projective equality. Thus a reachable cycle in this finite graph
is equivalent to contact. This generalizes the
[balanced rational search](../2026-12-14-balanced-rational/README.md)
from rational heights to these projectivities.

## Search order and a second check

[graphs.py](graphs.py) uses depth-first search, choosing a side
by the current prefix denominators. These determine the search
order only. A closed walk found on the stack can repeat forever
in the full graph, whether or not the side choices for its next
traversal would be the same. A finished vertex may be memoized
as empty on failure in the ordinary search. By induction on
finishing order, all its children on the chosen side are empty
or pruned and any possible infinite solution would have to use
one of them. This argument uses absence of a stack return and
assumes no resource stop. The code does not have to prune large
entries, since the four-corner test and the actual prefix ratio
give the above bound even for the first visit to a vertex. A
state-count stop gives `UNKNOWN`, never a negative certificate.

## The finite branch calculation

For $1\le m\le14$ and $R=1/10$, [loops.py](loops.py) enumerates
the integer entries $a,b,c$ in the box, computes
$d_0=(m^4+bc)/a$ and requires integrality, box membership and
primitivity. It checks the whole list against solving the single
linear congruence for $c$. The combined 1,137 matrices all give
contact in each of the two models. For $m=2,3$ the lists are empty.

In fact we may work throughout on the smaller language forbidding
$$
                   131,\quad2132,\quad2312,\quad2313,\quad3132.
$$
Each forbidden word of either larger model contains such a factor.
This ten-state graph is used just for the positive certificates.
At its all-2 vertex every future gives a future from the all-2
vertex of both larger graphs, since it can be preceded by infinitely
many 2s. Simultaneously check two different cycles after one common
entrance. This version of the search does **not** decide absence
of two cycles on failure and would print no certificate in that case.
It rotates a cycle to remember it at each of its vertices and looks
for a second cycle with a different first edge.

Independently of those search decisions we read back the two arms
of the entrance $A,B$ and of the two cycles $(u_i,v_i)$, setting
$H=[B]^{-1}M[A]$. Each pair returns the two automaton states
exactly and satisfies
$$
           H[u_i]=\pm[v_i]H,\qquad |u_i|,|v_i|\ge1 .
$$
On at least one arm the two first digits differ. Consequently
the cycles can be taken in any order ad infinitum, giving contact
by the same bounded-matrix argument. On the arm with different
first digits the two loop maps have disjoint images of $J$.
For an arm word $w$ the minimum derivative magnitude on $J$ is
at least $(c_w+d_w)^{-2}$. The [checked maximum](loops.json) of
the larger ceiling of $\log_2(c_w+d_w)^2$ over the two loops,
choosing a separating arm, is 2437. The equal-weight measure and
first crossing of any cylinder length therefore give dimension
at least $1/2437$ on that arm. Each other arm has the same
dimension since the original projectivity is bi-Lipschitz on
the test range. This finite estimate is separate from (3).

As negative controls use matrices
$(7,-2;2,11)$, $(19,-6;6,31)$, $(28,-9;4,45)$, all
with the coarsest corner test nonempty but giving no contact in
either model. For the first, $m=3$, we have a displacing map at
radius $2/9$. This supplies an upper bound on any radius of
universal contact. It neither disproves nor proves existence of
a positive such radius.
