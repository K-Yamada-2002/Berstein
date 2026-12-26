# Right endpoints of Markov gaps with finitely many marked windows

Independent continuation of [the endpoint-fiber audit](gap-endpoint-fibers.md), 2026-12-26 JST. Reviews #131 at pinned head d20e84e6142337f763224248a650604c01435490, [sieve/endpoints.md](https://github.com/K-Yamada-2002/Berstein/blob/d20e84e6142337f763224248a650604c01435490/research/2026-12-25-revisable/sieve/endpoints.md). No numerical replay or novelty assertion.

Let $(a,b)$ be a genuine bounded complementary component of $M$. Retain the finite alphabet, mark set $F$, CF notation and bounds from the endpoint-fiber audit. Thus unmarked sites have heights at most $a+2\eta<b$, markers are diagnosed by radius-$k$ windows, and every central marker has height $>a+\eta$.

**Proposition.** Every bilateral Markov witness of height $b$ which has only finitely many marked windows has two eventually periodic arms. In particular, if $b\notin L$ then every witness of height $b$ is eventually periodic in both directions. In the latter situation $b$ has algebraic degree $1,2,$ or $4$; if a witness attains its maximal height twice, its degree is $1$ or $2$.

This is distinct from the upper box dimension zero theorem, which permits infinitely many marked windows and does not assert quadraticity. A statement about the endpoint itself does not decide whether a genuine gap exists.

## 1. One maximum

If markers are finite, the maximum $b$ is achieved at a marker in a finite interval. If there is just one maximum, translate it to the origin. Choose cuts far past all markers in the right arm, tracking the $2k$ digits immediately before the cut and the cut parity. There are finitely many such records. At two cuts with the same record, the outer infinite tails can be interchanged (in either direction, keeping the remaining inner arm fixed). All windows centered beyond the replaced cut, or crossing the cut, remain unmarked: they are copied from unmarked windows beyond the donor cut with the same incoming $2k$-digit state. All original markers remain unchanged as windows. For cuts sufficiently far, every old marker other than the origin still has height strictly less than $b$ by continuity and the finite positive minimum gap from $b$ among those old markers. The new original-center height remains above $a$.

If the two residual fractional values differ, the parity equality gives the same strict monotonicity for the two prefix CF maps; at one of the cuts the swap strictly decreases the original center. Heights outside the old finitely many marks stay at most $a+2\eta<b$. Thus the new Markov value is strictly between $a$ and $b$, impossible. Therefore the two residual CF fractions are equal. Uniqueness of their infinite expansions makes the right arm eventually periodic. Repeat on the left.

## 2. Two maxima

Let the first and second maximum occur at $i<j$. If the intermediate word matrix is $(p\ q;r\ s)$ with determinant $\sigma=\pm1$, define
$$U=u_i+x+q/s,\qquad V=u_j+y+r/s,$$
where $x=[0;u_{i-1},\ldots]$ and $y=[0;u_{j+1},\ldots]$ are the extreme exterior fractions. The two-center identity gives
$$h_i=U+\sigma/(s^2V),\quad h_j=V+\sigma/(s^2U).$$
Equality is equivalent to $U=V$, because the coefficient $1+\sigma/(s^2UV)$ is positive. In particular $x-y$ is a fixed rational $p_0/q_0$ ($q_0>0$). Both common heights are strictly increasing in $U=V>1$.

Read both exterior arms outward, always appending one digit to the arm with smaller current continuant denominator (arbitrary deterministic tie break). Both lengths tend to infinity, and the ratio of the two denominators stays in $[1/(A+1),A+1]$ by the recurrence and the finite alphabet. Let current prefixes be $P,Q$, and let $M_P,M_Q$ be their CF matrices. The integer matrix
$$G(P,Q)=\operatorname{adj}(M_P)\begin{pmatrix}q_0&p_0\\0&q_0\end{pmatrix}M_Q$$
in projective coordinates maps the residual right value to the residual left value. Its entries belong to a fixed finite set. Indeed each column $(m,n)^T$ of $M_P$ satisfies $0\le n\le d_P$ and $|m-xn|\le1/d_P$, where $d_P$ is its continuant denominator. This follows from $x=(a z+b)/(c z+d_P)$ with $z\in[0,1]$ and determinant $\pm1$: $|a-xc|=1/(cz+d_P)$, and $|b-xd_P|=|a-xc|z$. Analogously $|m'-yn'|\le1/d_Q$. The entries of $G$ are, up to sign,
$$n(q_0m'+p_0 n')-m q_0 n' =q_0\{n(m'-yn')-n'(m-xn)\},$$
with absolute value at most $q_0(d_P/d_Q+d_Q/d_P)\le 2q_0(A+1)$.

In addition to $G$, record each arm's parity and its last $2k$ outward digits. One finite record recurs infinitely many times, arbitrarily far in both arms. At any two sufficiently late occurrences, interchange the *pair* of residual tails, in either direction. The equality relation $x-y=p_0/q_0$ is preserved because the two residual relations have the same projective matrix $G$. The cuts share $2k$ incoming digits, so no new marks appear; and all other old markers have heights still strictly below $b$ by uniform continuity. The center pair remains above $a$. If the left residual fraction differs between the two occurrences, equal parities ensure one direction of simultaneous interchange strictly decreases the left exterior fraction $x$. It also strictly decreases $y$ because their difference is unchanged. Both common maximal heights decrease strictly by the two-center formula. Thus every height of the new word is bounded strictly below $b$ but its centers exceed $a$, contradiction. Consequently the left residual fractions must be equal. Then so are the right residual fractions, since $G$ is invertible ($\det G\ne0$). Both arm lengths have increased between occurrences chosen sufficiently far apart; equality of the respective infinite CF suffixes makes both eventually periodic.

When there are at least three positions of height $b$, the already established [three-equal-height theorem](../../research/2026-12-25-height-multiplicity/README.md) forces bilateral periodicity. A periodic word attaining $b$ produces infinitely many marked windows of course, so this case is actually incompatible with the finite-marker hypothesis.

## 3. The special case $b\notin L$

An infinite sequence of marked centers in the positive direction gives positive-direction limsup at least $a+\eta$ and at most $b$. This limsup belongs to the classical Lagrange spectrum: use the one-sided CF of the right arm, since the finite left tail converges uniformly to the bilateral left fraction's value in the far positive direction. As $L\subset M$ and there are no Markov values strictly between $a$ and $b$, the limsup must equal $b$. The same holds in the negative direction by reversing the bilateral word. Hence if $b\notin L$ all of its witnesses have finitely many marked windows and are covered by sections 1--2.

An eventually periodic irrational CF tail is quadratic, so $b$, their sum plus a digit, belongs to a multiquadratic compositum of degree at most four. Intermediate subfield degrees divide four, hence the possible degrees are 1, 2, 4. For two maxima the exterior fractions differ by a rational and therefore belong to the same quadratic field. The formula for either common maximum then places $b$ in that field, of degree at most two.

## Audit scope

The proof requires actual Markov gaps and actual strict finite markers. It is independent of the all-2 component assumption and all dimension/pressure calculations. It does not assert that every right endpoint has finitely many markers; if $b\in L$, infinitely many markers may occur, and the finite-marker argument does not apply there. The near-height box-cover theorem applies without this restriction. The still-unreviewed analytical stack #130--134 is not accepted by this result.
