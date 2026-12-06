# One accepted graph, many guarded entrances

The published #43 interval starts at the algebraic height 4√1302/33.
For continuity with #46 use the slightly larger rational **4.373729**
(< 4.37373). Neither value is claimed to be a spectral boundary.
All 24 actual physical bands are retained, clipping the lowest one
at the rational floor. The upper value remains 4.37719584.

A simple rational cylinder splitter found **seven** shorter guard
profiles for the actual words; the most frequent, 1111/133, suffices
for fourteen charts. The two bulk trees are shared. Both bulk and
the 112 noncentral local cases have radius at most eight; the
number 23 in the untrusted search script is only a search bound.
The new finite checker instantiation independently kernel-checks the
trees at radius eight. The guard must never assume that a whole
ordered window across the mark avoids the forbidden words.

`GuardedFamily.family_sound` handles multiple profiles with the same
forbidden words, with only one semantic atlas and one verified
recursion. It proves the set inclusion for the entire covered interval
in the ternary Markov and classical Lagrange spectra. The profile
changes the fixed prefixes and guard, not the verified transition
semantics. On the L side, the common growing-separator construction
uses each local guard and a legal pad, with no assumption of global
symmetry. `R43Guard.five_releases_sound` joins five released pieces
through exact overlap arithmetic, from the exact #52 floor through
4.37719584, **conditional on their checker acceptances**.

The actual frozen #43 atlas, all 50 ratio caches (554 labels), and all
24 chart entrances pass executing the Lean checker. The bridge cell
(g571, relative bin 80) additionally accepts its 29 adopted rows and
rejects erasing a necessary child atom. The changed edge
word, invalid common tag and erased required root bit fail. The entire
**16,725,724-row** successor table has not been run in Lean in this
slot. This draft adds no numerical interval, registry change,
or claim that the 4.52 component is fully formalized.

## Replay

Use `verify-r43-lean.sh` atop the pinned #40, parent outward and r46
Lean builds. The released input at `ecf294ef83f85b3e87e6bd2cbea2376ed1a0aa48`
is under `research/2026-11-28-surgical-cap`. Follow its `verify.sh`
preparation commands through generation and unpacking, retaining its
products. Hard-link or copy `surgery-cont.alive.bin` as `adopted.bin`;
place `generate-selective.py` alongside the graph data. Generate
labels, tags and atlas with the untrusted scripts in `fixture/`.
The four hashes are in `input-sha256.txt`.

The chart proposer `python3 fixture/emit-r43-root.py DATA_DIR fixture`
reproduces `R43Roots.lean`. The finite guard search can be rerun
from `fixture/` with `probe-bounded.py`. The emitted instances are
checked independently by the Lean script; witness generation is not
a proof dependency.
