# An inequality of lengths for each completed sample

Use [one completed word](samples.md) and let $i=1,\ldots,b$
index the noncentral sites read in graph order. Enumerate
the remaining sites in any order after these. Put
$$
 w_i=\begin{cases}
 z_i & i\le b,\\
 \max(z_b,y_i)& i>b,
 \end{cases}
 \qquad |w_i-y_i|\le C_1 .
$$
The last bound follows from balance and monotonicity of
each arm denominator. For cuts $0\le j\le b$ take
$$
 \begin{aligned}
 U_j&=\min\big(\{1\}\cup\{d_i e^{z_j-w_i}:1\le i\le j\}\big),\\
 V_j&=\inf\big(\{1\}\cup\{d_i e^{w_i-z_j}:i>j\}\big).
 \end{aligned}
$$
These use actual margins on the **completion**, including
every site after the graph stop in $V_j$. Write
$A_j=z_{j+1}-z_j$ for $0\le j<b$. For $K>0,\ \tau=e^{-K}$,
$$
 \sum_{j=0}^{b-1} A_j\,\mathbf 1_{\{U_j\ge\tau,\ V_j<\tau\}}
 \ \le\
 \sum_{j=0}^{b-1} A_j\,\mathbf 1_{\{U_j<\tau\}}
                 +\theta L+o(L).                             \tag{7}
$$
The remainder is uniform over the sample.

## 1. Form two unions

Each site gives an interval in the forward direction from $w_i$
of length $l_i=(t_i-K)_+$ and the same length in the backward
direction. Ignore zero lengths. Only finitely many remain,
since heights at the two eventual strings of twos are $<4$
and $d_i$ is then bounded below. More precisely, the limiting
height on either side is $2\sqrt2$, so $d_i>1$ eventually.
When $w_i>z_b$, replace the center by $z_b$ and the length by
$(l_i-(w_i-z_b))_+$, again dropping zeros. This preserves the
backward coverage on $[0,z_b]$ up to endpoints and adds no
forward coverage in its interior. Write $F,G$ for the unions
of the resulting closed forward and backward intervals respectively.

Take an open gap $(z_j,z_{j+1})$ of positive length.
If $U_j\ge\tau$, the gap misses $F$, since the forward intervals
from indices through $j$ end at or before $z_j$ and all the
other centers are at least $z_{j+1}$. If $V_j<\tau$, the gap
is covered by $G$: a backward interval from a later site
reaches to the left of $z_j$. Thus
$$
 \sum A_j\mathbf 1_{\{U_j\ge\tau,V_j<\tau\}}\le |G\setminus F|,
 \qquad |F\cap[0,z_b]|\le\sum A_j\mathbf 1_{\{U_j<\tau\}} .
$$
Here $|\cdot|$ denotes length. Repeated cuts contribute zero.

## 2. Charge each component once

To a component $[a,b']$ of $F$ assign all its generating
forward intervals. The union of the corresponding backward
intervals lies in $[a-(b'-a),b']$, since each length is
at most $b'-a$. Its part outside $F$ therefore has length
at most $b'-a$. Adding over the disjoint components gives
$|G\setminus F|\le |F|$ even for arbitrary overlap patterns.

The part of $F$ beyond $z_b$ has length at most
$$
       \sup_i (t_i-|w_i-z_b|)_+
               \le a_*+O(\sqrt L)=\theta L+o(L).
$$
This is the reason for shortening intervals centered beyond
the stop. The last inequality uses (3)–(4) of the sample
construction. Combining the three length estimates gives (7).
