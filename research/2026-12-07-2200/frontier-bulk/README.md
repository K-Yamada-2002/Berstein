# Where the current outward construction is limited

This is a diagnostic run, not a new interval or a new gap for the unrestricted
spectra. The reference is the 20-symbol outward model in [#56]. Here we ask
what actually determines the upper bound at an **unmarked** position, rather
than use another finite-depth bound. The alternative runs use the same nine
background words and shorten the last outward ban to a prefix of
`13121212131113121212`. Model 100 instead keeps all of #56 and additionally
forbids `3121212131`.

| Model | Upper value in the homogeneous outward language, rounded here |
|---|---:|
| B7 | 4.37346384676078107173 |
| B8 | 4.37347047880840291244 |
| B9 | 4.37347255938003641105 |
| B10 through B19 | 4.37347324126200887871 |
| B20 (#56) | 4.37347394090243532483 |
| 100 (surgical cut) | 4.37345896816171758501 |

The 10–19 plateau is exact: the unique maximizing *arms* agree across
all ten models, not merely their numerical height. For the extra word in
model 100, both maximizing edges are phases of one actual 14-periodic
orbit, `11131212121213`. Its Markov and Lagrange value is
`12 sqrt(252590)/1379`. This word is admissible in model 100; the
extra ban hits the old B20 maximizer instead.

## Why the bound is exact

A centered 3-edge fixes past/future states of a finite suffix automaton.
Deleting vertices without predecessors or successors preserves every
bi-infinite run and leaves each remaining edge extendible in both
directions. Reversed paths admit a greedy extremal ray by retaining the
set of currently possible states; continued fractions alternate the
choice order. The state subset and parity are finite, so each extremal
ray is eventually periodic. A forward greedy ray is analogous. The
digit-1 or digit-2 cases are at most 3.6 using the tail bounds [1/4,4/5].
Taking the maximum over the 3-edges therefore gives the exact bulk cap in
each displayed model. A separate 104-step directed rational recurrence
independently encloses the cap, rather than replaying the greedy rays.
The decimal bounds in `results/` are outward enclosures.

The maximizers in B7, B8, B9, B10, B19, and B20 are **not** periodic:
extend the eventual right period back through the actual center phase and
compare with the supplied left arm. Nevertheless each cap belongs to both
classical spectra. The relevant graph is strongly connected (tested
forward and backward); any finite window about the maximizing edge can
be closed to a periodic path by adding a connecting path. The centered
value of these periodic words converges to the cap by continued-fraction
contraction, and the global Markov value is trapped between that value
and the cap. A periodic word has the same Lagrange and Markov value, so
closedness gives membership of the limit. For the six languages we
provide thirty explicit words strictly below the corresponding cap. The
second implementation verifies all 1,547 phases with exact arithmetic,
and in each language the five displayed values strictly increase. These
controls illustrate the convergence argument; the proof of membership
does not depend on inferring a pattern from the finite list.

In model 100 there is a simple periodic detour even though the cap itself
is periodic. The words `(11131212121213)^k 213` are cycles at suffix
state `213`. Their periods are not divisible by 14, so none is the
unique maximizing orbit; they have strictly smaller values. A window in
the middle of the repeated block converges to the maximizing word as
`k` increases. Thus at this particular value there is *no adjacent
gap on the left in the full spectra*. This says nothing about distinct
small gaps approaching the same value from the left. The independent
audit checks six samples, ending with a distance of about 3.59e-53.

None of this shows that a full interval goes down to any listed cap,
that the cap is an endpoint of a connected component, or that the
unrestricted spectrum has a gap. An interval also needs the marked
chart, a uniform closed successor cover, all near-marked guards and the
two-sided separator argument.

## Reproduction

Run `bash reproduce.sh /path/to/new/output` with Python 3 and Node.js.
The ban lists are fully specified in `languages.json`. All rational
comparisons are exact or directed; no float tolerance enters the
assertions. The summary stores actual periodic controls instead of
requiring their inputs from a private scratch path.

[#56]: https://github.com/K-Yamada-2002/Berstein/pull/56
