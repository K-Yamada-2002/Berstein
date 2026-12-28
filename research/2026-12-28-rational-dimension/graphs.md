# A sharp exponent for approximating the full sublevel at every rational

Use a fixed digit bound $A$ sufficient for $X_{q+1}$ or the
chosen restricted alphabet. Set $X_t=\{H\le t\}$. For small
$\epsilon>0$ consider the inclusions
$$
                   X_{q-\epsilon}\subseteq Y\subseteq X_{q+\epsilon}.
                                                                    \tag{16}
$$
Let $b(\epsilon)$ be the smallest number of forbidden words for
any such $Y$ defined by a finite list. Let $v(\epsilon)$ be the
smallest number of vertices for any such $Y$ presented by a
finite directed graph, one digit per edge, allowing nondeterminism.
We minimize independently. A graph presents the digit sequences
of all its bilateral paths. Let $m(\epsilon)$ minimize the longest
forbidden word length, taking zero for the empty list.

For **every rational** $q$, with $\delta=\dim_H D_q$ as in
[the theorem](README.md),
$$
 \lim_{\epsilon\downarrow0}
    \frac{\log(1+b(\epsilon))}{\log(1/\epsilon)}
  =\lim_{\epsilon\downarrow0}
    \frac{\log(1+v(\epsilon))}{\log(1/\epsilon)}
  =\delta .                                                       \tag{17}
$$
If $\delta>0$ then $m(\epsilon)\asymp\log(1/\epsilon)$.
All these assertions still hold if either threshold in (16) is
replaced by $q$. This concerns a description of the full sublevel.
A certificate exhibiting selected words in an interval can be smaller.

At $4.1$ the [more precise size theorem](../2026-12-20-fiber/size.md)
also gives the logarithmic factor for vertices and the leading
coefficient for $m$. We do not assert those refinements in general.

## Upper bounds

Use $(a,a+\epsilon)$ for the requested inner and outer thresholds,
taking $a=q$ or $q-\epsilon$. Start with the full alphabet and
decrease a parameter $r$ by successive halvings, from
$r_0\in(1/2,1]$ down to $r=\epsilon$ exactly. At step $r$, keep
the earlier prohibitions. At a central letter stop each arm at
the first prefix $w$ having $Q(w)^{-2}\le r/8$. For each resulting
finite centered word occurring in the previous subshift, compute
the upper height at the center using $[0,1]$ for both residual
arguments. Add that word to the forbidden list if the result
exceeds $a+r$. No occurrence in $X_a$ is lost, since the possible
width is at most $r/4$. Every surviving word has all heights
at most $a+r$. Thus by induction the final subshift works.

At every step after the first, a word added has some occurrence
with all heights at most $a+2r$ and central height above $a$.
Consequently its pair belongs to $D_q(2r)$. Each stop has size
$Q(w)^{-2}\asymp r$, and distinct stopped prefixes on the same
arm give separation $\gg r$ by first digit disagreement in the
invariant hull. So each ball of radius $2r$ accounts for only
boundedly many such words, including the choice of central letter.
The first step costs a constant. By (2) and geometric summation
the total number added is $O_\eta(\epsilon^{-\delta-\eta})$
for every $\eta>0$. Each has length $O(\log(1/\epsilon))$.
Keeping the longest suffix that is a proper prefix of a listed
word, rejecting a completed prohibition, gives a presenting
graph of at most one plus the sum of the lengths. Indeed every
avoiding sequence has those suffix states, and a forbidden
occurrence cannot be read through any starting state.
This proves both upper exponents. The occurrence test on the
previous finite graph is effective. It requires a path extendible
in both directions, checked by reachability from and to cycles.

## Lower bounds

Suppose $\delta>0$ and take any $0<s<\delta$. Use a strict loop
family of dimension greater than $s$ with common margin $\sigma>0$.
After a fixed number of initial loops common to the whole family
both arm prefixes can be taken arbitrarily long with no change of
dimension. Denote the resulting left projection by $K$. For $x,y\in K$
let $W(x,y)$ have left arm $x$, right arm $q-a_0-y$ and center
$a_0$. Its central height is $q+x-y$.

Choose a fixed radius $k$ so words agreeing through that radius
at a site have heights differing by less than $\sigma/4$ there.
Use common prefixes of at least $k$ digits on the two arms. Every
noncentral site of every mixed word then has height at most
$q-3\sigma/4$. Indeed compare on each half with its own original
word. At small $\epsilon$, take at least $c_s\epsilon^{-s}$ points
in $K$ separated by more than $2\epsilon$ by the lower box bound.
Order them increasingly. In the following, indices are positions
in this order.

For vertices, use pairs of successive points $x_{2i},x_{2i+1}$
starting at index zero. All $W(x_{2i},x_{2i+1})$ must be presented.
Pick a vertex immediately after the center on each presenting
path. Repetition of a vertex permits joining the larger left
arm to the right arm from the earlier pair, giving height above
$q+\epsilon$. Thus the vertices are distinct.

For forbidden words, group the ordered points by fours and
write them $x_0<x_1<x_2<x_3$ within a group. The excluded word
$W(x_2,x_1)$ must contain some prohibition. It agrees with the
required $W(x_0,x_1)$ on the right and $W(x_2,x_3)$ on the
left, including the common prefixes on the other side in each
case. Thus the prohibition must include the center and its entire
radius-$k$ window. A prohibition used twice within the argument for
two different groups must have the center at exactly the same
offset both times. Otherwise a noncentral site would have the
same radius-$k$ window as a center of height above $q+\epsilon$,
contradicting the margin. At the same offset the prohibition
would occur also on joining the earlier left arm with the later
right arm, which is required. Thus the number of prohibitions is
at least the number of groups, regardless of allowed word length.

For the length lower bound take four different points in the
same family and prepend $n$ more copies of one fixed loop before
their varying loop codes. The two coordinate prefixes gain at
least $n$ digits each. In the left coordinate all separations
remain at least $C_1e^{-C_2n}$ by the lower derivative bound,
with fixed positive constants. Take $n$ a sufficiently small
positive multiple of $\log(1/\epsilon)$, rounded down, so they
still exceed $2\epsilon$. Reorder the four points. The same
prohibition argument now forces a word of length at least $2n+1$.
This completes (17) and the length comparison.
