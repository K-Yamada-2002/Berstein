# Reflection at the end of a maximizing word

These statements hold without an upper bound on the period or an
assumption about low heights. Suppose $a$ is a left endpoint for
$M$ or for $L$, so that $a$ belongs to that spectrum and some
interval $(a,a+\delta)$ misses it. For $M$ use all bilateral words
with $h_0=H=a$. For $L$ use centered limits along subsequences
approaching the limsup in expansions of constant $a$.
The [endpoint argument](../2026-12-28-conjugates/README.md#3-which-endpoint-words-have-quadratic-arms)
places these words in one finite overlap graph with the following
conventions.

* In the Markov case every path in the graph has $H\le a$.
* In the Lagrange case each witness lies within a strongly connected
  component, every path entirely in such a component has $H\le a$,
  and different witnesses may use different components. No bound
  $H\le a$ on all transient paths is needed.

The graph is invariant under reversal because the window condition
is symmetric. In particular the reverse of an allowed witness can
be used, possibly in a different component. The extremal outward
tails are eventually periodic. We work with **nonperiodic** bilateral
witnesses throughout. This excludes exactly the irrational endpoints
with rational square by the [trace criterion](../2026-12-28-conjugates/README.md#2-trace-degree-and-periodicity).

## Matching a cycle to a reversed cycle

Take any two outward arms of such witnesses, allowing the **same**
arm twice. Write them
$$
                   x=F_W(H_P),\qquad y=F_V(H_Q),
 \qquad H_P=[0;\overline P],\qquad m=|W|,\quad n=|V|.
$$
Here $P,Q$ are primitive and $F_d(z)=1/(d+z)$. Write $\sigma$
for left rotation of a finite word. Suppose
$$
                        \sigma^k P=Q^{\rm rev}.
$$
Then $|P|=|Q|$ is even, and
$$
 \operatorname{sgn}(x-x')=\operatorname{sgn}(y-y')
                         =(-1)^{m+n+k}.                       \tag{1}
$$
Primes indicate quadratic conjugates. In particular when $P$
is a rotation of its reverse, the sign is just $(-1)^k$
for $\sigma^k P=P^{\rm rev}$.

To prove this, orient the second witness with $y$ on the right.
Let $c$ be its central digit plus the opposite fractional arm.
Let $u$ be its actual past read leftwards at the cut just after
$V$, including the central digit in this reading, and put
$\tau=H_{Q^{\rm rev}}=-1/H_Q'$. For
$M_V=\left(\begin{smallmatrix}A&B\\ C&D\end{smallmatrix}\right)$
this gives
$$
 u=F_{V^{\rm rev}}(1/c)=\frac{A+cC}{B+cD},\qquad
 (CH_Q'+D)(c+y')=(B+cD)(1+u H_Q').
$$
The [single-arm comparison](../2026-12-28-conjugates/README.md#1-a-comparison-for-a-single-quadratic-arm)
gives $c+y'=a-(y-y')>0$, strictly by nonperiodicity. Thus
$\tau\ne u$ and
$$
             \operatorname{sgn}(y-y')=(-1)^n
                               \operatorname{sgn}(\tau-u).
$$
This is also the cut form of the earlier
[height sign comparison](../2026-12-28-locks/endpoints.md#過去を逆に読むときの共役の符号).

Orient the first witness with $x$ on the right. After $W$ and
$k+j|P|$ more digits, the continuation is $\tau$. Replace it
with $u$. For every large $j$ this follows the first path, then
the reversed second path. Indeed the periodically continued past
at that phase agrees with the entire incoming periodic half
of the reversed second word. Splice the overlap paths well
inside the common stretch, earlier than the point where the
digits first differ. In the $L$ case both components contain
this periodic cycle and hence coincide. The substituted word
therefore has $H\le a$ in either case.

The original first center is a maximum, and its value changes
strictly. Hence
$$
                    (-1)^{m+k+j|P|}(\tau-u)>0 .
$$
This proves the even length and the sign in (1) for $y$.
Interchanging the two arms uses the same $k$ since
$\sigma^k Q=P^{\rm rev}$, proving (1).

## Additional parity and arithmetic restrictions

In the Lagrange case **every** terminal period has even least
length. More generally if $\sigma^k P=Q$ with no reversal,
then $m+k-n$ is even. In fact the component containing that
cycle permits a departure from it. Otherwise strong connectivity
and the overlap labels would force all bilateral words there to be
the cycle. At a fixed phase use the same different continuation
after arbitrarily many repetitions in the two witnesses.
Changing only the right tail must lower each centered height,
so the two prefix lengths have equal parity, unchanged by one
more repetition. This argument works for $M$ as well whenever
a departure from that cycle in the graph exists.

For a rational $a$ the opposite arms $x,y$ of a single witness
generate the same field and satisfy $D_x=-D_y$ where $D_x=x-x'$.
Thus they cannot have mutually reversed periodic orbits. If both
orbits separately agree with their own reversals they must use
**opposite** reflection parities. In this case the common real
quadratic field must admit an element of norm $-1$. Indeed a
primitive even period $P$ with $\sigma^kP=P^{\rm rev}$ and $k$
even can be rotated to a palindrome, by solving $2j=k\bmod |P|$.
Its digit matrix is then symmetric, say
$\left(\begin{smallmatrix}A&B\\ B&D\end{smallmatrix}\right)$.
Its discriminant $(A-D)^2+4B^2$ is a sum of two squares and
$B>0$. The element
$(A-D+\sqrt{(A-D)^2+4B^2})/(2B)$ has norm $-1$.

For equal outgoing cycles with equal aligned parities, the same
norm condition follows even without any reflection symmetry.
After aligning the rotations, $y=g(x)$ with $g$ represented by
an integral matrix of determinant one (the prefix lengths have
the same parity). With $(C,D)$ the second row,
$D_y=D_x/N(Cx+D)$, where $N$ is the field norm.
This gives $N(Cx+D)=-1$.

Finally if both periods of a single witness have odd reflection
shift, **every other conjugate of the endpoint is strictly larger
than the endpoint itself**. Both $D_x,D_y$ are negative, so each
nontrivial allowed change to the two roots increases the sum.
The endpoint has degree two or four.
