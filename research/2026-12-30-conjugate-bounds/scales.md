# A logarithmic polynomial at a right end outside L

Let $4<a<b$ be the ends of a gap of $M$ and assume $b\notin L$.
We allow $b$ rational. No parity restriction and no assumption on
the component containing all twos are used. The constants in this
proof depend on the fixed gap.

## A transient graph

Take $A=\lfloor b\rfloor$, $\theta\in(a,b)$ and $e>0$ so small
that $[\theta-e,b+2e]$ misses the closed set $L$, $\theta-e>a$,
$\theta<b-e$ and $b+2e<A+1$. Choose $k$ so the range of any
height on fixing $2k+1$ digits around it has diameter $<e$,
allowing all exterior fractions in $[0,1]$. Use these windows as
edges on $2k$-letter words, dropping edges of minimum $>b+e$.
Mark an edge if its maximum is at least $\theta$.
No marked edge can lie on a cycle. Repeating the cycle would give
a periodic maximum in the excluded interval. Let $J$ be the
maximum number of marked edges on any path, so $1\le J<\infty$.
This is the [transient construction](../2026-12-29-bridges/graph.md#preliminaries)
with room for finite words. All unmarked retained windows force
height $<\theta$.

## Rank of the exact fiber

In the compact space of words put $E=\{w\in X_b:h_0=b\}$.
Write $E^{(j)}$ for $j$ successive operations of taking
accumulation points, starting with $E$ at $j=0$. Then
$$
                               E^{(J)}=\varnothing.               \tag{5}
$$
The same holds for the fractional pairs and for either projection.
For a fixed central digit one fraction determines the other, and
continuous bijections on compact spaces to Hausdorff spaces are
homeomorphisms. Taking finite unions commutes with the operation.

Let $m(w)$ count the marks, including 0. In $E$ the tied words
are finite by [the two-peak calculation](arithmetic.md#two-peaks).
For $w_n\to w$ in $E$, with $w_n$ distinct, all the marks of $w$
occur at the same positions in $w_n$ for large $n$. If $w$ is
singly peaked then $m(w_n)>m(w)$ for large $n$. Otherwise pass to
a subsequence with just the original marks. One fraction at 0 in
$w_n$ is strictly smaller than the corresponding fraction in $w$,
since their sums agree and the pairs differ. Use that arm of $w_n$
and the other arm of $w$. All windows near the splice are unchanged,
and all other windows are copied exactly. Thus there are just the
old finitely many marks, whose noncentral heights stay strictly
below $b$ by convergence. The central height decreases strictly
and stays above $a$, contradicting the gap.

Inductively, singly peaked $w\in E^{(j)}$ have $m(w)\le J-j$.
For the induction step omit the finite set of ties from the
approximating sequence. For tied $w\in E^{(j)}$, $j\ge1$, this
gives $2\le m(w)\le J-j+1$. These two bounds prove (5).

## A uniform covering estimate including finite arms

For $0<r\le1$ use the two fractions $x,y$ at 0. We use $x$ on
the right, $y$ on the left. Write $l(w)=K(w)^{-2}$, with $K$
the continuant, and $l(\varnothing)=1$. On each arm stop at the
first prefix with $l\le r$. Allow an arbitrary fraction in $[0,1]$
beyond it. Use the bounded digits through both stops, a central
digit $d$, and impose
$$
                |h_0-b|\le r,\qquad h_i\le b+r
$$
at every included noncentral position. Denote the resulting
fraction pairs by $P(r)$. They include the genuine approximate
pairs $D_b(r)$ of the
[previous local estimate](../2026-12-28-assouad/README.md) for
small $r$. The following holds for all $0<r\le R\le1$ and all
intervals $I$ of length $R$ on either axis:
$$
 N_r\big(P(r)\cap(I\times\mathbb R)\big)
       \ll (1+\log(R/r))^{2J-2}.                                \tag{6}
$$
Here $N_r$ counts balls in the maximum norm. The meaning for $I$
on the other axis is by exchange of arms. For $D_b(r)$ this
strengthens a subpower bound to a power of the logarithm under
$b\notin L$. Marked windows requiring digits beyond a stop are
not used.

### Scales to be recorded

Take $r$ small, so there are at least $2k$ digits on each arm.
The included complete windows form a path in the graph and the
center is marked. For each noncentral mark $i$ record its side and
two dyadic scales
$$
 \rho_i=K(w_1\ldots w_{i-1})^{-2},\qquad
 \ell_i=\rho_i\,\max(0,b-h_i)                                  \tag{7}
$$
on the right, and use the reflected definition on the left. Use
order from the center on each side. A scale means its dyadic bin
of ratio 2, truncating outside $[r,R]$ to one symbol at either
end, including 0 at the lower end. The number of records is at most
a constant times the right side of (6).

We show a bounded covering cost for each record. Use dyadic
scales from $R$ down to $r$ and a fixed large $C>1$ depending on
the graph. Exclude the scales within a fixed factor, say $8C$, of
either end, and within that factor of any recorded dyadic bin.
There are $O_{C,J}(1)$ excluded scales. In a remaining consecutive
run denote its largest and smallest scales by $s$ and $t$.
Allowing for bin endpoints, every number in (7) is either $>Cs$
or $<t/C$. Also $t\ge Cr$ and $s$ is as small as needed. We prove
that in a box of side $s$ only $O(1)$ boxes of side $t$ are needed.
Ordinary bisection suffices at the excluded scales. There are
only boundedly many runs, and $x+y=b-d+O(r)$ permits $O(1)$ boxes
of side $R$ initially.

At scale $s$ stop each arm at its first prefix of scale at most
$s$. Denote their lengths on the right and left by $n,m$.
A step decreases scale by a factor of at most $(A+1)^2$, and
$K(uv)$ lies between $K(u)K(v)$ and $2K(u)K(v)$.
The stop cylinders on each axis have disjoint interiors and
lengths between $s/(2(A+1)^2)$ and $s$, using the full $[0,1]$
tail coordinate. Hence only boundedly many pairs of prefixes occur
in the box. Fix those prefixes and $d$. Take $C$ large enough to
have $m,n>2k$. All marks with $\rho_i>Cs$ are fully in these
prefixes, with positions determined by them. Indeed crossing to
scale $s$ requires more than $k+1$ further digits from that scale.
Conversely all marks with centers through $n-k$ on the right or
$m-k$ on the left belong to this list, by the stopping rule.
Thus an index within the list in the record identifies its actual
position here.

### A near equality inside the prefixes

If any such mark has $\ell_i<t/C$, treat it as on the right.
Let $p/q$ be its preceding convergent, so $q^{-2}=\rho_i$. By the
[finite cut identity](../2026-12-28-forms/criterion.md#1-all-denominators)
$$
           q^2|x-p/q|\,(h_0-x+p/q)=h_0/h_i.
$$
The second factor inside the product is bounded below by $b-1-r$.
In particular $|x-p/q|\ll\rho_i$. The sign of the displacement
is fixed by the prefix. From $|h_i-b|\le r+t/(C\rho_i)$ we get
$$
              |x-p/q|(b-x+p/q)=\rho_i+O(t).
$$
On that side the absolute derivative is at least $b-2>0$.
Thus $x$ is confined to an interval of length $O(t)$. The same
holds for $y$ by the central sum condition. This finishes the run
in this case.

### All those equalities have room

Suppose instead every mark in the list has $\ell_i>Cs$. Following
the two fixed prefixes allow **all** infinite continuations having
only unmarked windows after the last fixed window on each side.
The choices are independent. They are nonempty, and on each side
one choice approximates the actual fraction to $O(t)$.

To check this last assertion, follow the original digits right
through the first stop at $t$ and then a further
$B=A^{2k}+2k+2$ digits. By increasing $C$ we have these digits
since $t\ge Cr$. There is no mark from the first new window
through this extension. Such a mark would have $\rho_i\le s$
and $\rho_i\ge t/(A+1)^{2(B+1)}$, which is incompatible with
(7) for large $C$. A repeated $2k$-word in the extra path now
gives an unmarked infinite continuation retaining all digits
through the stop at $t$. Agreement through that stop costs at
most $t$. The same proof works on the other arm.

For any pair of allowed continuations every old noncentral mark
stays strictly below $b$. Indeed at $i$ the change from its own
side costs at most
$$
       l(w_{i+1}\ldots w_n)\ \le\ 4(A+1)^2 s/\rho_i ,
$$
by the continuant bounds. The other arm costs at most $s$.
Take $C>4(A+1)^2+1$ as well. The old slack exceeds $Cs/\rho_i$.
All unmarked windows force height $<\theta$. Take $s$ so small
that the new central height stays above $a$ for every choice.
The gap therefore forces the new central height to be at least
$b$ even for the two **independent minima** $x_*,y_*$.
Consequently
$$
 x_*\le x+t,\quad y_*\le y+t,\qquad
                     x_*+y_*\ge b-d\ge x+y-r .
$$
Each coordinate lies within $t+r$ of its fixed minimum. This
also costs boundedly many boxes. All requirements on $C$ were
fixed independently of $r,R$ and the record. This proves (6).

## Finite denominator tests

For $r\ge Q^{-2}$ a solution at order $Q$ with $|h_0-b|\le r$
has both arms in the stopped model. Indeed the denominator before
each digit through the stop is $<1/\sqrt r\le Q$. The
[argument for stopped arms](../2026-12-29-cutoff/left.md#a-long-segment-from-any-finite-solution)
bounds all these heights by $h_0$. In particular in an interval of
radius $B_0/Q^2$ about $b$, $B_0\ge1$ fixed, there are at most
$O_{B_0}((1+\log Q)^{2J-2})$ components of $M[Q]$.
Use (6) with $R=1$ and $r=B_0/Q^2$. Each box meets only boundedly
many Farey rectangles by spacing, and the
[one-interval property](../2026-12-29-cutoff/farey.md) applies to each.
The window here is prescribed. For the residual in **all** of a
half-gap see [the separate bound](width.md).
