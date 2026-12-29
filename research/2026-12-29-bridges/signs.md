# A sign test by conjugation

Let $a,b,A,B$ and the joins be as in
[the orbit theorem](graph.md). Write the two facing heights
as
$$
         b=S+u=T+v,
$$
where $u$ is the right fractional arm at the last peak of $A$,
$v$ the left fractional arm at the first peak of $B$, and $S,T$
are the respective digits plus the exterior arms. For a quadratic
fraction $z$ denote its conjugate by $z'$ and put $D_z=z-z'$.
The [one-arm comparison](../2026-12-28-conjugates/README.md#1-a-comparison-for-a-single-quadratic-arm)
gives $D_z\le a$ for either arm of either peak since both
limsup values are at most $a$ and $a>4$.

For a join at the given alignment take the product on the digits
strictly between those peaks,
$$
       N=\prod_i\begin{pmatrix}0&1\\1&w_i\end{pmatrix}
          =\begin{pmatrix}p&q\\r&s\end{pmatrix},\qquad
             \sigma=\det N .
$$
We claim that the changes at the two peaks in the join have
signs, in order,
$$
               -\sigma\,\operatorname{sgn}D_v,\qquad
               -\sigma\,\operatorname{sgn}D_u                     \tag{2}
$$
for all sufficiently large separations of that parity.

Cut inside the common periodic part, writing $N=UV$. Let $f,g$
be the forward and backward fractions of the bilateral period
at the cut. Then $f'=-1/g$ by the period matrix and its transpose.
For the usual fractional linear action $u=U(f)$ and $v=V^t(g)$.
In particular $u,v$ belong to the same quadratic field. Since
$V(-1/V^t(z))=-1/z$ in projective coordinates, we have
$$
         u=N(-1/v'),\qquad v=N^t(-1/u').
$$
In the actual join the fractions are $N(1/T)$ and $N^t(1/S)$.
Subtracting gives the exact changes
$$
 \Delta_A=\frac{-\sigma(T+v')}{(r+sT)(r-sv')},\qquad
 \Delta_B=\frac{-\sigma(S+u')}{(q+sS)(q-su')}.
$$
Now $T+v'=b-D_v>0$, $S+u'=b-D_u>0$, and $r/s\to v$, $q/s\to u$.
Neither $D$ vanishes, proving (2).

## Consequences for the path length

Each edge requires opposite signs for $D_u,D_v$. If the common
period has odd minimal length, one can choose either parity.
Equal signs would then allow both changes to be negative, which
is impossible. If it has even minimal length, the parity of
the alignment itself is fixed.

In particular **$k=1$** in either of the following cases.

1. $b$ has degree four. Each decomposition of $b$ as an integer
   plus two quadratic fractions uses two distinct quadratic fields.
   The compositum has degree four and equals $\mathbb Q(b)$. The
   facing fractions belong to the same field $K$ by the cut identity.
   In any expression for $b$ the component in the rational line
   $\mathbb Q\sqrt{D}$ of this field ($K=\mathbb Q(\sqrt{D})$,
   $D$ squarefree) is unique. Indeed use the basis
   $1,\sqrt{D},\sqrt{E},\sqrt{DE}$ of the biquadratic field.
   Any other quadratic subfield supplies one of the other two
   lines, by the independent sign changes. Hence $D_u=D_v$.
   Condition (E) here is automatic.
2. $b$ is quadratic with $b-b'\ge a$ and (E) holds. The two
   arms at each peak must be in the same quadratic field and
   their $D$ values sum to $b-b'$. Each is at most $a$ and
   nonzero, so both are positive.

In these cases [the exponent](rate.md) is exactly two. This
includes the outermost retained point below $b$ even if the
accepted set has several components. In particular the quartic
case needs neither a one-arm graph classification nor a separate
tie test.

## When a fixed graph can certify a minimum

Under the hypotheses of the orbit theorem, $k=1$ is also
equivalent to the following entirely local property.

* Some subshift of finite type containing $X_b$ has no
  **individual** site height in $(b-\rho,b)$ for some $\rho>0$.

For necessity, if the property fails, take successively the
overlap graphs of all windows actually occurring in $X_b$,
with radii tending to infinity. There are bilateral paths in
these graphs with $h_0<b$ tending to $b$. Every limit, even after
translations, belongs to $X_b$. Pass to a limiting word at the
origin and take a decreasing arm on a subsequence, as in
[isolation](graph.md#isolation). The first propagation step
through the identification of the edge uses only the decrease
and membership of limits in $X_b$. The bound on the approximants'
heights at the new vertex is needed only to continue past it.
Thus we get an edge, contrary to $k=1$.

Conversely any fixed subshift of finite type containing $X_b$
contains all sufficiently widely separated joins. With an edge,
the height at the indicated peak of $A$ is below $b$ and tends
to $b$, impossible. This proves equivalence.

Such a finite graph can be replaced by a finite list of strict
height exclusions. Namely take all windows of a large radius
whose minimum central height is $\le b$ (and restrict to the
bounded alphabet). For sufficiently large radius their overlap
graph presents a subset of the given subshift. Otherwise we
could center at a forbidden block of that fixed subshift and
pass to a limit of increasing radii to obtain a forbidden
occurrence in $X_b$. Each omitted window forces a height
strictly greater than $b$, so some common positive slack remains.
In the retained graph the site bounds are checked by refining
a fixed central window until its heights never straddle both
sides of the missing interval. With that window fixed the two
tails are independent and their extrema are eventually periodic
by the [finite graph argument](../2026-12-28-conjugates/README.md#3-which-endpoint-words-have-quadratic-arms).
Thus in the quartic case a finite strict pruning proof with a
central greedy minimum **must exist**. This is an existence
result at a given gap. It supplies no uniform window size and
does not locate any new gap.
