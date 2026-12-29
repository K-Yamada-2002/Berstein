# Uniform minimum-test word bounds

This is an independent reconstruction of the input to the periodic normalization theorem
in [owner PR #152, pinned d033d083c72163eeab462edecc7afaa7b6a92c3f](https://github.com/K-Yamada-2002/Berstein/blob/d033d083c72163eeab462edecc7afaa7b6a92c3f/research/2026-12-28-periods/README.md).
The argument uses the elementary continuant identities and the previously independently
verified [binary threshold check](../grid-pressure.md#1-elementary-pressure-and-exact-binary-threshold)
at exponent $D=11/20$. No analytical claim from the proposed downstream
absolute-continuity, fixed-ceiling or tangent proofs is used.

Throughout, fix an integer $A\ge4$, the alphabet $\mathcal A=\{1,\ldots,A\}$,
and $t\in[A,A+1]$. All constants may depend on $A$, but not on $t$.
For the actual bilateral sublevel shift $X_t$, put $s_t=d(t)=\dim_H X_t^+$.
A digit $A+1$ in an actual sequence is impossible at these thresholds.
Write $W_n(t)$ for its words of length $n$, and $V_n(t)$ for words
whose minimum height at **each separate site** over arbitrary two-sided
$\mathcal A$-extensions is at most $t$. The exteriors for distinct sites may
differ. The family $V$ is factorial (deleting outside letters can only
decrease a minimum), reversal-invariant, and contains $W$. Put
$\ell_v=Q_v^{-2}$, $x_v=F_v(0)$, $r_v=x_{v^{\rm rev}}$, where
$F_i(x)=1/(i+x)$, and extend by $\ell_\varnothing=1$. Write $C_A=(A+1)^2$.
The following inequalities will be needed:
$$
 \ell_u\ell_v/4\le\ell_{uv}\le\ell_u\ell_v,\qquad
 C_A^{-|v|}\le\ell_v\le2^{1-|v|},\qquad
 \ell_{vi}\ge \ell_v/C_A,\qquad
 |F_v'(x)|=\ell_v(1+r_vx)^{-2}\quad(0\le x\le1).
$$
They follow from the continuant product formula and its growth at the
minimal digit 1. In particular extending a fixed block costs an absolute
constant for each specified additional digit. Infinite tails of this
alphabet lie in the invariant compact interval
$J_A=[1/(A+1),(A+1)/(A+2)]$. Its first-level branch intervals are
strictly separated.

We prove:
$$
\begin{split}
 d(t)&>D,\qquad 0\le d(u)-d(t)\le C(u-t)^{d(u)} \quad(t\le u\le A+1),\\
 1\le \sum_{W_n(t)}\ell_v^{s_t}
 &\le \sum_{V_n(t)}\ell_v^{s_t}\le C,\qquad
 \sum_{v\in \bigcup V_n(t),\ h/2<\ell_v\le h}\ell_v^{s_t}\le C. \tag{F}
\end{split}
$$
The total weight of words of each sufficiently long fixed length that are
safe under **every** exterior in $\mathcal A$ is bounded below by a
positive constant, at the exponent $s_t$. A word passing the minimum
test is not assumed to be an actual word.

## 1. Pressure and a uniform loss for unsplit trees

For a closed shift $Y$ on this alphabet the pressure
$P_Y(s)=\inf_n n^{-1}\log \sum_{W_n(Y)}\ell_v^s$ exists by
submultiplicativity. Its strict monotonicity in $s$ follows from the
upper and lower exponential bounds for $\ell_v$. Its zero is the
Hausdorff dimension of the one-sided projection: negative pressure gives
cylinder covers of arbitrarily small total dimension-weight; conversely
for $s>\dim_H$ a small interval cover yields a prefix-cylinder cover of
total $s$-weight $<1$. Indeed first-stop cylinders at scale $h$ have
scale in $(h/C_A,h]$ and are separated by a constant times $h$ on
$J_A$: their first differing digit's ancestor scale exceeds $h$, and
bounded distortion transports the first-level gap. Only boundedly many
meet an interval of width $h$. Compactness makes the cover finite.
Parse a finite admissible word by such cylinders in any actual infinite
extension, dropping the final incomplete block of bounded length.
The total weight over all lengths is bounded by a geometric series times
the finite remainder sum. Thus some length sum is $<1$, giving negative
pressure. Consequently the actual word sums at $s_t$ are all $\ge1$.

The pressure of $V_n(t)$ equals that of $W_n(t)$. To see this, suppose for some
fixed $m$ there are words in $V$ whose length-$m$
middle factors do not occur in $X_t$, while the distances from both ends
tend to infinity. After translating that factor to the origin, pass to a
bilateral subsequential digit limit. Every fixed site's minimum over
arbitrary exteriors converges to the actual limit height because both
arm lengths tend to infinity, contradicting the offending factor.
Thus cutting out a bounded initial and final remainder and partitioning
into $m$-blocks gives growth rate at most $m^{-1}\log Z_m(t,s)$
for all $m$. The reverse inequality is from $W\subset V$.
In particular $\sum_{V_n(t)}\ell_v^{s_t}\le C_{t,\epsilon}e^{\epsilon n}$
for any $\epsilon>0$.

At $A=4$ the exact binary pressure check in the cited verified source
certifies negative binary pressure at $D$ and positive pressure for
the ternary language avoiding 13 and 31. That ternary language is safe
at $t=4$: every 3 has neighbors 2 or 3, hence both fractional arms
are $<1/2$; the other digits have height $<4$. This certifies
$s_t>D$ uniformly. For $A\ge5$ the full alphabet $\{1,\ldots,A-2\}$
is safe at $t=A$, and includes this ternary language. Let $d_0$
be the dimension of that smaller full shift. At each aligned triple
position of that smaller alphabet permit also the word $2(A-1)2$.
Any concatenation remains safe at $A$; the high digit $A-1$ has
both arms starting with 2, and all other digits are $\le A-2$.
At exponent $d_0$, enlarging one triple choice multiplies the conditional
sum for fixed surrounding letters by at least $1+c_A$: the weight of
the new triple and the total weight of all old triples both compare
to the prefix and suffix weight product by the same bounded distortion
constant. This bound is uniform in the prefix and suffix. Enlarge
the $k$ triple positions one at a time, starting with the small
alphabet sum of length $3k$, which is $\ge1$. The pressure of the
larger safe family at $d_0$ is strictly positive. Therefore
$s_t\ge d(A)>d_0$, with a fixed positive pressure gap for the smaller
full shift at $s_t$.

Now consider a prefix tree in $\mathcal A^n$ with no vertex having
children of digit 1 and also digit $j\ge3$. Every child subset is
contained in either $\{1,2\}$ or $\{2,\ldots,A\}$. Starting at the
right, enlarge the last two digits to all possible choices independent of
the prefix. Then replace, one position at a time from right to left, each
child set by the common alphabet $\{1,\ldots,A-2\}$, leaving the first
two unrestricted. At each replacement all choices to the right have
already been made common, so it suffices to compare for fixed
prefix $u$, suffix $v$. Use
$$ Q_{uiv}=Q_uQ_v(i+r_u+x_v). $$
Replacing $\{2,\ldots,A\}$ does not decrease the weight sum because,
for $x=r_u+x_v$,
$$
 \Bigl({1+x\over A-1+x}\Bigr)^{2s_t}
 +\Bigl({1+x\over A+x}\Bigr)^{2s_t}\le1 .
$$
For $A\ge5$, $x\le2$ bounds the two bases by $1/2,3/7$.
For $A=4$, both outside words have at least two letters, hence
$x\le5/3$ and the bases are bounded by $4/7,8/17$. Raising to the
tenth power gives, respectively,
$47/100+40/100<1$ and $55/100+44/100<1$ as upper bounds at
exponent $11/10$. The $\{1,2\}$ case is inclusion. The four
unrestricted outside digits cost a bounded factor by submultiplicativity.
The smaller-alphabet pressure gap proves a uniform upper bound
$C_0e^{-\lambda n}$ on the original tree weight. This is a weighted
tree statement, not a count of admissible pairs.

## 2. Producing freely concatenable safe words

Let $E\subset V_m(t)\times V_m(t)$. A rectangle consists of left
and right prefixes $P,Q$ such that all four combinations of a
branch 1 or a fixed digit $\ge3$ after $P$, and a branch 1 or a
fixed digit $\ge3$ after $Q$, occur in $E$. There is no need for
the respective continuations to agree beyond those branch digits.
If there is no rectangle, put $l=\lfloor\theta m\rfloor$ with
$0<\theta<\lambda/(4\log A)$. For each pair of left length-$l$
prefixes with first differing digits 1 and $j\ge3$, remove all
right words compatible with both prefixes in $E$. Such right words
themselves have an unsplit prefix tree, else they would make a rectangle.
There are at most $A^{2l}$ such pairs, so the cost in paired weight
is at most $A^{2l} C_0e^{-\lambda m}\sum_{V_m}\ell^{s_t}$.
For each surviving right word, its compatible left length-$l$
prefix tree is unsplit; factoring the remaining length $m-l$
has cost at most $C_0e^{-\lambda l}\sum_{V_{m-l}}\ell^{s_t}$
times the right-word sum. The subexponential bounds at fixed $t$
with sufficiently small $\epsilon$ show
$$
 \sum_{(x,y)\in E}\ell_x^{s_t}\ell_y^{s_t}\le C_t e^{-c_A m}.
 \tag{F1}
$$

Apply this to the pair family around a central $v$ of length
$n-2m>0$, with $x^{\rm rev}v y\in V_n(t)$.
If a rectangle exists, replace the two outside branches by 2,
forming $B(v)=2P^{\rm rev}vQ2$. At every site in the old middle
$P^{\rm rev}vQ$, either direction of the height is a strictly
monotone function of the tail after its respective outside prefix.
A 2-leading infinite fraction lies strictly between any 1-leading
fraction and any fraction beginning in a digit $\ge3$, uniformly
on the invariant hull. At the site choose whichever original branch
increases that directional contribution, on each side independently;
the rectangle supplies the two choices simultaneously in a word
that passes that site's minimum test. Even if the minimizing exteriors
are different at other sites, this shows strict decrease at this
site under **all** exteriors of $B(v)$. The two new 2 sites have
height $<4$. The same holds for concatenations of these words.

Group selected safe words by their two attaching prefix lengths.
Each group has a common length and distinct words; recover $v$ by
deleting the specified attachments. Its total $s_t$-weight is
$\le4^{s_t}$, else independently concatenating $k$ of these
words would produce distinct accepted words and exponential
growth at pressure zero by the lower product bound. The attached
word scale compares with that of $v$ by constants depending on
$m,A$, and the original words over each $v$ have bounded
multiplicity $A^{2m}$. Therefore their total weight for good $v$
is uniformly bounded in $n$. For bad $v$ use (F1). We obtain
$$
 Z_n^V(t,s_t)\le C(A,m)+ C_t e^{-c_A m} Z_{n-2m}^V(t,s_t) .
 \tag{F2}
$$
Fix $m$ at $t$ to make the coefficient $\le1/2$.
Induction from the bounded shorter lengths gives a bound on
$Z_n^V(t,s_t)$ uniform in $n$.

To make it uniform in $t$, first obtain continuity. With this
fixed-$t$ bound and a larger $m$, the bad portion of actual
$W_n(t)$ weight is $<1/2$, while the total is $\ge1$.
One group of its distinct selected safe words therefore has weight
$\ge c_t>0$, at every sufficiently long $n$. At exponent
$s_t-\delta>0$, taking $n$ long raises this lower bound
exponentially, so the group's weight exceeds $4^{s_t-\delta}$.
Its finitely many safe words have a strict uniform margin at $t$
over the compact set of all exteriors. By concatenation they give
$d(t')\ge s_t-\delta$ at every sufficiently close $t'<t$
(within the parameter interval when $t>A$). This proves left
continuity. For right continuity, compactness implies each fixed
actual word language is locally unchanged on the right; use a
finite length giving negative pressure at $s_t+\delta$.
The finite **minimum-test** language is also locally contained in
its value at the cap (each word failing there has positive minimum
excess). For any $\epsilon>0$ choose at each $t$ a finite length
whose normalized log $V$-sum is $<\epsilon/2$. By continuity of
the exponent this remains $<\epsilon$ locally. A finite subcover of
the cap interval and block factorization make the original
subexponential bounds uniform, and then make $C_t$ in (F1)
uniform, so (F2) uses one fixed $m$ for all caps.

The lower safe-word supply used later also follows here. Use the
above positive good mass starting from actual words of length $n-2$.
The selected safe words have lengths between $n-2m$ and $n$.
One length retains a uniform positive mass (after converting the
good middle weights to safe-word weights). Pad that group on the
right by 2s to exactly length $n$. This is injective on a
common-length group, changes weights by only a bounded factor,
and preserves safety.

For the scale sum in (F), the same split over $v$ gives
$2^{2m-3}h<\ell_v\le 16 C_A^{2m}h$ when an original word
has $\ell\in(h/2,h]$. The good $B(v)$ scales are between two
fixed multiples $a_m h,b_m h$. In addition to attaching-length
groups, group them by word length modulo a fixed sufficiently large
integer $p_m$ with $2^{1-p_m}b_m<a_m$. Each resulting group
is prefix-free: two different lengths differ by at least $p_m$
and the larger word could not extend the smaller at the indicated
comparable scales. Consequently $k$-fold concatenations are
uniquely parsed. Their possible total lengths grow at most
linearly in $k$ for this fixed finite group. The uniform length
bound just proved excludes a group weight exceeding $4^{s_t}$.
Bad middle words contribute at most $C_A(m+1)$ larger dyadic
scale bins times the small coefficient in (F1), with all these
bins strictly larger when $m\ge2$. Choose $m$ larger to make
that product $<1/2$, then induct down dyadic scales. Taking a
union of two dyadic bins proves the stated bound for arbitrary $h$.

## 3. A block-product concentration lemma

The following explicit version is important in the periodic proof,
because a long tested arm can cross many independent blocks.

Let $k$ successive, independently weighted blocks of prescribed
lengths $n_j$ range over $V_{n_j}(t)$ with mass
$\ell_{v_j}^{s_t}$. Mark a contiguous segment of $p$ letters
in their concatenation, $2^{1-p}\le h<1$ (the case $h=1$ is trivial). After fixing all
letters outside the segment, impose that its fractional value
with any terminal argument in $[0,1]$ lies in an interval
of length $O(h)$ determined by these outside letters. This
event has product mass at most $C^k h^{s_t}$, where $C$
may also depend on the fixed constant in $O(h)$.
The statement also covers reversal.

To prove it, split the original $k$ blocks at the two boundaries
of the segment. By factoriality each fragment is in its
corresponding $V$-family, and submultiplicativity permits us to
bound the old block weight by the product of fragment weights.
We may sum all fragments independently for an upper bound.
Fix the outside fragments. Inside the segment take its prefix
$w$ stopped at the first scale $\ell_w\le h$; it exists by the
bound on $p$. The stop intervals $F_w([0,1])$ have disjoint
interiors and lengths at least $h/(4C_A)$ (ordinary CF
cylinder intervals, possible rational common endpoints harmless).
Thus there are $O_A(1)$ possible stops meeting the specified
target, even when the terminal argument depends on the word.
Split at the stop point if it falls inside a fragment. The
product of the fragment weights within the stop is bounded by
$4^{s_t(k+2)}\ell_w^{s_t}$, using the *lower* concatenation bound
at every intervening cut. Remaining fragments each have total
mass bounded by (F). Sum their at most $k+3$ contributions,
the bounded set of stops, and the fixed outside fragment choices.
This yields the estimate. No joint admissibility of the $p$
letters, no independent selection of the two entire arms, and
no Gibbs measure is required.

In particular the length-$m$ measure on $x_v$ with
$v\in V_m(t)$ has interval mass $\le C h^{s_t}$ for
$h\ge2^{1-m}$. A specified minimum height constrained to an
interval of width $h$ also costs $C^k h^{s_t}$ in product
mass whenever one adjacent outward segment of $p$ digits
satisfies the preceding inequality: first fix its opposite
direction and all other digits. Minima really are of the form
digit plus the two monotone fractional arms with fixed allowable
extreme terminal values (determined by parity). The estimate
would also hold if the terminal values were arbitrary.

## 4. Hölder control of the pressure zero

Let $t<u$, $w=u-t$ small and $s'=d(u)$. Choose a length
$M=O(\log(1/w))$ with $2^{2-M}\le w$. Put
$$
 P=\sum_{i=3}^A\sum_{v,v'\in V_M(u)}
   \ell_v^{s'}\ell_{v'}^{s'}
   {\bf1}_{\,x_v+x_{v'}\in[u-i-2w,u-i+2w]} .
$$
Section 3 by one arm gives $P\le Cw^{s'}$.
For each actual word of length $N>2M$ at $u$ choose an
actual bilateral extension. If any site at least $M$ digits
from either end has height $>t$, its digit is $\ge3$, and
truncation of its two adjacent arms after $M$ letters yields
one term of $P$. Factor and sum the outside parts by (F) at
$s'$; the total high-site contribution is at most $C_1 NP$.
Otherwise every site in its inner word of length $N-2M$
has height $\le t$ for the selected extension, so this inner
word passes the sitewise minimum test at $t$. Summing its
weight by (F) at $s=d(t)$, and bounding the extra exponent
by $\ell\le2^{1-N+2M}$, gives
$$
 1\le C_1NP+C_2 2^{(1-N+2M)(s'-s)} .
$$
If $P=0$ send $N\to\infty$. Otherwise choose
$N=\lfloor(2C_1P)^{-1}\rfloor$, which is much larger than $M$
uniformly by $s'>11/20$. The inequality forces $s'-s=O(P)$.
For $w$ bounded away from zero increase constants.
This proves the claimed Hölder estimate. The same estimates
apply across an endpoint $A+1$ using the neighboring alphabet.
To be explicit, the actual shift at $A+1$ is unchanged when
viewed on $\{1,\ldots,A+1\}$, since a digit equal to $A+1$
has a strictly positive sum of its two fractional arms and is
therefore excluded. Thus the pressure zeros agree at the common
endpoint. Apply (F) separately on $[A,A+1]$ and $[A+1,A+2]$
and add the two differences if the smaller interval crosses
$A+1$; each is bounded by $C|u-t|^D$ since its exponent is
$\ge D$. This proves the cross-boundary $D$-Hölder estimate,
not agreement of the two finite minimum-test languages.
For those finite languages the larger alphabet only relaxes
the smaller-alphabet test, because any smaller-alphabet
exterior is an available larger-alphabet exterior.
