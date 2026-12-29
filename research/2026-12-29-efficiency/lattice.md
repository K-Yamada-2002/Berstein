# A restriction on the middle of a return

Use $d_w$ and $[w]$ from [the matrix calculation](forms.md).
We establish a counting estimate for a linear congruence on
continued-fraction words, with no mixing assumption on their
residues.

Suppose a factorial family of ternary words (closed under
taking contiguous factors) has at most $O(L^{2s})$ words with
$d_w\asymp L$ at all relevant scales $L\ge1$. We allow fixed
multiplicative bands, enlarging the constant. For an integral
two by two matrix $B$ write
$B:M=\sum_{i,j}B_{ij}M_{ij}$. Let $h\ge1$ be an integer and suppose
$$
      \gcd(h,\text{all entries of }B)=1,\qquad
                         h^2\mid\det B.
$$
For $L\ge h$ the number of these words with
$$
               d_w\asymp L,\qquad B:[w]\equiv0\pmod{h^2}       \tag{1}
$$
is
$$
                   \ll L^{2s} h^{-5s/6}\log(2h).               \tag{2}
$$
The same holds for $L\gg h$ with a fixed implied constant.
The assertion is uniform in $B$. Fixing either or both ends
of the digit string multiplies $B$ on the left and/or right
by transposed unimodular matrices, preserving the hypotheses
for the remaining middle.

## Low-dimensional spans

First, among digit matrices of size $d_w\asymp K$, only
boundedly many satisfy $u^{\mathsf T}[w]v=0$ for two prescribed
primitive integer columns $u,v$. Write $M=[w]$. Up to signs
$Mv=z$ where $z$ is the primitive perpendicular to $u$. We claim
$K\ll\|v\|\|z\|$. If $v_1=0$ this follows from the second
column. If $z_2=0$ use $M^{-1}z$. Otherwise, with
$x=M_{12}/M_{22}$, determinants give
$$
             |x-z_1/z_2|=|v_1|/(d_w |z_2|)>0.
$$
For a reduced rational $b/d\ne x$, the left-hand distance
$|x-b/d|$ is at least $c/d^2$ uniformly in $w$. For instance,
continue the finite word with all 1s. The resulting irrational
has bounded digits and distance at least $1/(5d^2)$ from $b/d$
by the convergent criterion and the complete quotient formula.
The change from $x$ is at most $d_w^{-2}$. Use this for
$d<d_w/4$, and rational spacing for $d\ge d_w/4$.
This proves the claim. With $Mv=z$ and the determinant fixed,
any difference of two such matrices is an integral multiple
of $z(v_2,-v_1)$. This follows by completing $v,z$ to integral
unimodular bases. The size bound therefore gives $O(1)$ choices.

Second, a linear subspace of dimension at most two contains
only $O(\log(2K))$ such matrices. Multiply on the left by the
inverse of one of them. This puts the matrices in a commuting
set in the span of the identity and at most one other matrix,
of size $O(K^2)$. In the scalar case there are at most two.
A common rational eigenline also suffices, by pulling back to
the preceding perpendicular condition. If the nonscalar matrix
has nonreal eigenvalues, the commuting unimodular group in
the span is conjugate over the reals to a subgroup of the circle.
The possible traces $-2,-1,0,1,2$ give boundedly many elements.
For two real eigenlines, the logarithm of the modulus of the
first eigenvalue lies in $[-O(\log(2K)),O(\log(2K))]$. The
kernel has size at most four. Distinct logarithms have a
uniform separation, since a quotient with modulus bigger than
one has that modulus at least the golden ratio by integral
trace and determinant $\pm1$. A repeated real eigenvalue in
the nonscalar case gives a rational eigenline. This completes
the bound in all cases.

## Divisibility of minors

For any four matrices satisfying (1), the determinant of the
four rows of entries is divisible by $h^2$. For any three,
form the alternating vector of their four maximal minors,
reshaped into a two by two matrix $C$. Then
$$
                          h^2\mid\det C .                       \tag{3}
$$
Indeed modulo each prime power exactly dividing $h^2$, some
entry of $B$ is invertible. Eliminate that coordinate in all
rows by (1). This proves the four-row assertion and shows that
their three-row cofactor vector is proportional to $B$ modulo
that prime power, even when its proportionality factor is a
nonunit. This gives (3).

Take a fixed sufficiently small constant $c_1>0$. If all
matrices have $d_w\asymp K$ with $K\le c_1 h^{1/3}$, the
cofactors have size $O(K^3)$, so (3) forces $\det C=0$.
If three are independent, they span a hyperplane with
rank-one normal. Four independent rows are impossible by
the four-row assertion. Thus the entire set lies either in
dimension at most two or on the hyperplane just considered.
It has size $O(\log(2h))$.

## Using both ends

Now take matrices $M$ with $d_w\in[K,4K]$ for
$K=c_2 h^{1/2}$, with $c_2>0$ fixed sufficiently small. We
may assume $h$ large. Their linear span still has dimension
at most three by four-row divisibility. Unless the previous
bounds already apply, they lie on $C:M=0$ with $C$ the
nonzero cofactor matrix of three of them and
$|\det C|\ge h^2$, $\|C\|\ll K^3$. Set
$$
       x=M_{12}/M_{22},\quad y=M_{21}/M_{22},\qquad
       f(x,y)=(x,1)C(y,1)^{\mathsf T}.
$$
The error in $M_{11}/M_{22}=xy+O(K^{-2})$ gives
$|f(x,y)|\ll K$. Thus
$$
          |f_x f_y|=|C_{11} f-\det C|\ge h^2/2
$$
by choosing $c_2$ small. Split into two classes according
to which derivative has larger absolute value. If $|f_x|$
dominates then for any two points of that class
$$
                |x-x'|\le |y-y'|+O(K/h).
$$
In fact order them with $|f_x(y)|\ge |f_x(y')|$. Expand
the difference using $f_x(y)$ and $f_y(x')$, with
$|f_y(x')|\le |f_x(y)|$. The reversed conclusion holds in
the other class.

Take $J=C_0 h^{1/12}$ with a sufficiently large fixed $C_0$.
In the first class stop a suffix reading backwards when its
continuant first reaches $J$. There are $O(J^{2s})$ choices
since the suffix in forward order is a factor. Each gives
a range of length $O(J^{-2})$ for $y$, hence also for $x$
because $K/h\ll J^{-2}$. Consequently there are only boundedly
many prefixes stopped at $J$ for each suffix. Here finite
fractions lie within $O(J^{-2})$ of the corresponding invariant
cylinders. The cylinders are disjoint with lengths comparable
to $J^{-2}$. For the other class stop first at the left end.

These stops are disjoint in the digit string, since $J^2=o(K)$
and overlap would imply $d_w\ll J^2$. Removing both leaves
a word of size $\asymp K/J^2$, at most $c_1 h^{1/3}$ for
sufficiently large $C_0$. The divisibility conditions persist,
so the preceding bound applies. This gives
$O(h^{s/6}\log(2h))$ choices in the size band $[K,4K]$.

Finally for $d_w\asymp L\gg h$, split off a terminal piece
by the same backwards stop at $K$. Its size is in $[K,4K]$.
The initial piece has size $\asymp L/K$, giving at most
$O((L/K)^{2s})$ choices. Apply the previous estimate to the
terminal piece with the updated congruence. This gives (2).
Bounded $h$ follows from the original counting assumption.
