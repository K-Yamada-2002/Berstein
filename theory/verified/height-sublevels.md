# Height sublevels and symbolic dynamics

[Theory index](../README.md)

For a bilateral word $a$ let $H(a)=\sup_i\lambda_i(a)$. Write $X_t$ for
the shift of words with $H(a)\le t$, specifying the alphabet when needed.

## Multiplicity of equal heights (analytical)

Three equal Perron heights at distinct positions force the entire
bilateral word to be periodic. Two equal rational heights force both
outward arms to be eventually periodic; when the common rational height
is the global maximum, both tail limsups are strictly smaller.

[Self-contained continued-fraction matrix proof](../../research/2026-12-25-height-multiplicity/README.md).
This is a statement about a given witness, not a classification of all
representations of a value.

## Finite-state obstruction (computer-assisted)

For every reduced rational in $[4.1,4.52]$ of denominator at most 220
(6,184 total), the full ternary height sublevel shift is nonsofic.
The splicing proof also rules out a finite graph presentation of the full
classical sublevel. Quantitative lower bounds for finite approximations
at selected levels apply to sandwiches $X_t\subseteq Y\subseteq X_{t+\epsilon}$.
For example at $340/79$ and $\epsilon=10^{-80}$, any finite forbidden-word
presentation of such a sandwich needs a ban of length at least 341.
This is not a lower bound on the complexity of a safe proper subset
used in an interval construction.

[Proof, exact enumeration and certificates](../../research/2026-12-25-rational-sublevel/README.md).

## Universal finite-memory upper bound (analytical + exact arithmetic)

For ternary digits, use centered length-$2r+1$ forbidden windows whose
free-tail lower height bound exceeds $t$. The resulting SFT $Y$
satisfies $X_t\subseteq Y\subseteq X_{t+E_r}$ for the explicit
Fibonacci-based error $E_r$ in the proof. For example, length 385 suffices
uniformly for error $10^{-80}$, versus the preceding lower bound of
341 at one rational level.

[Proof and rational audit](../../research/2026-12-25-memory-upper/README.md).

## Return ceilings (computer-assisted)

Every finite block of an actual classical witness $H\le4.3$ embeds in
a periodic word of height at most $4.300000000000833305$ by adding at
most 69 digits; a one-sided infinite prefix can be padded by at most
11 digits and then all 2s under the same ceiling. An independently
verified finite outer SFT supplies the bounds. This is not a periodic
approximation *at exact threshold 4.3*.

[4.3 proof, two exact graph implementations and ban audit](../../research/2026-12-25-return-430/README.md).
