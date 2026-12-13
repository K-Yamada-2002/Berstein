# Getting to a surviving Schecker interval at 4.2

**Conditional implication.** For the three bans `131,32313,31323`,
any nonempty closed Schecker family of the kind below would give

$$
 \{21/5,17/4,30/7\}\subset\operatorname{int}(L_3\cap M_3).
$$

There is no need to search separately for a physical entry to such a
family. We have verified the access test, **not** found such a family.
The implication uses the earlier [one-band lemma](https://github.com/K-Yamada-2002/Berstein/blob/efb51a929c03c71fae419a16aa1c85601997d61c/research/2026-12-12-period12/near/returns.md#one-band-would-suffice)
and thus gives no numerical neighborhood radius.

## What can be varied

Use the [three-ban graph](https://github.com/K-Yamada-2002/Berstein/blob/efb51a929c03c71fae419a16aa1c85601997d61c/research/2026-12-13-moving-bands/README.md)
or refine its states. Write $K_i$ for the allowed fractional tails
of state $i$, whose context is the longest suffix that is a proper
prefix of a ban. The sign $\epsilon_i$ is fixed by parity. In the
coordinates $P_r(x)=x/(1+rx)$ the two sets in a row are

$$
 \epsilon_i P_r(K_i),\qquad \lambda\epsilon_j P_s(K_j).
$$

Translations and a common positive scale are immaterial. Assume the
following rules.

* There are finitely many rows. A row applies to two independent
  closed shape intervals in $[0,1]$ with rational endpoints. At each
  $(r,s)$ the allowed $\lambda$ form a closed interval between two
  continuous, strictly positive, strictly ordered functions of
  $(r,s)$. For instance, if the derivative ratio at the minimizing
  tails $a_i,a_j$ is in $[l,h]$, the endpoints for $\lambda$ are
  $l,h$ times $(1+s a_j)^2/(1+r a_i)^2$. A width ratio works too,
  since the two widths are continuous and positive.
* A row claims a closed target interval with continuous endpoints
  and strictly positive length throughout this domain. The endpoints
  can use both shapes and the ratio. For every parameter and every
  target in it, an admissible successor covers the target. It may
  vary with all three parameters and the target. The successor
  evaluates its interval with the **actual** new parameters.
* Successors append legal finite words on the two arms with positive
  total length, updating the suffix states, parities, shapes and scale
  ratio by composition. They must land in the indicated child domains.
  Symmetric storage may be unfolded so that arm labels are preserved.

As usual one can require the claimed intervals to lie in the sum
hulls. Even bounded normalized endpoints suffice. Indeed, following
a target gives nested legal prefixes. Their two scales have bounded
ratio by compactness. The scale on an arm with appended word $w$
and initial shape $r$ is multiplied by $(d+rb)^{-2}$, where $b,d$
are the entries of the second column of the matrix of $F_w$.
If only one arm grew without bound its scale would tend to zero
while the other stayed positive. Thus both grow, both scales tend to
zero, and the target is the exact sum of the two limiting values.

## Why an entry is automatic

Start at any row and follow any covered target. Let $Q$ be an upper
bound on the reduced denominators of all shape cuts. Choose $N\ge4$
with $F_{N+1}>Q$, using Fibonacci numbers $F_1=F_2=1$ here.
For example $N=70$ works for cuts with denominator at most $2^{48}$.

Continue until both appended words $u,v$ have length at least $N$.
The new left shape is in

$$
 C_u=F_{\operatorname{rev}(u)}([0,1]).
$$

Indeed a digit $d$ updates a shape by $r\mapsto1/(d+r)$.
The interval $C_u$ has adjacent rational endpoints of determinant
one and denominators at least $F_{|u|+1}$. Every reduced rational
in its interior has denominator at least the sum of theirs. Hence
**no cut touches this cylinder**, even at an endpoint. The entire
cylinder is inside the reached shape interval. The right arm has
the same property.

Since no ban starts in 2, $22u,22v$ are legal. The last four digits
already determine each continuation language. Choose inside $C_u,C_v$
the shapes with infinite past consisting of 2s before these words.
Take an interior scale ratio there and a nondegenerate compact
interval strictly inside the reached target interval. By continuity
both fit throughout a product of shape neighborhoods and an open
ratio interval. Prepend enough 2s to $u,v$ to fit the *whole*
backward cylinders in these neighborhoods. This does not change
the continuation languages. The two signs are free inputs to the
earlier lemma. This gives exactly its hypothesis (4), proving the
implication.

The argument does not require the starting row itself to be physically
reachable. It does require the actual successor condition at every
step. A finite positive-error table or one surviving deletion sweep
does not meet that hypothesis.

## Exact cuts for the current graph

[access.py](access.py) regenerates and audits the original three-ban
graph. Write $[l/U,h/U]$ for a printed shape interval, $U=2^{48}$.
For $m$ equal parts use integer cuts
$l+\lfloor k(h-l)/m\rfloor$, then divide by $U$ and intersect
with the exact shape interval. Number the pieces from zero.

| Parts $m$ | Side pieces | Pieces reached | Longest suffix needed after `22` |
|---:|---:|---:|---:|
| 1 | 26 | 26 | 5 |
| 2 | 52 | 52 | 5 |
| 4 | 104 | 100 | 6 |
| 8 | 208 | 182 | 7 |

For each entry in [the table](access.json), the word $u$ means that
$22u$ has the required suffix context and last two digits, and
$F_{\operatorname{rev}(22u)}([0,1])$ lies more than $1/U$ inside
both printed cuts. The geometry audit bounds the original rounding
error by less than this. An empty string is a valid witness.
A null entry is excluded by a second calculation. All legal final
words $v$ of length seven are enumerated without fixing the earlier
past. For both parities the closed interval
$F_{\operatorname{rev}(v)}([0,1])$ misses every null piece with
that context and last two digits, including the cuts. Both parities
are possible in the witness test because one may choose the earlier
length before the two separating 2s.

Thus no null piece is needed after both arms have grown by seven
digits. For eight parts one can search over $182^2=33124$ ordered
pairs in place of $208^2=43264$, a reduction of $15/64$ before
ratio bins. If a box meets a cut, it must still be covered wherever
the claimed assertion requires it. Simply deleting a child that was
part of a covering chain would not verify the revised table.

Run from the repository root with Python 3.10+ and assertions.

```sh
here=research/2026-12-13-successor-ranges
python3 -B "$here/access.py" | diff -u "$here/access.json" -
```
