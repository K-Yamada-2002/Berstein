# A degree-four endpoint with two actual log scales

Use $\nu$ as in [Erazo–Matheus–Moreira, (4)](https://arxiv.org/pdf/2611.27731#page=4)
and $\mu$ for the other end of that gap. We give a separate
rational check of the gap, uniqueness of both maximizing
pairs and their connections to the component of the all-2 loop.
The application here is to the **arm dimension** $d$.

|End|Left arm, outward|Right arm, outward|
|---|---|---|
|$\nu$|`12134431`, repeating `131312131311`|`13123122131312`, repeating `12131312`|
|$\mu$|`12134443113131`, repeating `213131113131`|`13123123313121`, repeating `313111313121`|

The marked digit is 3. The output of [independent.py](independent.py)
is [independent.json](independent.json). In particular
$$
 \begin{aligned}
 \nu&=\frac{14897869529071335}{3295007670499246}
       -\frac{4\sqrt{49321}}{535858471}
       -\frac{\sqrt{103037}}{6149026}\\
    &=4.5212920725004693854171416\ldots,\\
 \mu&=\frac{7910582823919640473+39188975192\sqrt{49321}}
                 {1749630386671209705}\\
    &=4.5212929470136286337793117\ldots .
 \end{aligned}
$$

## The finite certificate

Use the [free-tail window test](../2026-12-28-largest/short.md)
for a global maximum in $[4.5212920725,4.52129294702]$.
All digits must be at most 4. There are five radius-14 rows up
to reflection. In four, the sum of the two independent greedy
minima and the center is at least $\mu$, with equality possible
only at the displayed pair. Use the
[15-factor test](../2026-12-28-largest/ends.py) at this new
upper limit and the same directed suffix graph with deletion
of dead ends as [before](../2026-12-28-largest/order.py).
The factors force a height strictly above the upper limit
even with arbitrary exterior tails from $[1/5,5/6]$.

In the fifth row the two arm prefixes start as for $\nu$.
For any increase of an arm, let $j\ge14$ be the number of
unchanged digits. If $j$ is even the new digit is smaller,
and otherwise it is larger. On the marked word take the 18
digits preceding this first change in outward reading order,
using the mark and the known opposite prefix if necessary.
Each such block of 19 with the changed digit forces a height
greater than the upper limit at some position **inside** the
block. It suffices to use $j<h+18+p$ for head length $h$ and
period length $p$, since the periods are even. This gives
18 and 20 tests, respectively. Thus both arms are at most the
ones at $\nu$, with equality necessary on each for a maximum
of $\nu$. As with the minima for $\mu$, these are coordinate
bounds inside the prescribed prefixes and use the global
upper limit only.

Check all noncentral sites and both junctions to all 2s as
in [the earlier proof](../2026-12-28-largest/README.md#realization-at-the-other-seven-endpoints).
The larger of the two noncentral caps is below 4.52104. This
proves both endpoints belong to $L\cap M$, and there is no
$M$ in between. The pair on each side is unique up to reversal.
The assertions about the radicals use the fixed point formula
of the cycle matrices and interval enclosures from 90 digits.
The left expression is degree four by the two distinct real
quadratic fields.

## Consequences for $d$

The arguments for the nonperiodic cases in [the four-gap law](four.md)
apply verbatim with $a=\nu,b=\mu$. The two cycles are both
equivalent to their reversals up to rotation, which is also
checked. Thus $(\nu,\mu)$ is a gap of $S$ with **both endpoints**
in $S$. Write $s=d(\nu)=d(\mu)$. For the right increment
$(d(\mu+r)-s)/r^{2s}$ the leading coefficient has period
$2\log(2665+12\sqrt{49321})$ in $\log(1/r)$. For the decrement
at $\nu$ the two log periods are
$$
       2\log(2665+12\sqrt{49321}),\qquad
       2\log\frac{321+\sqrt{103037}}2.
$$
The [nonconstancy proof](frequencies.md) and the
[strong profile approximation](densities.md) apply.
For example
$$
 \liminf_{r\downarrow0}
     \frac{s-d(\nu-2r)}{s-d(\nu-r)}
        < 2^{2s} <
 \limsup_{r\downarrow0}
     \frac{s-d(\nu-2r)}{s-d(\nu-r)} .
$$
This entails $d'(\nu)=0$ together with the power bounds
and constancy on the gap. The gap is above the interval
of Berstein's conjecture.
