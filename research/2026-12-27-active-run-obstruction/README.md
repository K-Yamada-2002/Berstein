# Obstruction to improving the relaxed guard with long active words alone

27 December 2026 JST. The previous rank-dependent construction has the
certified lower reach
$$B_*=(8311159988035657-339714260\sqrt{10})/1927537420105401.$$
It uses a fixed Hazel chart, an active-edge designation, and four monitored
path exclusions. The guard is a uniform maximum over a relaxed graph
which does **not** enforce the old per-row rank policy.

A restriction of the form “forbid an active word of length at least 11”
can remove only a run containing at least 11 consecutive active edges.
The [explicit periodic witness](explicit-active-witness.json) of length
368 is legal in the old ordinary Hazel graph, avoids every old literal
ban and all four existing monitored-word exclusions, and closes at
ordinary state 16. Its longest cyclic active run has length 10,
including the seam of the period. The [independent quadratic audit](period-audit.json)
compares all 368 cyclic Perron heights exactly and finds its unique
maximum at index 187:
$$4.31180159050316831368837559763500335\ldots$$
The distance below B* is between 4.53131187634041003e-18 and
4.53131187634041004e-18.

Consequently **no uniform noncentral height cap over this same relaxed
background, obtained only by adding all-active exclusions of length
at least 11, can move below B* by even 10^-17.** The witness survives
every such exclusion irrespective of which source states or words are
chosen. This is not a bound on spectral interval inclusion or the actual
rank-restricted realization; another strategy, or a restriction that
also uses shorter active runs or nonactive occurrences, may evade it.

An exact finite graph for the much stronger restriction of *all* active
runs to at most nine digits gives an upper cap near 4.311744152618888.
This suggests shortening monitored patterns rather than progressively
lengthening them. A concrete new **conditional guard** uses five monitored
words:
- state 17: `1121311231`, `1131211231`
- state 32: `32113121123`, `321121311231`, `3231323132`

The exact relaxed graph with 679 states and 1786 edges, including the
fixed entry `111111 / 1231`, has certified noncentral cap strictly
below 4.311744152619380. This is a possible extension of roughly
5.74e-5 **if** the old rank-policy and local protection method can be
made to avoid these five words. The state-17 patterns are shorter
prefixes of the previous words; the candidate requires new protection
obligations. No closure or interval is claimed for it here.

## Reproduction

    sh replay.sh

The independent periodic max check uses exact quadratic sign and
rational brackets, not numerical sampling or the witness generator.
The separate cap routine uses dyadic/decimal integer interval bounds
on a finite forward and reverse state graph. The original fixed chart
is independently regenerated and pinned. The interval registry and
figure are unchanged.
