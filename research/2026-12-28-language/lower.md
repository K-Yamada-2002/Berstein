# One grammar rule for each of many distinct middle words

We prove the lower bound of [the theorem](README.md). Put
$F_d(x)=1/(d+x)$ and $F_w$ for composition in word order. Write
$\ell_w=Q_w^{-2}$ with $Q_w$ the bottom-right entry of the matrix
product for $w$. For words $u,v$ use
$$
 \ell_u\ell_v/4\le\ell_{uv}\le\ell_u\ell_v,\qquad
 \ell_w/4\le |F'_w(x)|\le\ell_w\quad(0\le x\le1).
$$
Write $\widetilde w$ for reversal, so $\ell_{\widetilde w}=\ell_w$.

## 1. The two positions and the terminal gap

Use the exact checks in
[Sections 3–4 of the size theorem](../2026-12-20-fiber/size.md#3-二つの高い位置を持つ列).
Here are the facts we need, including the uniformity at the ends
of finite factors. The 144-state strongly connected graph reads
fractional arms and is invariant in language under reversal.
It has states $i=59,j=6$ and the following words.

```text
A = 122111112      B = 221211111
R = 211111221      Z = 122111221221
U = 12 A^4         H = 21 B^2
```

The word $A$ returns to $i$, $Z$ takes $i$ to $j$ and $R$ returns
to $j$. Whenever $R^4$ is readable in the component it ends at $j$.
At $j$, the set $K_j$ of possible infinite fractions obeys
$$
 K_j\subseteq(-\infty,19/62]\cup[655/1812,\infty).
$$
Thus it misses the closed interval $B_0=[.3607,.3614]$ by a
positive distance. The end state and gap were checked in
[size.py](../2026-12-20-fiber/size.py).

Use any even-length loop $P$ from $i$ to $i$. In the construction
take the second loop empty. The central part between the two
marked 3s from left to right is
$$
 U P Z R^4\,21.
$$
Outward from the two marks, towards one another, the two long
prefixes before the last `21` are respectively
$$
 W=U P Z R^4,\qquad W'=U\widetilde Z\widetilde P R^4 .
$$
Both have even length. The corresponding two exterior arms
begin with words $V,V'$ respectively, each starting with $H$.
The earlier construction appends `111322` to each of $V,V'$
and then all 2s. Retain the finite word up through `111322`
on each side. For the padded bilateral word all unmarked sites
have height $<4.099131$. Each marked height obeys
$$
 h=q+F_W(z)-F_W(z_*),
 \quad .3607<z<.3609,\quad .3611<z_*<.3613,
 \tag{1}
$$
using $W'$ instead on the right. Indeed, the suffix $z$
toward the other mark starts with `213` followed by $H$.
The correction $z_*$ is the inverse image under
$T(s)=(8-4s)/(9s+7)$ of the fractional tail after $V$ or $V'$.
The residual matrix is the same at both ends. In particular
the displayed inequalities for $z_*$ hold with **any ternary
completion** of the retained `111322`. The equality
$3+F_W(z_*)+F_V(y)=q$ uses only the exterior, where $y$ is that
tail after $V$. This identity still gives the comparison
threshold for changes in the interior. The same comments apply
to $W'$ and $V'$.

It follows from (1) and the continuant bounds that the two
deficits $q-h$ are both between positive constant multiples
of $\ell_P$. This holds uniformly for all these loops.

## 2. Separation at arbitrary cuts

For the grammar argument a cut will be chosen by a derivation.
There is no control over its position. For any split $P=D E$,
including an empty part, use the tails starting at this cut
toward the two marks. The forward word is
$N=E Z R^4$ and the reverse word is $N'=\widetilde D R^4$.
Both are readable in the component. For the second this follows
by reversing $A^4 P$ and taking an appropriate suffix. Both end
in the synchronizing word $R^4$.

Choose an even integer $m$ so large that every length-$m$ path
word starting at $j$ gives a cylinder $F_w(J)$ bounded away
from $B_0$, where $J=[5/19,19/24]$. Such $m$ exists by
the displayed gap and uniform shrinking, since every finite
path here extends indefinitely. Take the cuts in classes
according to $|D|,|E|$ modulo $m$. For any two cuts of one class,
if their forward words $N_1,N_2$ are different then
$$
 \operatorname{dist}\big(F_{N_1}(B_0),F_{N_2}(B_0)\big)
 \ \ge\ c\,\max(\ell_{N_1},\ell_{N_2}).
 \tag{2}
$$
The same statement holds for distinct reverse words.

In fact, if there is a first differing digit, the one-digit
images of $J$ are separated and the common-prefix derivative
is at least a quarter of its scale. If the shorter is a proper
prefix of the longer, the extra path has length at least $m$.
The path for the longer word must have reached state $j$ just
after the shorter prefix because of $R^4$. Hence the remainder
cylinder is separated from $B_0$ as above. Apply the shorter
prefix derivative bound. This proves (2), uniformly also for
cuts right at the ends of $P$.

## 3. Grammar interchanges

Fix $K$ sufficiently large, independently of $\epsilon$. There
are $\gtrsim(K\epsilon)^{-\delta}$ distinct even-length loops
$P$ with $\ell_P\asymp K\epsilon$. Stop the continuant of a
path from $i$ on first reaching that scale. By
[regularity of the projections](../../theory/verified/sharp-pressure-410.md#2-fiber-regularity-and-finite-exits-to-all-binary-arms)
there are at least this many stopping words, which form a prefix
code. Close each by a bounded path, appending the odd loop $A$
if needed. The comparisons have constants independent of $K$.
By (1), all the finite factors just constructed must be accepted,
even if the inner condition uses strict height $<q-\epsilon$.

In any proposed grammar replace one designated occurrence of each
of the following two fixed blocks, in order, by two new terminals
$L_0,R_0$.
$$
 \widetilde H\,3\,U,\qquad Z R^4\,21\,3\,H .
$$
Retain every possible such choice, so the transformed language
contains words $x L_0 P R_0 y$ from the prescribed factors above.
Expanding the two terminals in any output word gives a word of
the original language. This fixed change costs at most a constant
factor in grammar size. A finite transducer copies letters and can
choose to read the two fixed blocks in order, emitting the terminal
on the first letter of each and nothing on its remaining letters.
For each grammar variable take copies indexed by entry and exit
transducer states. At a binary production choose an intermediate
state. At terminal productions use transducer transitions, and on
an empty production keep the state unchanged. This is a proof
of the size bound, including grammars with unary or empty productions.

Choose one finite parse tree per displayed word and take the
lowest common ancestor of $L_0,R_0$. It uses a binary production.
The left child yields a word including $L_0$ and the initial
segment $D$ of $P$. The right child includes its remaining segment
$E$ and $R_0$. Record the production and the two residue classes
of Section 2.

Suppose two distinct loops have the same record. If $E_1\ne E_2$,
interchange the right subtrees of the two productions. Both
resulting words would be accepted. At the left mark the exterior
is unchanged through the retained pad. The threshold contribution
to subtract is in $F_{UD_1}F_{N_1}(B_0)$ for the first word.
Its new actual contribution belongs to $F_{UD_1}F_{N_2}(B_0)$
because the right terminal includes `21`, the other mark and $H$.
These assertions hold under every ternary completion of the
expanded word. The analogous comparison for the second word
interchanges 1 and 2. As $F_{UD_1},F_{UD_2}$ have the same
orientation, one change necessarily produces a height above $q$
by at least
$$
 c'\ell_{UD_a}\ell_{N_a}\ \gtrsim\ K\epsilon
$$
for its own index $a$, by (2). Choose $K$ to make this greater
than $\epsilon$.

If $E_1=E_2$, then $D_1\ne D_2$. Interchange the left subtrees,
testing at the right mark with common-orientation prefixes
$U\widetilde Z\widetilde E_a$ and reverse words $N'_a$.
The fixed left terminal starts the required suffix when read
backwards. The identical bound applies. Thus in either case
one accepted factor could not extend to any element of
$X_{q+\epsilon}$, a contradiction.

There are only $m^2$ colors per production. This proves the lower
bound $\gtrsim\epsilon^{-\delta}$ without any loss for word
lengths or split positions. The argument uses a single parse
of each word and does not require unambiguity.
