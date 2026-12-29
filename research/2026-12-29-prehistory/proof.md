# Exact optimization for guards around the peak

Use $A,B,P,X,Y$ from the [statements](README.md), and write
$\langle w\rangle=[0;w]$ for an infinite digit string.
At the distinguished edge labelled 3 let $x,y$ denote the
inward and outward tail fractions. Write $x_*=\langle X\rangle$,
$y_*=\langle Y\rangle$. A left match of length $k$ requires the
first $3+k$ inward digits to agree with $X$ **without leaving
the reversed graph of the arm**. A right match of index $n$
requires the first $7+n$ outward digits to agree with $Y$.
The edge already specifies the activation from ordinary state 8
three places earlier. Condition $(k,n)$ excludes the simultaneous match.

## The two lists

Use $x_k$ for the largest possible inward value upon failing
the left match and $y_n$ for the corresponding outward value upon
failing the right match. We include limits of admissible readings.
Let
$$
 C=13213111111,\quad Z=(1113)^\infty,\qquad
 (E_0,E_1,E_2,E_3)=(23,12131133,1333,1322131123).
$$
The strings inside the brackets giving $x_k$ are

|$k$|inward reading|
|---|---|
|7–9|$A[:9]\,C\,13\,Z$|
|$10+4j,11+4j,12+4j$|$A P^j C\,3\,Z$|
|$13+4j$|$A P^j E_3 P^\infty$|

For $k\le6$ either no failure is possible or $3+x_k+y_*<4.3115515$.
Here and below $j$ ranges over nonnegative integers.
The strings giving $y_n$ are

|$n$|outward reading|
|---|---|
|4|$121122122123\,P^\infty$|
|5|$121122122112131123121123\,P^\infty$|
|6|$12112212211323\,P^\infty$|
|7|$12112212211311\,(1311)^\infty$|
|8,9|$1211221221131223\,P^\infty$|
|10|$121122122113121133\,P^\infty$|
|11|$121122122113121122131123\,P^\infty$|
|$12+4j+i$, $0\le i\le3$|$B P^j E_i P^\infty$|

In particular all entries are algebraic. The $C$ in the first
table is the **fixed connector**, read inwards from state 32.
It begins with the same digits as $P$ but cannot supply ordinary
past digits for a new condition. This is why optimizing with a
literal first-difference test on the whole bilateral sequence
gives the wrong answer for some lengths.

## Finite proof of the lists

Use [envelope.py](envelope.py). The ordinary language with its
29 extra forbidden paths has the [centered graph](../2026-12-29-window/argument.md)
with 143 states. Retain the 133 reachable from 1 or 32.
For $i\xrightarrow d j$ include the outward edge and the reversed
edge $\sim j\xrightarrow d\sim i$, with $\sim i=-1-i$. From
$\sim1$ read `11111131231` to 32 and from $\sim32$ read $C$ to 1.
All vertices used have a continuation. All fixed positions except
the center have height below 4.135 by the same outer bounds as
in the centered calculation. Digits 1 and 2 have height below 4.

For a given starting vertex, carry the set of possible current
vertices. At even depth choose the least available digit, at odd
depth the greatest one. This maximizes the fraction by alternating
lexicographic order. Retain every destination with that digit.
A repeated set and parity give a periodic continuation. A reversed
infinite reading without a connector is a limit, since each vertex
of the arm graph is reachable from a root. For upper bounds it
suffices to use the graph without checking this last fact.
`competitors` separates the 97 other edges labelled 3 by enclosing
the two fractions with their first 180 digits and continuations in
$[0,1]$. All are below 4.311548. Edge $48\to57$ gives $X,Y$.
Its first three reversed steps are uniquely $48,41,34,8$ with
labels `112`. Vertex 8 has ordinary state 8.

To fail a match, at one of its steps choose a different digit or,
on the inward side, enter a fixed connector. For each step take
all destinations of each such choice and continue greedily at
the resulting parity. On the continuing match branch keep only
reversed edges for the inward reading. This enumerates every
first failure even when an equal digit can be read on a connector.
Comparisons of two eventually periodic paths stop after the longer
preperiod and the product of the two period lengths. `losses`
does this up through $A P$ and $B P$.

After $A$ and $A P$ the surviving sets on the matching branch
are identical, of size 98. After $B$ and $B P$ they are identical,
of size 1. The parities agree in each case. Thus all *new*
alternatives during subsequent four-digit blocks repeat with
one more $P$ inserted after $A$ or $B$. Their mutual order is
unchanged. More explicitly, over one block the listed best
already comes from the first step of that block or a later one.
At the first step the previous best is strictly beaten, as checked
by the exact list comparison. At the next block boundary the
listed first step with one inserted $P$ also beats the best up to
the preceding boundary (last comparison in `losses`). Induction
gives the two lists for all lengths.

## Joint sharpness

All pairs of entries, including one or both starred values, are
simultaneously attainable as limits, while avoiding **every**
occurrence of `211312112212211` other than the one at the designated
place if present. This 15-digit block lies in every forbidden
condition considered here. We give the construction since a
largest value computed separately on two enlarged graphs alone
would give only an upper bound.

Use the arm starting at 32. A star superscript on a *finite word*
in this paragraph denotes reversal. For $x_*$ read
$(P^*)^a A^*$ before the edge and let $a\to\infty$. For $x_7$
through $x_9$ read $(A[:9])^*$, and use $13\,Z$ after root 1 on
the opposite arm. For the $C$ row with $j$ periods read
$(P^*)^j A^*$ and use $3\,Z$ on the other arm. For the $E_3$ row
read $(P^*)^a E_3^*(P^*)^j A^*$ and let $a\to\infty$.
When the opposite arm is free use all twos. In every case the
pre-edge state is 48. Now use the indicated outward word from 57.

`witnesses` reads these words with the simultaneous state consisting
of the current vertex and longest suffix that is a prefix of the
15-digit block. For any repeated word $V$, repeatedly adjoin the
images of the current finite state set under $V$ until closed.
This checks paths for all repetition counts, including the
approximating prefixes. At the distinguished edge only a completion
at offset 11 (offset 0 for the edge) is allowed. The pre-edge
pair is always `(48,"211")`, and the pair after $B$ and after
each further period is `(30,"")`. For each inward approximation
the relevant failed match remains failed. With a connector, its
location in the **actual** arm gives the failure regardless of
the digits after the cut. In all other cases an earlier wrong digit
suffices for sufficiently long approximations. These paths prove
sharpness for the combinations used below. No constraint on their
original central height is imposed.

## Optimal choices

Let $f(k)=x_*-x_k$ and $h(n)=y_*-y_n$. These are positive and
nonincreasing. For the formulas for the *drop* in the global
ceiling, take $f(k)=1$ for $k\le6$. This convention just discards
irrelevant alternatives. Indeed $3+x_*+y_4>4.3115518$ is attained
as a limit even under all the guards, and every upper bound
discarded above is smaller. Set $f(\infty)=h(\infty)=0$.

An arbitrary family reduces to a finite list
$(k_1,n_1),\ldots,(k_s,n_s)$ with first coordinates strictly
increasing and second coordinates strictly decreasing. Keep only
coordinatewise minimal pairs. There are finitely many by strict
decrease of nonnegative integers. For the empty list keep the
original ceiling. With $n_0=k_{s+1}=\infty$, the exact drop is
$$
       b-b'=\min_{0\le i\le s}\{f(k_{i+1})+h(n_i)\}.                \tag{1}
$$
Indeed let $i$ be the last guard with a matching left side, using
0 if there is none. The next left match must fail, and the right
side at $i$ must fail. Conversely, failures at these two indices
suffice for all the guards. The joint constructions give sharpness
at a minimizing index. A single guard thus gives
$\min(f(k),h(n))$. For $4\le N\le10$ the guard $(N-4,4)$ achieves
$h(4)$, the universal upper bound for the drop.

For $N\ge11$ take $k,n,e$ from the [table](README.md), with
$k+n=N+1$. The only numerical comparisons needed are
$$
  f(e)=f(k),\qquad
  0<F_N=f(k)+h(n)<\min(f(k-1),h(N-e)).                           \tag{2}
$$
The joint construction for $x_k,y_n$ survives **all** guards
$(u,v)$ with $u+v\ge N$. Indeed $u\ge k$ or $v\ge n$. It gives
$b'\ge b-F_N$. The two guards in the statement attain equality
by (1) and (2). A single guard with $u<k$ has $v\ge n$ and
drops the ceiling by at most $h(n)$. Any other has drop at most
$f(k)$. The two guards separately attain these two bounds, so
the best single drop is exactly $\max(f(k),h(n))$.

In fact for $N\ge23$ the guard $(k-1,n)$ is compulsory for any
optimal family. Here $h(n+1)<h(n)$ and the construction for
$x_k,y_{n+1}$ has height strictly greater than $b-F_N$.
To discard it requires $u\le k-1$, $v\le n$, hence precisely the
stated pair. This reasoning applies to the family of guards in
the theorem, with no claim of optimality among arbitrary words.

## Uniform comparisons

[optimal.py](optimal.py) uses rational enclosures for $11\le N<32$.
For each $N_0=32,\ldots,39$ replace $N_0$ by $N=N_0+8j$,
adding $4j$ to each of $k,n,e$. Now $k-1\ge10$, $N-e\ge12$ even
in the initial case. Every relevant difference in (2) therefore
comes from a row where replacing a tail $t$ by $F_{P^j}(t)$
is the only change. The equality between $f(k)$ and $f(e)$
persists by the lists. The same even insertion preserves the
strict comparison of $h(n+1),h(n)$ for these cases.
Here $F_w$ appends the specified continued fraction prefix $w$.

Write $z=\langle P^\infty\rangle$ and take $W=A$ or $B$.
The matrix of $F_P$ is
$\left(\begin{smallmatrix}7&24\\9&31\end{smallmatrix}\right)$
with eigenvalues $\Lambda=19+6\sqrt{10},\Lambda^{-1}$.
The denominator $D_j(t)$ of $F_{W P^j}(t)$, before canceling,
satisfies $D_j(z)=\Lambda^j D_0(z)$ and
$$
 D_j(t)=\Lambda^j\left(a+(D_0(t)-a)\Lambda^{-2j}\right),
 \qquad a=\frac{D_1(t)-D_0(t)/\Lambda}{\Lambda-1/\Lambda}.
$$
The determinant is 1. Each loss times $\Lambda^{2j}$ is thus
$$
 \frac{z-t}{D_0(z)\left(a+(D_0(t)-a)\Lambda^{-2j}\right)} .
$$
Both $a$ and $D_0(t)$ are positive. Bounding the last parenthesis
between them, `normalized` uses 180-digit continued fraction
prefixes and an integer square root for $\sqrt{10}$. All eight
cases give the strict inequalities in (2) with the right side
greater than $1.08 F_N$. The ratio of the optimal drop to the
best single drop lies in $(1.007,1.64)$ for $N\ge32$.
On each residue class the normalized losses converge to positive
constants with error $O(\Lambda^{-2j})$. This proves the asserted
asymptotics.

[direct.py](direct.py) constructs the two literal bans separately
for every $11\le N\le39$. The five-digit suffix `31213` forces
state 8. The script
checks the suffix directly from all 34 ordinary states. It starts
the new digit tests only after the roots, trims dead terminals
and checks the two optimizer fractions at every maximizing edge
by periodic digit comparison. [Columns](direct.txt) are $N$,
reachable live states, edges, candidates and ties. These 29
comparisons provide a separate check on the formulas. The
argument for arbitrary lengths uses the block calculation above.
