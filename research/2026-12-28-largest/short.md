# The largest gap above 4.521 near Hall's ray

**Proposition.** For either $S=M$ or $S=L$, the unique longest gap in
$S\cap[4.521,\nu_F]$ is the one containing $4.5211$. Its length exceeds
$0.000222$. Every other gap has length at most $0.00021996$.

This answers the largest-gap question of H. Erazo, C. Matheus and
C. G. Moreira in [*Boundary of the Lagrange and Markov spectra near
Hall's ray*, pp. 3–4](https://arxiv.org/pdf/2611.27731#page=4).
Their $(\nu_{**},\mu_{**})$ is the gap of Berstein containing this point.
[Below we also identify its endpoints independently](README.md#endpoints).
For the comparison it is enough to know that $4.522<\nu_F<4.528$,
as follows from the [value on p. 2](https://arxiv.org/pdf/2611.27731#page=2).
We prove the same estimate with $4.528$ in place of $\nu_F$.

**Exclusion.** Use Perron's description with height
$\lambda_i=a_i+[0;a_{i-1},\ldots]+[0;a_{i+1},\ldots]$.
Suppose a Markov value belongs to the closed interval
$I=[4.521041,4.521263]$. All digits are at most 4. Translate to positions
approaching the supremum and pass to a convergent subsequence. Continuity
of the two continued fractions gives a sequence with this maximum at 0.
The central digit must be 3 or 4.

Start with those two one-letter words. Grow by one digit at each end.
Identify a word with its reversal, keeping the smaller outward arm
lexicographically on the left. At every position $i$ of a word enclose
$\lambda_i$ in $[l_i,h_i]$ by replacing each unknown tail by $[1/5,5/6]$
and propagating the known digits, from outside to inside, by

$$
[u,v]\longmapsto [1/(a+v),1/(a+u)].
$$

The initial bounds follow by applying a digit once to $[0,1]$ and using
the resulting lower bound in the next reciprocal. Discard if
$[l_0,h_0]\cap I=\varnothing$ or if some $l_i>\min(h_0,\max I)$.
These necessary conditions leave the following complete list, written
in ordinary left-to-right order with the mark in the middle.

| Radius | Remaining words |
|---:|---|
| 1 | `131`, `344` |
| 2 | `21313` |
| 3 | `1213131` |
| 4 | `212131312`, `312131311`, `312131312` |
| 5 | `12121313121`, `13121313111`, `43121313123` |
| 6 | `3121213131212`, `4431213131231` |
| 7 | `131212131312121` |
| 8 | none |

Thus $I\cap M=\varnothing$, which also excludes $L\subset M$.

**Comparison.** For each word $w$ in the following table take the
bi-infinite repetition. Its maximum $m(w)$ is also its limsup. Put
$A_w=\prod_{a\in w}\left(\begin{smallmatrix}0&1\\1&a\end{smallmatrix}\right)$
in reading order. Write $q$ for the upper-right entry of $A_w$.
The height at the first letter is
$\sqrt{(\operatorname{tr} A_w)^2-4\det A_w}/q$.
Indeed, for $A_w=\left(\begin{smallmatrix}p&q\\r&s\end{smallmatrix}\right)$
let $x>0>x'$ solve $rX^2+(s-p)X-q=0$.
The two terms in the height are $1/x$ and $-1/x'$ since reversing the
period transposes the matrix. The numerator is invariant under cyclic
rotation. Take the **minimum** $q$ over the rotations to obtain $m(w)$.

Here $j=\lfloor10^8m(w)\rfloor-452000000$. Each entry takes at most
13 rotations and two integer square comparisons to check.

| $w$ | $j$ | $w$ | $j$ | $w$ | $j$ |
|---|---:|---|---:|---|---:|
| `121313123133` | 138599 | `121313123233` | 159411 | `121313122133` | 180123 |
| `1213131231223` | 199370 | `1213131223333` | 221051 | `1213131221323` | 242864 |
| `1131213131233` | 263509 | `1112131312133` | 283935 | `1213123321313` | 305665 |
| `1213131233313` | 327221 | `1212123121313` | 348157 | `1212132344323` | 368570 |
| `113132344323` | 390256 | `111213131213` | 412227 | `1123121323443` | 434134 |
| `1113121323443` | 455403 | `1131333323443` | 477383 | `1113112323443` | 499342 |
| `1212234432332` | 521192 | `1233134432323` | 543138 | `123134432332` | 565009 |
| `123234432223` | 586810 | `121222344323` | 608452 | `1112323443223` | 630321 |
| `111223443123` | 652291 | `1131344322123` | 674230 | `1122113223443` | 696135 |
| `132223234443` | 718123 | `12133234443` | 740118 | `1332234431333` | 762079 |
| `112344321133` | 784067 | | | | |

Read across each row. Successive $j$'s differ by at most $21995$, giving
a strict spacing bound of $21996/10^8$. From the right end of $I$ to
the first point the distance is at most $12300/10^8$, and from the last
point to $4.528$ it is at most $15933/10^8$. The whole segment to the
left of $I$ has length $4100/10^8$. Every gap other than the one
containing $I$ lies in one of these intervals between cuts. The gap
containing $I$ has length greater than $22200/10^8$. Restricting the
upper end to $\nu_F$ leaves that gap intact. This proves the proposition.

[Integer replay](largest.py) with [31 words](periods.txt) requires only
`python3 -BS research/2026-12-28-largest/largest.py` from the repository root.
No interval table, branch search beyond radius eight, or estimates for
the rest of Berstein's conjecture enter the proof.
