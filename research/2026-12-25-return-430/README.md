# Uniform return ceiling within 8.34e-13 of height 4.3

2026-12-25 JST; independent exact finite audit. All classical
two-sided positive-integer words of global height at most 4.3 are
covered, rather than only a selected entrance chart.

**Proposition.** Let $H(a)=\sup_i\lambda_i(a)$, and let $H(a)\le4.3$.
For every finite contiguous block of $a$ (of any length), there is a
periodic bilateral word containing this block with height at most
$$B=4.300000000000833305.$$
The period can be chosen to consist of the given block and at most 69
additional digits. Also any left-infinite prefix of $a$ can be closed
on the right by at most 11 digits and then infinitely many 2s, with
global height at most $B$. By reversal the same holds for right-infinite
prefixes. In particular every actual witness at 4.3 has periodic
return ceiling at most 4.3+8.334e-13, independent of where its high
position occurs or which witness realizes it.

This is an upper bound, not a proof that periodic approximation is
possible **at exactly 4.3**, nor a new spectral gap or contained interval.

## Exact outer SFT

At height <=4.3 every digit is <=4, and any digit 4 with neighboring
fractional tails >=1/5 would force local height >=4.4, impossible.
Thus all digits are ternary. Every finite word in the frozen list
is necessary forbidden at 4.3: at its designated digit 3, a fractional
linear evaluation over the free tail interval $[1/4,4/5]$ gives a
lower bound strictly above 43/10. The independent audit_bans.py checks
all 48,011 such inequalities by exact matrix arithmetic and rational
endpoints. It also verifies reflection symmetry and reconstructs
d24.bans exactly (SHA256 below). The list need not exhaust all necessary
forbidden words.

Let $Y$ be the two-sided shift avoiding that list. Then $X_{4.3}\subset Y$.
Use automaton states recording the longest suffix that is a proper prefix
of a forbidden word. Edges append one digit unless a ban is completed.
The bi-infinite live graph is obtained by repeatedly removing vertices
with no predecessor or no successor among the reachable non-forbidden
vertices. This gives exactly the bi-infinite path graph: an infinite
past and future exist precisely for survivors; for any bilateral
avoiding word its states are determined by finite suffixes of at most
the maximal forbidden length. Conversely every bilateral graph path
avoids the list by the suffix property. Thus every finite block of
an actual word can be followed as a path on the live graph.

In the audited graph, every one of 896,236 live vertices is reachable
from the all-2 self-loop state (distance <=53) and can return to it
(distance <=16). Add first a path from the final state back to the hub
and then a path to the initial state; this closes the given block as a
periodic path adding <=69 digits. Separately, there are 600,533 live
states admitting an infinite all-2 future. Every live state can reach
one of these in <=11 steps. The graph-defined continuation preserves
the entire original one-sided past; it is not merely a periodic
approximation of a finite prefix.

## Global cap of the outer SFT

It remains to cap the height everywhere on *every* graph path, not
only at the marked position. Put $J=[1/4,4/5]$. For each vertex initialize
both future and past fractional-tail intervals to $J$. For each round,
replace the future interval at vertex $v$ by the hull of the maps
$x\mapsto1/(d+x)$ of the previous future intervals at all destinations
of outgoing digit-$d$ edges, and replace the past interval analogously
over incoming edges (using previous past intervals of their sources).
Inductively the intervals enclose the actual infinite tail values.
Every arithmetic reciprocal rounds lower down and upper up on an
integer grid. At an edge $v\overset3\to w$, Perron height is bounded
by 3 + upper-past(v) + upper-future(w). At digit 1 or 2 it is
at most 2+2*4/5=3.6. Taking the maximum after 100 exact rounds gives
the stated B.

No symbolic or arithmetic search estimate enters the cap. A second
implementation uses sorted proper-prefix states and independent
longest matching suffix transitions, CSR predecessors, separate
source/sink removal, 96 rounds and dyadic grid $2^{60}$. It agrees
exactly on every graph count and distance, and yields cap
4957562469810402732/1152921504606846976
(which is slightly smaller than B).

## Replay

The frozen checked inputs are five Base64 fragments of one xz stream
of lines "word designated_center". Standard-library Python decodes
and independently checks every line; no network dependency. To regenerate
the candidate list without the frozen fragments, make_bans.py can
discover it at exact threshold 4.3, depth 24 (a few minutes).

```sh
python3 audit_bans.py /tmp/return430.bans
# expected SHA256 356db36b17e0facd48fbb90da891a6ec07fe0a943b644681a30412f3faf56036
g++ -std=c++17 -O3 return_probe.cpp -o /tmp/return430
/tmp/return430 /tmp/return430.bans 100
g++ -std=c++17 -O3 return_independent.cpp -o /tmp/return430alt
/tmp/return430alt /tmp/return430.bans
```

Compare JSON to receipt-original.json and receipt-independent.json.
The candidate discovery is optional and not trusted by these checks.
