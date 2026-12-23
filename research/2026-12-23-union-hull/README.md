# Safe finite-memory containing shifts for unions of short backgrounds

23 December 2026. This is a new structural reduction discovered while
auditing PR #105 head `db6a38607f59f5368e3af58b59e71c3bc8cf9677`.
Upstream remains `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`.
**No new spectrum interval, proof of (H), or true spectrum gap is claimed.**

## Construction and exact result

For two two-sided shifts X,Y and an integer m, let H_m be the shift
obtained by forbidding all words of length ≤m that do not occur in either
X or Y. Equivalently, it is enough to forbid the minimal absent words
(each proper prefix and proper suffix occurs in at least one of the two
shifts). Thus H_m is the **smallest** shift defined by bans of length ≤m
containing both X,Y. Any other such containing shift must allow every
finite union-language word and hence contains H_m. The H_m decrease as m
increases.

The independent suffix-prefix DFA checker prunes states without two-sided
extensions. It starts from all live states in each graph and tracks the
set of possible end states while reading a word. It enumerates permitted
union prefixes through length m; a first illegal extension is retained as
a ban precisely when its proper suffix is still in the union language.
No input language is executed as code. Two-sided live-state admission
proves that each reported short word occurs in an actual bi-infinite
sequence. Raw rational cylinder bounds using tails in [1/4,4/5] certify the
noncentral height cap, or provide a finite legal word whose central height
is larger than the cap irrespective of the remaining tails.

| Contained shifts | First safe m | Bans / live states | Exact maximum | Tail dimension |
|---|---:|---:|---|---|
| short13, short17 (mix1317) | 10 | 17 / 61 | (305487338−336863√26)/74090500 | (0.65069915410, 0.65069915412) |
| short13, cp35 (mix13cp35) | 12 | 41 / 136 | (43455331004−374667√26)/10598424556 | (0.65074686195, 0.65074686197) |

Both maxima are unchanged from the larger-max input (short17 or cp35
respectively) and are <4.09999. Every tested smaller memory has an
admissible finite word forcing height >4.1, and memory <8 is excluded by
monotonicity of H_m and the m=8 witness. Consequently these are minimum
memory lengths for **any** SFT containing both stated input languages
and keeping all heights ≤4.1 (even without reflection symmetry).

Each new language is a strict extension of both named inputs, with
explicit accepted formerly banned words; mix1317 is strictly contained in
mix13cp35. Both contain all binary words on 1,2, are reversal-closed, and
their two-sided live graphs are strongly connected. The all-2 hub can
be reached in at most 5 and 6 digits, respectively. Hence either background
is suitable for the earlier transfer theorem for 6,184 rational points
if the corresponding stable band (H) is proved.

Moreover deleting any single reversal orbit from either *given* finite ban
list violates the 4.09999 cutoff: 9 and 21 explicit legal high words are
checked. By monotonicity, no nontrivial orbit deletion from these lists is
safe at that cutoff. This is literal-deletion minimality, not maximality
among languages allowing other replacement restrictions.

The exact maxima are verified by legal eventually periodic tails and
80-digit rational isolation of all distinct terminal-window candidates,
rather than relying on a numerical cutoff. Dimensions are checked by
two independent arithmetic implementations of the transfer operator signs:
the existing checker, and a binomial-power / rational Taylor method with
72 terms and rigorous tails. Both sign checks pass each stated bracket.
The fitting script is optional and uses numerical discovery only.

## Significance for interval exploration

mix1317 gives almost the cp35 tail dimension (less by about 6×10^-6) with
61 rather than 128 states. It uses the same number of bans and states as
short17 but strictly enlarges its realizable tail set. Thus it is a
candidate to test before constructing the much larger cp35 table.
mix13cp35 provides a strictly larger safe background at the same exact
maximum as cp35, at the cost of eight additional live states. Neither
dimension improvement nor finite-memory inclusion proves that any
normalized sum has an interval.

## Replay

Place this directory beside `2026-12-23-transfer-independent` (the
independent arithmetic audit of PR #105 on which the raw DFA/max routines
depend); run from the repository root.

```sh
set -eo pipefail
d=research/2026-12-23-union-hull
python3 -B -S "$d/hull.py" | diff -u "$d/hull.json" -
python3 -B -S "$d/verify_dim.py" | diff -u "$d/dim.json" -
python3 -B -S "$d/original_dim.py" | diff -u "$d/original_dim.json" -
(cd "$d" && sha256sum -c SHA256SUMS)
```

Python 3.10+ standard library suffices for the exact checks. An optional
`fit.py` uses the existing NumPy fitting routine to make new coefficients;
it is not needed for verification. `BERSTEIN_ROOT` can select the pinned
checkout explicitly. The proof and receipts are deterministic.
