# The charts and their return words

## Checked data

Use the digit graphs in [models.py](models.py). In this note **nine**
is the nine-word background X of [the short-background note](../2026-12-23-short/README.md),
not the earlier table of the same size. The other two are
[cp35](../2026-12-20-levels/README.md) and the further restriction
`low` forbidding `131,2132,2312,2313,3132`.
Each forbidden word for cp35 contains a forbidden word for `low`.
Only the outgoing language from context `3` is needed. The context
is the longest suffix which is a proper prefix of a forbidden word.
Exclude states with no infinite continuation. The states reachable from
`3` are exactly the states with infinite pasts. They form a strongly connected set, with a 1-loop and a 2-loop, and
their counts are 128, 20 and 10 for cp35, nine and low respectively.
These facts are checked directly, without minimizing the graph.

Put $F_d(x)=1/(d+x)$ and compose from left to right in the word,
so $F_{vw}=F_v\circ F_w$. Write $K$ for the continued-fraction tails
from this context. Put
$$
 B=3133,\quad m_*=[0;\overline{3133}],\quad
 M_*=[0;\overline{1333}],\quad r_*=[0;\overline{3313}].
$$
The first two numbers are the extrema of $K$ and the third is the
shape of the past $\ldots BBB$, read backwards. At a lower end take
the largest digit, at an upper end take the smallest, and switch ends
after each step. The ranges for different digits are disjoint since
the infinite tails lie strictly between zero and one. Both listed
extremal four-step walks return to the same context and side.

We work in the increasing coordinate
$$
 Z(u)=\frac{u-m_*}{1+r_* u}\frac{1+r_* M_*}{M_*-m_*},\qquad C=Z(K).
$$
Thus $\operatorname{hull} C=[0,1]$. For a return word $w$ to `3`, write
$f_w=Z F_w Z^{-1}$. We have
$$
 f_B(x)=\tau x,\qquad
 \tau=(2807-53\sqrt{2805})/2\in(1/3000,1/2500),
 \qquad C\cap[0,\tau^n]=\tau^n C .
$$
The last assertion follows by digit separation since $B^n$ gives the
leftmost cylinder. Within a digit word the full hulls are taken using
the corresponding terminal state.

For **each row separately** put $f_P(x)=a+\lambda x/(1+g x)$,
$f_Q(x)=b+\lambda x/(1+d x)$ and $H=a+b$.

|Row|$P$|$Q$|$e$|
|---|---|---|---:|
|1|321333|331233|1|
|2|32121333|33121233|16|
|3|33312333|33213333|1|

All six words return. The same $\lambda$ occurs on both sides of a
row. The exact comparisons are
$$
\begin{gathered}
 .07<a<b<.1,\qquad .16<H<.17,\quad b-a>.001,\qquad
 10^{-8}<\lambda<10^{-5},\\
 -.01<g<d<0,\qquad -.01<\lambda+ag<0,\qquad
 ag=bd,\qquad (g-d)(a-b)=e\lambda .
\end{gathered}
$$
In particular the two maps have different second derivatives at zero.

**Isolation.** If $(x,y)\in C^2$ and $|x+y-H|\le10^{-12}$, the
initial words are $(P,Q)$ or $(Q,P)$. Thus $H$ itself has just two
ordered representations and there is a gap immediately below $H$.

[The checker](ties.py) computes all the identities in
$\mathbb Q(\sqrt{2805})$, with the positive square root. Its routine
`isolate` starts at the full square and subdivides a coordinate by
all its legal digits. A node may be discarded only after proving
a strict separation of the entire sum of its two hulls, or after
checking both prefixes. The entries in `separations` of
[the output](ties.json) give counts of the strict discards and
lower bounds on their distances from $H$. For each hull endpoint,
72 extremal digits after the prefix, followed by $[0,1]$, suffice.
The checker bounds the endpoints outwards on the $10^{-26}$ grid.
The integer square-root enclosures are also checked by field
comparisons. No truncation or tolerance is used for an equality.

## An auxiliary family with a known interval

One can use the same construction with an optional switch in the
**future**, for any integer $N\ge20$. Start in the same graph at
`3` and read legal digits up to and including the first run of $N$
twos. If it occurs, allow the rest of the future to follow
[Hazel](../2026-12-20-width/hazel.json) from the all-2 state.
Call this normalized compact set $C_N$. The initial graph may be
kept forever since its forbidden word `131` occurs in each Hazel
ban. All the words before switching avoid these bans and no ban
straddles the entire run. In particular $C\subset C_N$ and the sets
decrease to $C$. We keep the original graph for the past. This
choice of future is for comparison and is **not** a low-height
background for the transfer to 4.1.

The extrema do not change. Indeed a changed tail agrees through a
run of twos with a legal original tail (continue with twos), and
the first difference with either extremal word is already decided.
For the assertion about continuing with twos, no original ban is a
string of twos and all have length at most 20. A prefix ending in
`3` with no switch restarts this same rule on returning to `3`.
In particular the formulas for $B,P,Q$ hold unchanged. The
Hausdorff distance of $C_N$ to $C$ is at most $3\cdot4^{-N}$.
Indeed $F_2$ has derivative of magnitude at most $1/4$ on $[0,1]$,
all digit maps are nonexpanding there and $Z'$ is below 3 there
(as can also be checked directly from the displayed formulas).
The two tails agree through the full run. Since the three-word
prefixes and, more generally, the first eight digits cannot be
affected before the switch, the same isolation conclusion follows
for $C_N$ with $10^{-12}$ replaced by $10^{-13}$ if $N$ is large
enough. Below we take **$N\ge24$**, so
$10^{-13}+6\cdot4^{-N}<10^{-12}$. This use of isolation needs no
estimate on the size of any proved interval for Hazel.

In the rest of this note a result for a fixed set may use either
$C$ or one fixed $C_N$ subject to this cutoff. The finite checks
of widths for a prescribed number of digit splits refer just to
$C$ unless explicitly extended.
