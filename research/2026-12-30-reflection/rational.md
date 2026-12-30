# Six necessary windows for a rational left endpoint with low tails

Let $T=M$ or $T=L$ and suppose
$$
      4.1\le a<b\le4.312,\qquad a\in T,\qquad (a,b)\cap T=\varnothing .
$$
Use the [centered witnesses](signs.md) for that spectrum. In particular
the $L$ assertion uses limits along expansions attaining a limsup,
not arbitrary Markov representatives. Put $\epsilon=10^{-4}$.
The [mesh bound](../2026-12-28-mesh/README.md) implies
$0<b-a<10^{-13}$.

## A single low arm, including for L

Suppose $\limsup_{n\to\infty}h_{2n}\le b-\epsilon$ on the right.
The case on the left uses reversal. The entire word cannot be
periodic since its centered maximum would then occur infinitely
often at even positions. For $M$ the [earlier left endpoint
argument](../2026-12-28-parity/table.md#3-空白の左端への利用)
applies directly. We first supply the extension needed for $L$.

The arm is eventually periodic by the gap. Its periodic comparison
has $H\le a$ and one low parity, as does its reversal.
[Termination](padded.md) gives a path from its cycle to the 2
cycle with $H<b$, and a path back by using the reversal and
reversing the result. For either exceptional cycle an actual
departure below $b$ exists because the witness enters the orbit
without being periodic and the orbit agrees with its reverse
up to rotation.

Choose a threshold $u<b$ greater than $a$ and the heights of both
connecting paths. For every large $k$ the [graph](frequency.md)
$A(u,k)$ has all bilateral heights below $b$. The centered limit
lies in a strongly connected component. Indeed its generating
expansion eventually stays within a component of this graph,
since its limsup is $a<u$. All finite parts of the limit are
obtained there. The component contains the terminal cycle, hence
the 2 cycle as well by the two connections.

Consequently $a\in S$. Close successively longer central blocks
by paths through the 2 cycle and arbitrarily many 2s in such
graphs, with $k\to\infty$. The periodic maxima are less than
$b$, hence at most $a$ by the gap, and converge to $a$. This is
the [principal criterion](../2026-12-28-components/support.md#2-principal-heights).
In fact the original witness can be used in the following test.
If changing only a right tail gives a word with
$a<h_0\le H<b$ terminating in all 2s, increase $u$ to exceed
this cost as well. The changed word enters the 2 cycle and
comes from the original component. It therefore lies throughout
in that component. Periodically close a long block around its
center to obtain a value of $L$ in $(a,b)$, a contradiction.
The original component contains the unchanged left-infinite
part because the graph uses finite windows.

It follows for both spectra that the **increasing** cut on the
right in alternative 1 of [the lemma](padded.md) is impossible.
It would raise $h_0$ strictly by parity, since we have chosen
even positions as A. In switching from 3s to 2s, keep that
strict increase by waiting sufficiently long. Thus the outward
period must be one of the 334 table entries with its first digit
at an even position and its $b$ interval containing $b$.
Its maximum is at most $b-\epsilon$. The same obstruction applies
to any strictly sub-$b$ departure from that oriented period
which raises the preceding even heights and terminates in all
2s. Move the departure out along the ray as in the lemma.

## If both arms are low and a is rational

Assume now $a\in\mathbb Q$ and
$$
            \limsup_n h_{2n}\le b-\epsilon,\qquad
            \limsup_n h_{-2n}\le b-\epsilon
$$
where both limits are taken as $n\to+\infty$. Both arms have
the **same outward period** in the following list, up to
even rotations. For the indicated row, $\ell\le b\le h$.
Thus $\ell-10^{-13}<a<h$ as well.

|period|$\ell$|$h$|
|---|---:|---:|
|`2231223123`|4.120130795959|4.120131621326|
|`12233132`|4.136294505005|4.136310043496|
|`122132333132`|4.137790982397|4.138359722210|
|`13313231`|4.205010043772|4.205059921848|
|`21323133`|4.207852585439|4.208015900764|
|`11311231`|4.229508876320|4.229509640051|

This is a restriction on **left** endpoints. The
[four-period test for right endpoints](../2026-12-28-parity/arithmetic.md)
requires a global bound on the other parity in its rational
case. Here both limsup bounds concern only the parity of the
central maximum, and allow other high positions anywhere in
the finite middle.

## Verification

1. With $x,y$ the two fractional arms we have $D_x=-D_y$
   in the notation of [reflection](signs.md), and equal
   quadratic fields. Each period generates the field of
   $\sqrt{\Delta}$ for its matrix. Among table pairs with
   overlapping $b$ intervals and $\Delta_P\Delta_Q$ a square,
   [checks.py](checks.py) confirms that all 390 ordered pairs
   are the same period or a parity-preserving reversal.
   Mutually reversed orbits are impossible by (1) of
   [the sign proof](signs.md), even if the table uses a power
   of the primitive period. Thus $P=Q$ and $P$ is not a rotation
   of its own reverse.
2. The aligned prefix lengths are both odd, so the equal-period
   norm restriction applies. If $r+s\sqrt{\Delta}$ has norm
   $-1$, then $s\ne0$ and $\Delta=(r/s)^2+(1/s)^2$. Exclude
   an odd exponent at a prime $3\bmod4$ exactly as in the
   [earlier arithmetic test](../2026-12-28-parity/arithmetic.md#1-周期体ノルム).
   It suffices to try odd divisors through 400000 and use
   the odd part modulo four. This keeps 18 rows before imposing
   absence of reflection, nine after it.
3. On the nine periods `UP` specifies phase and prefix for
   an increasing departure ending in 3s. Let $w$ consist of
   the 40 or 41 preceding periodic digits, starting at an A.
   Let $s$ be the prescribed prefix, including the changed
   digit. The direct bound uses $z=ws3^{18}$. Check the
   [two upper arm bounds](padded.md#direct-cuts-in-both-directions-at-331-periods)
   at each 3 in $ws$ at index at least 18. Include also
   $3D+\max I(\varnothing)+\max I(3^{18})<4.1D$ for the new
   run of 3s. Earlier sites have at least 22 unchanged following
   digits, with oscillation at most $1/F_{23}^2<\epsilon$ for
   Fibonacci numbers $F_1=F_2=1$. Thus they are strictly below
   $b$ by $m\le b-\epsilon$. Hence $Db$ cannot exceed the
   computed direct bound. Otherwise this departure could be made
   far out, switching to 2s, in contradiction to the single-arm result. The lower bound $Db\ge L$ already
   rules out the 24-letter row.
4. For four periods use the arm with $D_x>0$. The actual
   word, read **inwards** towards the center, changes the
   periodic continuation and raises the heights at all
   sufficiently far even positions by the
   [height sign identity](../2026-12-28-locks/endpoints.md#過去を逆に読むときの共役の符号).
   Hence the first change is an increase at an even position
   or a decrease at an odd one. Take the reversal preserving
   the color of each digit and try every phase and every such
   first change. Use the 40 or 41 preceding periodic digits,
   then try arbitrary ternary extensions up to length 24
   including the mismatch. At each step `check_floor` prunes
   only if at a 3 the sum of the digit and the **lower**
   bounds for both arms already strictly exceeds the stated
   floor. No reduced cap on either parity is used in this
   part. The trees are exhausted with 29, 29, 43 and 31
   nodes. Hence $a$, and a fortiori $b$, exceeds each
   applicable floor. This excludes `11311132` and `2132213223`
   and raises the lower bounds for their reverses.

The final nine [output lines](ends.txt) enclose $10^{12} b$
outwards. Only at these final comparisons are decimal endpoints
used. A surviving row gives no existence claim.
