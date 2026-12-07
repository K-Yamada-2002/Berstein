# Automatic exact gaps from local-height constraints and reversible tails

Independent implementation and regression records for the already
certified gaps below 4.1. The five originally numerical leads were
[already proved on 2026-11-23](https://github.com/K-Yamada-2002/Berstein/blob/da9f2937c829fd795d7ca365654ef6aa81c23afd/research/2026-11-23-below-4p1-gaps/README.md#exact-endpoints-of-the-five-numerical-leads).
This folder reproduces their exact endpoints and the published
4.080495 control using a separate suffix-graph implementation. It
does not claim new gap locations, endpoints, or any gap inside the
Berstein interval. See [the 4.0601 regression](balanced-40601.md)
for the last of the five earlier results and
[the paper's numerical list](https://arxiv.org/html/2611.27731v1#S1.SS2)
for the original leads. No interval or figure registry is changed here.

| Nominal point | Left endpoint (approx.) | Right endpoint (approx.) |
|---|---:|---:|
| 3.9453 | 3.945294554789496 | 3.945307893557120 |
| 3.95155 | 3.951548419840045 | 3.951550757433075 |
| 3.963358 | 3.963356493263111 | 3.963361431317751 |
| 3.9703953 | 3.970388270747051 | 3.970404390292784 |
| 4.080495 | 4.080492968601351 | 4.080499962358998 |

The endpoints are specified exactly in `summary.json` by outward eventually
periodic continued fractions `[p,P]` on each side of the marked digit 3:
the number is 3 + [0; p_L, overline(P_L)] + [0; p_R, overline(P_R)].
The exact radical expressions are also recorded.

## Why this excludes classical Markov heights

Fix the rational ceiling U in `cases.tsv`. A height ≤ U < 4.4 cannot use
a digit ≥ 5; a 4 with both neighbors at most 4 has height at least
4 + 2/5. For each prospective witness all tails therefore lie in
J = [1/4, 4/5] (first bound the tails by [0,1], then refine once on each
side). A maximizing position exists after taking a shift-limit of
positions approaching the Markov supremum. Digits 1 and 2 have height
at most 3.6, below every target. All possibilities for the marked 3
are included.

`markov-limit.py` checks directly that each input forbidden word has a
position whose height lower bound, using unrestricted ternary tails
outside the word, exceeds U. Every bounded Markov sequence must avoid
these words. The suffix graph uses proper prefixes of the words and
rejects transitions which would finish a forbidden word. Taking the
longest such suffix of every prefix of a sequence gives a graph path.
Deleting states without a predecessor or successor cannot delete a
bi-infinite path.

At a finite centered graph path, the allowable continuations beyond
the path depend only on the states at its endpoints. For a leftward
tail, track a set of possible incoming states. Greedy digit choice,
with order reversed at each position because t ↦ 1/(d+t) is
decreasing, gives the exact extreme continued fraction. The gap between
the possible t intervals for two different digits makes this first
different-digit comparison strict. The pair of current state/subset
and parity eventually repeats, so the actual extrema are eventually
periodic. Rational tail boxes bound the resulting exact values. The
two arms are independent in this relaxed graph language.

The finite split tree classifies every path into below the test
point, above the test point, or beyond U. Branches dominated by
already enclosed extrema cannot move either extremum toward the test
point. If a centered-only ban is provided, it is checked by a strict
rival lower bound versus a central upper bound on that same finite
word; it is *not* disallowed in the background shift. Every remaining
interval has exactly one canonical winning pair for each endpoint,
with strict separation of all other extrema. This is a global
exclusion, not just a hole of a positive-proof chart.

## Why the gaps are maximal in both spectra

The witness checker evaluates all neighborhoods up to a finite radius.
Beyond this checked range a full window lies within one of the
periodic tails, and all its phases were already checked. It compares
rival upper bounds to the marked lower bound, with ties checked by
equal exact radical expressions. Thus the selected extrema really
are Markov values. Every tail period here is conjugate by rotation
to its reverse. A long marked block followed by its reflected copy
can therefore be joined at each end by a short splice which continues
the pure periodic tail exactly. Periodic repetitions of these paired
blocks are Lagrange values. As both tail lengths grow, any potential
maximum stays at bounded distance from a mark (giving a local value
of one of the two witnesses), or locally tends to a pure tail phase
(also bounded by the witness height). The marked values converge to
the endpoint, so closedness yields Lagrange membership. The JavaScript
checker independently verifies the two splice alignments and encloses
the maxima of concrete repetitions with 4, 8 and 16 copies of the
tails. These finite trials illustrate, not replace, the limiting
argument.

Run `bash run.sh /tmp/berstein-gap-replay`. Python uses only the
standard library; Node uses BigInt. No Lean claim and no probabilistic
error.
