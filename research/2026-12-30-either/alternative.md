# When a choice of two contact tests is enough

## Setup and conclusion

Take either of [cp35 and nine](../2026-12-30-chambers/README.md).
All assertions are for one language at a time. Write $K$ for the
one-sided continued fractions allowed after an all-2 past,
$F_d(x)=1/(d+x)$, $F=F_2$, $J(x)=-1/x$. Use
$$
  A(E)=\{g\in{\rm PGL}_2(\mathbb R):gE\cap E\ne\varnothing\},
  \qquad A=A(K),\qquad T(g)=F^{-2}g^\top F^2 .
$$
A cylinder in $K$ consists of all continuations of an allowed
prefix from the all-2 state. All sets $U,V$ below are compact
subsets of $K$ and at least one contains a nonempty cylinder.
Consider the condition
$$
  \text{for all }g\text{ sufficiently near }1,\qquad
          g\in A(U)\quad\text{or}\quad T(g)\in A(V).             \tag{1}
$$
The neighborhood is fixed. The choice of alternative can depend
on the map.

**Theorem.** In each of the following cases (1) is equivalent to
[the transfer condition (H)](../2026-12-21-transfer/README.md).

1. $U\cap V=\varnothing$.
2. $U\subset F K$ or $V\subset F K$. In particular one may take $U=K,\ V=F K$.
3. $U\cap V$ has no point with an eventually constant 3 expansion.

The proof of cases 1 and 2 does not use the classification of
extremal cycles. No claim is made here for $U=V=K$.

### A legal past

For $x,r\in K$ the bilateral word with the two arms in outward
order $r,x$, separated by `22`, is always allowed. Indeed any
forbidden word meeting only one arm and part of the middle is
excluded by the defining past and reversal symmetry. A ban $w$
meeting both would give a splitting
$$
                  w=\operatorname{rev}(D)\,22\,E
$$
with both $D,E$ nonempty and legal after all twos.
[The enumeration](bridge.py) finds 10 splittings for cp35 before
imposing the past, none afterwards. For nine there are none even
before that restriction. One intervening 2 would not suffice.
In cp35 one can take arms starting with `1` and `132112` and
continuing by twos, in nine with `1` and `1321` and continuing
by twos. We also have
$$
             F K\subset K,\qquad F_1 F^2 K,\ F_3 F^2 K\subset K. \tag{2}
$$
For the latter tests we check the finite prefix and every possible
ban straddling its end against the all-2 past of the rest of the arm.

Thus given $r\in K$, the shape $F^2r$ is realizable at a state
$i(r)$ whose future contains **all** of $K$. Take the suffix state
at the cut just after the two intervening twos. The state may
depend on $r$. This avoids identifying the past and future
languages of the all-2 state.

### What the alternatives force on failure of (H)

For a compact set, $A(E)$ is closed. The involution $T$ takes
contact with $JF^2 E$ to contact with $E$. Indeed
$J^{-1}gJ=g^{-\top}$ projectively, inverse maps have the same
contact test, and $F$ is symmetric. In particular $B=T(A)=A(JF^2 K)$.
If $g\in{\rm int}(A)\cap B$, choose $r,s\in K$ with
$g(JF^2r)=JF^2s$. Put $p_h(x)=x/(1+hx)$. Then
$$
           p_{F^2s}\,g\,p_{F^2r}^{-1}(z)=a z+b,\quad a\ne0 ,
$$
since this map fixes infinity. As $h,k,c,d$ vary over a real
neighborhood of $(F^2r,F^2s,a,b)$ the projectivity
$p_k^{-1}\circ(z\mapsto cz+d)\circ p_h$ is in $A$. Hence
$p_k(K)-c\,p_h(K)$ contains an interval of $d$ values common
to an open neighborhood of the first three parameters. The
states $i(r),i(s)$ make this an instance of (H). Applying $T$
also proves that on failure of (H),
$$
                 {\rm int}(A)\cap B=A\cap{\rm int}(B)=\varnothing.  \tag{3}
$$

Write equality near 1 as $\sim$. Suppose (1) holds and (H) fails.
If $g\in A$ in that neighborhood misses $U$, an open neighborhood
of $g$ misses $U$ and therefore lies in $B$, contrary to (3).
Apply the same reasoning after $T$. Consequently
$$
                     A\sim A(U)\sim A(V).                        \tag{4}
$$
In the other direction (H) always implies (1). By the
[identity criterion](../2026-12-28-boundary-fibers/criterion.md)
and transport on [actual paths](../2026-12-30-duality/balance.md),
all sufficiently small projectivities have contact in any
prescribed cylinder. Equivalently conjugate by its fixed prefix
and apply the criterion at the end state.

### Three ways to rule out (4)

1. Two disjoint compact sets with equal contact tests near
the identity have contact throughout an identity neighborhood.
At a nearest point of their common set to a nearby displacement
there would otherwise be a nonzero vector normal to each of two
transverse surfaces, as in the [nearest point proof](../2026-12-30-duality/balance.md#a-geometric-observation).
This gives (H).
2. By (4), $A\sim A(F K)$. The argument below gives a contradiction.
3. Failure of (H) gives, arbitrarily near 1, a map with exactly
one contact pair for $K$, both members eventually all threes,
by the [four-word selection](../2026-12-30-unique/four.md).
Equation (4) would put both in $U\cap V$, a contradiction.

For case 2, write $C_M(g)=MgM^{-1}$. Then $C_M A=A(MK)$.
Near 1 we have $C_F A\sim A$ and thus $C_{F^j} A\sim A$
for any **fixed** integer $j$, positive or negative. By (2),
for $d=1,3$ we have the local inclusions
$$
     C_{F_d F^{-1}} A\ \sim\ C_{F_d F^2} A\ \subset\ A .
$$
But
$$
               F_d F^{-1}=\begin{pmatrix}1&0\\d-2&1\end{pmatrix}
$$
and the two matrices are inverses. Thus both inclusions give
equality near 1. This implies $A(F_1 F^2K)\sim A(F_3 F^2K)$,
contrary to case 1's geometric argument, since these two sets
start with different digits.

## A single symmetric set

Case 2 with $U=K,\ V=F K$ asks about contact with $K\cup JF^3K$,
since distinct arms of this compact set cannot meet each other
under a sufficiently small map. Conjugate by $x\mapsto 1+F(x)$,
using $FJ=JF^{-1}$. This identifies the set with
$$
                       X\cup(-X),\qquad X=1+F K .
$$
For case 1 one can likewise conjugate by $F$ to work with
$FU$ and $JFV$. In these new coordinates the second test is
just transpose on $FV$.

An entirely scalar version of case 2 is as follows. For some
$\eta>0$, for every $|u|,|v|\le\eta$, require
$$
  [0,\eta]\subset
   \left\{\frac{|y-x-u+vxy|}{x+y}:x,y\in X\right\}.                \tag{5}
$$
In the trace-two chart $g(z)=((1+t)z+u)/(1-t+vz)$,
the equation $g(x)=y$ gives $t=(y-x-u+vxy)/(x+y)$.
The equation $g(-y)=-x$ gives its negative. Taking $\eta$
small enough proves the equivalence. In particular the side
of the interval supplied by an individual product can change.
This has not established positivity of such an $\eta$.
