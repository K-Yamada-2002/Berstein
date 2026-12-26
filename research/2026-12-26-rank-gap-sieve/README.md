# Finite alternating-prefix rank sieve for all-path Markov gaps

2026-12-26, building on the independently proved
[all-path semidecision](../../theory/verified/2026-12-26-all-path-gap-sieve/README.md).

**Bounded discovery, with separate exact certificate verification.**
Use Aho-Corasick suffix transitions for all ordinary forbidden words,
prune dead past/future states, and use integer finite alternating-prefix
ranks instead of solving a separate eventual-periodic extremizer for
every state. This is particularly useful as the number of states grows.
The graph includes viable transient edges between SCCs. The C++ search
does not itself certify an unbounded stopping theorem; equality, the
round/depth limit or resource cap can leave a target undecided.

A positive stopping report requires strict rational upper bound below
the target; the independent finite-radius verifier reconstructs every
strike and every remaining viable edge upper bound before any gap is
accepted. All continued-fraction matrix arithmetic uses GMP, including
arbitrarily long seed words. Rank keys use at most 60 bits for depth 30.
The seed file is written atomically and each word is checked against
the exact threshold on restart. The current resource cap is 1.2 million
viable states after graph construction (not a bound on construction
memory).

[Independent code and arithmetic audit](independent-audit.md) includes
60 random graph comparisons and 1,896 exhaustive finite rank checks.
Two already-known gap points (4.080492 and 4.08050004) reproduced.
The latter uses 89 bans instead of the other checker's 91 and 350
rather than 358 viable vertices. Both are independently certified with
radius 11 rational upper bounds. This is not a new gap.

## Replay

Run from this directory, with an empty temporary work directory,
C++17, GMP headers/library and Python 3.10+.

```sh
set -eo pipefail
work="$(mktemp -d)"
g++ -O3 -std=c++17 rank_gap_sieve.cpp -lgmpxx -lgmp -o "$work/sieve"
g++ -O2 -std=c++17 check_rank.cpp -lgmpxx -lgmp -o "$work/rank-check"
"$work/rank-check" | diff -u rank_graphs.jsonl -
python3 -BS compare_graph.py
"$work/sieve" 4.080492 45 24 "$work/a.bans" > "$work/samples.jsonl"
"$work/sieve" 4.08050004 45 24 "$work/b.bans" >> "$work/samples.jsonl"
diff -u samples.jsonl "$work/samples.jsonl"
python3 -BS ../../theory/verified/2026-12-26-all-path-gap-sieve/check_all_paths.py "$work/samples.jsonl" | diff -u independent-caps.jsonl -
cp overflow.seed "$work/overflow.bans"
if "$work/sieve" 4.1 1 8 "$work/overflow.bans"; then
  echo "ERROR: unsafe seed was accepted"; exit 1
fi
cp long-valid.seed "$work/long-valid.bans"
"$work/sieve" 4.1 0 8 "$work/long-valid.bans"
```

The numerical experiments near 4.3118 reached resource limits rather
than verified new gaps. See the dated exploration record separately.
