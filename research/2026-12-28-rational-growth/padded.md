# An intrinsic description of the exponent with exits

Here $q\in I$ is rational. For $c<q$ let $K(q,c)$ be the
set of pairs in $D_q$ that are limits of centered words with
the same center digit, eventually all 2 in both directions,
and **every noncentral height at most $c$**. There is no
constraint on the approximating central heights other than
convergence to $q$. Set $K_q=\bigcup_{c<q} K(q,c)$,
equivalently using just rational $c$. Then
$$
          \delta_2=\dim_H K_q=\dim_P K_q .                     \tag{7}
$$
In particular the lower exponent in the [growth theorem](README.md)
depends only on the dimension of this distinguished subset of
actual marked representations. It is lower semicomputable.
We do not assert that every strict representation lies in $K_q$.

## 1. A countable union of finite equation languages

Every family defining $\delta_2$ gives a subset of some
$K(q,c)$ by attaching the two endings to longer common
codes and using constant 2 tails. Increase $c$ above 4 if
needed. Thus $\delta_2\le\dim_H K_q$.

Conversely fix $4<c<c'<q$, with $c'$ rational, and take a
radius $k$ so large that $2^{2-k}<c'-c$. Test each
radius-$k$ window by its upper height over arbitrary terminal
arguments in $[0,1]$ on each side. Any window centered at a
noncentral site of any approximant in the definition of
$K(q,c)$ passes the $c'$ test by distortion. Fix the
central digit and the first $2k$ digits on each side.
Check all sites at distances 1 through $k$ with these
windows. Any farther window lies on just one arm.
Thus a finite suffix automaton on either arm can append
digits and test the newly completed window, retaining the
last $2k$ digits as its state. The graph checks distances
$k+1,k+2,\ldots$ in order. Keep only vertices from which
the all-2 vertex can be reached by legal edges. Every
prefix of a limit in $K(q,c)$ passes this extra test:
for that prefix take a matching eventually-2 approximant.
The convergence implies eventual agreement on each
fixed pair of prefixes by the one-digit gaps.

Impose the exact central equation by the
[finite rational-sum construction](../2026-12-25-general-rational-fiber/README.md)
with these two regular safety languages, enforcing the
specified initial strings. The full graph starts at the
root, chooses the active arm before reading each digit,
and determines the next state from that digit. Keep only
infinite paths. All resulting pairs, even those not
obtained in the original limit, lie in $K(q,c')$: exit
independently to the all-2 vertices after any sufficiently
long prefixes. The central test is omitted. The two
near-center tests are unchanged, the one-arm tests still
pass, and only the central height varies freely.

This describes $K_q$ exactly as a countable union of
such finite-graph sets by taking all admissible radii,
thresholds $4<c'<q$ and initial strings. For the reverse
inclusion the condition involving $c$ is unnecessary,
so one can simply enumerate all $k\ge1$.

## 2. Loops in one graph

We show that the packing dimension of each set above
is at most $\delta_2$. Each infinite path eventually
stays in one recurrent component. Fix its finite entrance
and starting state there. Beyond these the two arm
continuants are comparable to each other up to a fixed
factor at every cut, by balance in the rational graph
and the product bounds for continuants. Between any two
cuts the same comparison holds for the two intervening
words, uniformly over the component. Both lengths tend
to infinity at least linearly in edge count. The cylinder
pair after $n$ edges therefore has diameter at most
$C\ell_u\le C e^{-c_0 n}$ where $u$ is the left output
and $c_0>0$. All constants can depend on this graph.

Suppose the upper box dimension of the set with that fixed
entrance and component exceeds $b>0$. Along a sequence
$h\downarrow0$ at least $h^{-b}$ prefixes are needed
when the left scale first falls below $h$, up to fixed
constants. Indeed a stopped prefix pair fits a bounded
number of radius-$h$ balls and the left stop scales lie
in $[h/25,h]$. There are only $O(1+\log(1/h))$ possible
lengths on either arm at these stops. Select a common
pair of lengths and the same end state retaining at least
$c_1 h^{-b}/(1+\log(1/h))^2$ paths. Close each with
the same fixed path back to the starting vertex, of
uniformly bounded cost. The two output lengths are
constant across this loop list. In either arm the words
are distinct. If one output coincided for two loops, use
the same entrance and any common infinite continuation.
The exact sum forces equality on the other arm too,
hence the same digits by uniqueness and the same path
by deterministic reading.

Use all these loops as paired symbols. The state includes
the two suffix contexts, so both endings to the all-2
vertices can be fixed independently of the code. Stop
the ending after at least $2k$ twos. For arbitrary new
exteriors the only noncentral sites without a complete
tested window are twos near the ends. This verifies
the exit condition with bound $c'$ also for independent
codes. The lower derivative of every left loop is at
least $c_2 h$. Distinct first-level cylinders are separated
for this finite list. Giving equal independent probabilities
to the loops shows the dimension is at least
$$
     \frac{\log(c_1 h^{-b}/(1+\log(1/h))^2)}
          {\log(1/(c_2 h))},
$$
which tends to $b$. This proves the desired upper box
bound on each fixed choice. Countable stability for
packing dimension now proves (7), including dimension zero.
One can also enumerate finite loop lists in the above
graphs and test lower bounds using $1/(4\max Q(u)^2)$
as the minimum derivative. The construction gives lower
bounds tending to the supremum, with rational exponent
comparisons reducible to integer powers.

## 3. Why the common equation is rational

While (7) uses rationality, the finite-family definition
could be tested for a real height. In fact even the first
condition with two different constant-length choices forces
$q$ to be rational. As in [the conjugacy proof](families.md#1-definition)
double the symbols if necessary. The two even left
matrices have determinant 1, positive traces and distinct
attracting fixed points by cylinder separation. The same
properties hold on the right. In $T A_i=B_i T$ the scalar
in the matrix identity is therefore $+1$ by determinants
and traces.

The space of real matrix solutions $X A_i=B_i X$ for
both choices is one-dimensional. Indeed $T^{-1}X$ commutes
with the two left matrices. The first has two distinct
real eigenlines, so any nonscalar commuting matrix has
exactly that pair of eigenlines. The second would have
to preserve both, impossible because its positive attracting
point is different and the first repelling point is
negative. The latter sign follows from the strictly
positive entries of each even continued-fraction matrix.
Thus $T$ is a projective rational matrix by solving a
rational homogeneous linear system. Undoing the two
integer entrance transformations proves $q-a_0$ rational.
This restriction on exact common codes has no bearing
on the existence of irrational values with many
nonperiodic representations.
