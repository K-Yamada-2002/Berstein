# Ties, parity and two periodic comparisons

Independent of the numerical certificates. See the
[arithmetic note](README.md) for conventions. A *tie* here means
equality of the global maximum at two or more distinct positions.

## 1. Rational ties in arbitrary Markov words

Suppose $h_i=h_j=H=t\in\mathbb Q$, with $i<j$. Write $d_i,d_j$
for the digits, $x,y$ for the two exterior fractional tails on the
left of $i$ and right of $j$, and
$$
 \begin{pmatrix}p&q\\r&s\end{pmatrix}
 =
 \prod_{m=i+1}^{j-1}\begin{pmatrix}0&1\\1&d_m\end{pmatrix},
 \qquad \sigma=ps-qr=(-1)^{j-i-1}.
$$
The empty product is the identity. Put
$U=d_i+x+q/s$, $V=d_j+y+r/s$. Direct evaluation on the right
at $i$ and the reversed product at $j$ give
$$
 h_i=U+\frac{\sigma}{s^2V},\qquad
 h_j=V+\frac{\sigma}{s^2U}.
$$
Since $1+\sigma/(s^2UV)>0$, we have $U=V$. Thus $U$ is the
irrational root of $z^2-tz+\sigma/s^2=0$, with other root
$U'=\sigma/(s^2U)$. Both exterior tails are quadratic. If $\sigma=-1$,
then $x-x'=U-U'>t$, contrary to the single-arm comparison.
Consequently **$j-i$ is odd**. In particular no third occurrence
is possible. This parity statement uses maximality in addition
to the [equal-height identity](../2026-12-25-height-multiplicity/README.md).

When $t\ge3$, both digits are at least 2, hence $x',y'<-1$.
The exterior tails are then purely periodic starting immediately
outside the two centers. Both corresponding bilateral periodic
comparisons have a phase of height
$$
 D=U-U'=\sqrt{t^2-4/s^2}.
$$
Their periodic maxima $m_-,m_+$ satisfy
$$
 D\le m_\pm<t,\qquad
 0<t-m_\pm\le \frac{4}{s^2(t+D)}.
$$
The strict inequality follows because periodic maxima are
irrational. Thus a tie at distance $j-i$ produces points of $L$
to the left, with an explicit upper bound on the distance.
In particular if $(a,t)$ is a Markov gap with $t$ rational
and $t\ge3$, any tied generator at $t$ satisfies
$s^2\le4/(t^2-a^2)$.

For a check on the signs, insert two consecutive 3s with
$[0;\overline{1,2}]=\sqrt3-1$ on each exterior. The two
maxima equal $4$, all other sites have height below $4$,
$s=1$, and both periodic comparison maxima equal $2\sqrt3$.

## 2. Odd-distance ties force rigidity in a graph

Suppose a finite labeled graph presents bilateral words of height
at most $t$. Consider a path attaining $t$ at positions $i<j$
with $j-i$ odd. Holding the whole path through $j$ fixed, any
change of the right digit tail changes the two heights in opposite
directions. Indeed the effect on the other height is transmitted
by $j-i$ decreasing digit maps. Thus every permitted continuation
must have the same digit tail. Applying the argument to the
reversed path, the other exterior is forced too.

In particular if the path belongs to a strongly connected component,
it is periodic in digits. Close the finite path through both centers
by a return path and repeat the resulting cycle in both directions.
The forcing on each side separately shows that the cycle has exactly
the original labels on the entire line. The centers need not be
the only maxima for this argument.

For a rational left endpoint of $M$, the graph of the [main
note](README.md#3-which-endpoint-words-have-quadratic-arms) presents
the whole sublevel. A tied witness must pass between different
components and has uniquely forced exterior digit sequences.
For a left endpoint of $L$, every centered limit under consideration
lies within a strongly connected component. Thus a rational such
endpoint has **exactly one** maximizing position in each centered
limit. More generally a nonperiodic centered limit at a Lagrange
left endpoint cannot have maxima of different parities. Two
maxima of any parity in an eventually periodic word imply degree
at most two by $U=V$ and the first pair of formulas. In particular
degree four forces a unique maximizing position.

## 3. Periodic endpoints accumulated from below

Suppose $t$ is a left endpoint for $M$ or $L$, is approached by
strictly smaller values of that same spectrum and is irrational
with rational square. At least one periodic maximizing word at
$t$ has even least period and all its maximizing positions have
the same parity.

To see this, take a sequence of the strictly smaller values tending
to $t$. For $M$, choose centered realizations by taking limits of
translates. For $L$, take the corresponding centered limits of
expansions approaching their limsups. In the latter case each
centered limit has height equal to the smaller value and lies in
a strongly connected component of the graph for the **gap at $t$**.
Indeed all its windows occur arbitrarily late along an expansion
eventually following one such component. Pass to a fixed component
in the $L$ case and to a convergent subsequence of centered paths.
The limiting word has maximum $t$ and is periodic by the main note.

If two peaks in it had odd distance, then the finite edge path
between them would force both exterior digit tails by Section 2.
The approximants eventually share that path and would have the
same maximum, a contradiction. This also excludes odd least period,
since repeating one maximum at such a period gives an odd tie.
No upper bound for the surviving even periods is asserted.
