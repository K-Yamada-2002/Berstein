# Consequences and examples

## Power density in content

Suppose $\delta_2>0$. Fix one family of positive dimension.
The lower bound in (1) of [the statement](README.md) implies
$x\in S$ at each nonexceptional point of either scaled
annulus. In fact the lower count in (2) gives periodic
maxima arbitrarily close on each side. The central bounds
give $q\in S$ as well. By
[the support theorem](../2026-12-28-components/README.md),
$S\subset L\subset M$ here. Take the annuli of inner
radii $r/2,r/4,\ldots$ on both sides and dilate their
covers to the common coordinates $u=(x-q)/r$. For some
$0<\tau<1,\eta>0$,
$$
    \mathcal H^\tau_\infty\{u\in[-1,1]:q+ru\notin S\}
     \ll \sum_{j\ge1} 2^{-j\tau}(r2^{-j})^\eta\ll r^\eta .
$$
This content is the infimum of sums of interval lengths
to power $\tau$. It bounds the missing Lebesgue measure
up to a constant. In particular
$|[q-r,q+r]\setminus S|=O(r^{1+\eta})$.
All constants can be taken uniform over any fixed finite
family of such $q$.

Below 4.4 the periodic constructions and the limits use
only ternary digits, since a 4 would force height at least
4.4. Where we have the independent closed inclusion above
the lower reach, a full neighborhood already belongs to
the ternary spectra, except possibly at the lower endpoint
itself. Thus the two-sided density conclusion for the
examples in the conjectured interval also holds with
$L_3\cap M_3$.

## All the rational traces on the mesh

Use [the trace construction](../2026-12-28-traces/proof.md#2-the-exact-difference)
with its own notation $P,T,\mathcal D,\Delta$ and $q=4+\Delta$.
For the right and left components, respectively, a code $s$
gives blocks $P s$ and $P^*s$ after the first complement.
Fix the same initial choice $s_0$ on both sides. Use $P s_0$
on the right and $T^*s_0$ on the left as entrance words.
Thereafter take the pairs
$$
             (P^*s,\ P s)\qquad (s\in\mathcal D).
$$
Here $^*$ is reversal. The substitution identity gives
the exact central equation on every common code. The two
lengths are fixed and each alphabet has distinct words.
[The seam checks](../2026-12-28-traces/guards.md)
and [the padding proof](../2026-12-28-traces/growth.md)
give fixed endings at the two outermost ordinary seams,
preserving the last seam on each side and at least 13
twos beyond each pad. Add a fixed further common code
before the endings if necessary so every required
ordinary seam is present. All sites of the finite word
other than the mark have a uniform margin at $q$ with
arbitrary four-digit exteriors. The two free codes can
be independent and of different lengths, exactly as the
radius-window checks allow. Thus the family in
[the definition](families.md#1-definition) has dimension
$D>1/201$ by the derivative estimate in the trace proof.
Removing the fixed first choice from the variable code
does not change dimension, since its prefix map is
bi-Lipschitz.

For each $t\in[4.1,4.52]$ there is such a rational $q$
within $5\cdot10^{-14}$ of $t$, of denominator $<2^{98}$,
and there are at least $4\,200\,000\,000\,000$ of them
**inside** that interval. We conclude the power density
and (1)–(2) there. In particular, outside the scaled
exceptional covers, uniformly over all these centers
and $0<b-a\le r$ with $x\in[a,b]$,
$$
         \frac{d(b)-d(a)}{b-a}\gg r^{2d(q)-1-1/201}.
$$
Only the theorem on each **fixed** construction and
finiteness of the bounded denominator set are used for
uniformity. The length $10^{-13}$ in the approximation
does not follow from an effective density threshold.

## All 11,508 small-denominator levels

The [combined certificate](../../theory/verified/2026-12-27-rational-extension/README.md)
covers all reduced rationals in the conjectured interval
with denominator at most 300. It gives two paired returns
preserving the marked equation, along with safe pad exits.
Every mixed choice before those exits has all noncentral
positions at most $q-0.001$ for ternary continuation by
2s after the pads. Keeping an extra fixed long string of
twos makes the margin at least $0.0005$ on the finite
block for all four-digit exteriors. This follows from
uniform contraction at the retained 3s, and from the
automatic bound at digits 1 and 2.

The original returns can have unequal lengths. On the
first arm take the derivative lower factors
$\lambda_i=(Q_i+Q'_i)^{-2}$ with $Q'_i$ the preceding
continuant. The certificate gives $\sum_i\lambda_i^{1/50}>1$.
For length $n$ in return choices the products of these
weights have sum $(\sum_i\lambda_i^{1/50})^n$. Group by
the number of first choices, giving only $n+1$ possibilities.
Take $n$ large and one class with sum greater than 1.
Both arm lengths are now constant within each list.
Different codes give different first-arm words by separation
at the first differing choice, and different opposite
words by using any common infinite future and the exact
sum. The product lower factors are valid derivatives
from below. By continuity the sum remains greater than
1 for a slightly larger exponent. The separated cylinder
bound (give each symbol probability proportional to its
lower factor to this exponent) gives $D>1/50$. Thus
(1)–(2) hold with **$1/50$** in the lower exponents
without an $\epsilon$ loss. The previous density claim
for these levels concerned missing length in $L_3\cap M_3$.

## Checks and unresolved questions

Source `cff86b7c4d2080bfe60e7ea1be09bd0535c4792c`.
The pinned upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`
is unchanged. From the root, Python 3.12.2, one local
process per check:

```sh
set -eo pipefail
ulimit -t 65
time sh theory/verified/2026-12-27-rational-extension/replay.sh
time python3 -BS research/2026-12-28-traces/replay.py --audit
time python3 -BS research/2026-12-28-rational-dimension/examples.py | diff -u research/2026-12-28-rational-dimension/examples.json -
time python3 -BS research/2026-12-28-rational-dimension/check_examples.py
```

All passed. User CPU seconds were 3.53, 8.39, 0.10 and
0.02 respectively. The second rechecks seams and receipts,
without a new projection search. The last two are small
return examples. The finite checks do not verify the
analytical density and growth arguments. The renewal input
is [Naud's theorem](https://numdam.org/item/10.1016/j.ansens.2004.11.002.pdf#page=6)
with the map hypotheses verified in [counts.md](counts.md).
The moving-cap smoothing and the rational extraction proof
are used as proposed in this draft.

We have not proved $\delta_2=\delta$ in the remaining cases
of small positive dimension, nor positivity throughout the
rational points. In particular, a two-sided density estimate
at finitely many heights is compatible with a gap between
them. One possible approach to the missing exponent equality
would have to preserve a strict margin **after** a return
cut when extracting an exit from approximate pairs. Conditioning
the sample from the other end can change which locations
carry entropy. The forward extraction proof alone does
not supply this conclusion.
