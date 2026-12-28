# A right endpoint of L with only finitely many high positions per limit

Let $b\in L$ with $(a,b)\cap L=\varnothing$ for some $a<b$. Choose
**any** irrational $\alpha$ of Lagrange constant $b$ and let $\Omega$
be the set of bilateral limits seen arbitrarily far out in its digit
sequence. Work on a finite alphabet containing the eventual digits.
The backward finite continued fraction at a far center has the same
limits as any infinite extension, so $\max_{\Omega} h_0=b$ and $H\le b$
throughout $\Omega$.

**Theorem.** Suppose some $c<b$ has the following property. Every
$w\in\Omega$ has only finitely many positions with $h_i(w)>c$.
No common bound on their number is required. Then $\Omega$ contains
a word attaining $b$ with two eventually periodic arms and strictly
lower directional limsups. Thus $b$ has degree 1, 2 or 4, and is
not an irrational square root of a rational number. If there are
two positions attaining $b$ in this word, its degree is at most 2.

In particular, if the arithmetic conclusion fails, then for every
generator and every $c<b$ some limit has infinitely many positions
above $c$. A fortiori some limit has directional limsup $b$.
For the latter assertion take $c>a$ and use that either directional
limsup belongs to $L$ by Perron's formula. These conclusions concern
right endpoints. No assumption about a coincident gap of $M$ is used.

## 1. Strict changes on finite groups of marks

Choose $\eta>0$ with $3\eta<b-\max(a,c)$. A radius $k$ suffices
for the oscillation of $h_0$ in a cylinder to be less than $\eta$.
Declare a window marked when its minimum height over all extensions
exceeds $b-2\eta$. A marked position has height greater than $a,c$,
and any unmarked one has height at most $b-\eta$. All marks are
diagnosed by the digits alone. The given sequence has infinitely many,
and each limit word has finitely many.

A strict change on a limit word with a mark is a finite substring
replacement, possibly changing length, after which $H<b$ and some
mark remains. The identity is allowed. Outside the replacement
the two infinite strings are copied exactly. We first show that
**at least one marked limit admits no strict change**.

Suppose otherwise. For each integer $r\ge1$ we can choose an integer
$R(r)>r+2k+2$, nondecreasing in $r$, with the following property
sufficiently far along the original sequence. Take consecutive marks
as a group, with first and last $s,t$, $t-s\le r$. Suppose the
$R(r)$ places on each side of $[s,t]$ contain no other marks.
Within $[s-R(r),t+R(r)]$ we can make a replacement so that

* at least one entire marked window survives inside the new block,
* every position of the new block has height at most $b-\gamma(r)$
  for some uniform $\gamma(r)>0$, provided the immediate exterior
  digits are **kept for a buffer** as detailed below,
* the first and last $2k+1$ digits of the block are unchanged.

Here is a precise buffer convention and proof. For each limit with
first mark at 0 and last mark at a fixed $m\le r$ and no other marks
outside $[0,m]$, fix a strict change. The set of these limits is
compact, since each mark is a cylinder condition. Take a radius
$j\ge 2k+1$ such that every radius-$j$ window of the changed word
bounds its center strictly below $b$ by a uniform positive amount,
over **all** extensions. Enclose the replacement and a retained mark
in a finite interval, with at least $2j+2k+2$ unchanged digits at each
end, also enclosing $[0,m]$ before replacement. Demand agreement
with the original limit on this interval. After the same replacement,
all centers at distance at least $j$ from either end have the strict
bound. In the end strips the original $k$-windows are unmarked and are
preserved as long as at least $k$ neighboring digits remain unchanged
outside. Enlarge the interval if necessary to keep the strips outside
$[0,m]$. A finite subcover for each $m$ supplies common bounds on
radii, lengths of replacements, and a common positive margin.
Sufficiently far out, a group as above with sufficiently long empty
flanks must match one of the selected cylinders. Otherwise take
flanks tending to infinity and centers tending to infinity, then pass
to a limit with exactly this group, contrary to the subcover.
An empty compact set works by the same argument. Enlarge $R(r)$ to
cover all these requirements. The extra unchanged portions out to
the block boundaries have preserved unmarked windows. Thus only
the $k$ neighboring digits at a boundary are needed. Disjoint blocks
are compatible even if adjacent, since their end strips are preserved.

## 2. Why bounded groups suffice

Partition the late marks into groups as follows. Singletons have
size 1. Put $r_1=1$ and choose increasing integers $r_n$ with
$$
 r_{n+1}>2r_n+2R(r_n)+3 .
$$
Whenever two consecutive groups of sizes $p,q$ have distance
at most $R(r_p)+R(r_q)+1$ between nearest marks, merge them.
A group of size $n$ thus has span at most $r_n$, by induction.
These are rules for **finite** merge trees on the given sequence.

There are a bound $K$ and a starting index beyond which no such
tree can have size greater than $K$. If not, take trees of sizes
tending to infinity with their first marks tending to infinity.
From the root of each tree descend at each split to its larger child,
ending at a mark $s$. The depth tends to infinity. For every fixed
$j$ the ancestor $j$ steps above that leaf contains at least $j+1$
and at most $2^j$ marks. All of them lie within $r_{2^j}$ of $s$.
Passing to a bilateral limit centered at these leaves gives at least
$j+1$ marks for every $j$ in the **same** limit, impossible.

Start beyond the bound and the finitely many thresholds for
$r_1,\ldots,r_K$. Test each consecutive pair of original marks
infinitely often, merging across a tested boundary if still present
and eligible. The group of each mark stabilizes after finitely many
merges. Adjacent final groups are separated by more than the sum
of their required radii plus 1. The initial boundary is irrelevant
after ignoring the first group. Make all replacements from Section 1.
A retained marked window per group gives a limsup greater than $a$
with a uniform margin, and the finitely many positive margins and
unmarked bounds give a limsup less than $b$. This constructs an
element of $L$ in the gap, a contradiction.

## 3. The word that cannot be lowered

Take a marked limit without a strict change. The identity shows
$H=b$. All maxima are among the finitely many marks. Three equal
heights would imply full periodicity by the
[three-height theorem](../2026-12-25-height-multiplicity/README.md),
contradicting finiteness. We spell out the finite nature of the
changes in the [Markov argument](../../theory/verified/right-end-finite-markers.md),
since an arbitrary infinite replacement need not work for $L$.

With one maximum, consider two cuts sufficiently far to its right
with the same preceding $2k$ digits and parity. If the infinite
fractional tails at these cuts differ, delete the intervening word
or duplicate it. These operations replace the earlier tail by the
later, respectively the later by the earlier. By equal parity one
operation strictly decreases the height of the maximum. All marks
stay intact, with no new marks by agreement at the seams. The other
finitely many marked heights stay below $b$ by uniform continuity
once the cuts are far enough. This is a strict change, so the tails
at repeated records agree. Thus the arm is eventually periodic.
Reverse for the other arm. This proof also applies to several maxima
all of the same parity.

For two maxima use the two-center identity and bounded integer
matrix of [Section 2 of the Markov proof](../../theory/verified/right-end-finite-markers.md#2-two-maxima).
Read outwards from the two extreme centers. Their exterior
fractions $x,y$ satisfy $x-y=p_0/q_0$ and the tied height is strictly
increasing along this relation. Use cuts with comparable continuants,
the same two parities, two incoming $2k$-blocks and the same
projective matrix for the residual relation. These records take only
finitely many values by the linked estimate. At two distant repeated
records delete the intervening words on **both** arms, or duplicate
them on both. Each choice still satisfies the relation. If the left
residuals differ, one choice lowers both maxima. Again this is a
finite replacement, keeping a central marked window, and the same
uniform margins apply. Otherwise the residuals on both sides agree by
invertibility. Choose repetitions separated so both arms have grown.
This gives the two eventual periods. The two fractions in this case
belong to the same quadratic field.

Finally the [conjugate argument](../2026-12-28-conjugates/README.md)
gives the stated degree alternatives and strictly positive normalized
trace. Full periodicity has already been excluded. The argument gives
existence of a limit of the indicated form, without asserting that
every marked limit is of that form.
