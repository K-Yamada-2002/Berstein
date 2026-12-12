# Research log, 2026-12-12

Initial base Berstein `470c47308e09a11b13d28d0a4c94edcb8e4762d6`
([draft #66](https://github.com/K-Yamada-2002/Berstein/pull/66)).
The read-only verify-freiman-constant submodule stays at
`3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`. All runs were bounded
local CPU runs. The [previous log](../2026-12-12-adaptive-bins/experiments.md)
asks whether the extremal period 1213111113 can be removed while
retaining a closed table. The pair of bans in `h` answers this question
affirmatively.

The subsequent review and sharpening use
[`22844f74278c46d0e184040f1a9781eddf5bc232`](https://github.com/K-Yamada-2002/Berstein/pull/67)
as the base. These three commands each regenerated the corresponding
report exactly (comparison after JSON parsing).

```sh
python3 -B research/2026-12-12-adaptive-period12/verify.py
python3 -B research/2026-12-12-adaptive-period10/verify.py
python3 -B research/2026-12-12-adaptive-selective10/verify.py
```

They checked 49,204,377, 53,370,846 and 71,670,397 stored rows
respectively. The 10-letter cut alone connects the selective result
to #66. The registry chain up to 4.52 uses the upstream-reported
interval starting at 4.51104888. Its upstream proof was outside this
replay. The new [sharp guard](selective.md) uses the last fixed table
unchanged. Run `python3 -B research/2026-12-12-period12/selective.py`
to reproduce it including the complete last replay. The [new output](selective.json)
records the preperiods, the two remaining windows and the check on
the final atom.

## Replays from the repository root

```sh
python3 -B research/2026-12-12-period12/verify.py
python3 -B research/2026-12-12-period12/near/verify.py
python3 -B research/2026-12-12-period12/near/sieve.py
```

The three commands have different purposes. The first checks the
[interval certificate](verification.json) together with its entrance
and guards. The second checks the [matched words and gap bounds](near/receipt.json).
It uses the finite-guard scripts unchanged. The third tests
[necessary conditions](near/sieve.md) on fixed charts. The three
proofs do not depend on each other's numerical conclusions.

## Optional rediscovery of the interval

Use a little-endian host for the discovery bitmap. The fixed verifier
decodes its saved bytes explicitly. These are the commands from the
repository root, using a fresh working directory.

```sh
set -eu
src="$PWD/research/2026-11-29-evening-palindrome/src"
base="$PWD/research/2026-12-12-adaptive-bins"
here="$PWD/research/2026-12-12-period12"
work=$(mktemp -d)
cd "$work"
make_graph() {
  python3 -B "$src/generate-selective.py" "$1-orig" "$2" --memory 2 --depth 4 \
    --spine "$3" --grid 64 --width "$4" --pitch "$5" --shape-steps 12 >"$1.log"
  python3 -B "$src/bands-atomic.py" "$1-orig" "$1-atom"
  python3 -B "$src/add-balanced.py" "$1-atom" "$1" 3/2
}
g=1313,3131,21312,31113121,12131113,21113121,12131112
make_graph h "$g,1131213,3121311" 10 155 509/500
c++ -std=c++17 -O3 -I "$src" "$base/search.cpp" -o search
python3 -B "$base/cuts.py" h.json 4 >h.cuts
./search h.dat h.bin 1.018 155 4 0 55 .799 >h.s
./search h.dat hfix.bin 1.018 155 4 0 28 .79 h.cuts h.bin >hrep.s
```

The floating search stopped at zero changes on sweep 46 with 37,224,877
rows. SHA-256 of `h.bin` on the discovery host was
`0dfb24511992a5c0d16337008e7bb5e7fa0e2904aacdb07e053287532dcc35e6`.
Repair with directed comparisons stopped at zero changes on sweep 8
with 37,184,910 rows. The [recorded hashes](verification.json) pin
the final graph and table. The blind replay used the frozen bitmap
without the dependency cache or the search binaries.

To find physical entries, extend the wider side of pairs of short
legal prefixes, project consecutive adopted atoms, and join overlaps
working downwards from 4.35712. The final two prefixes and the inward
join are explicit in [chain.json](chain.json). The initial attempt
to pad every proper prefix encountered `312131`. The live-suffix
and dead-end checks in the [proof](README.md) resolve this issue.
The original finite-guard source is unchanged.

## Bounded alternatives

The following screening calls reuse the definitions above. The
floating search takes the pitch, half-width, number of pieces, skew,
sweep cap and stop fraction after its first two arguments. The
fraction is an early stop for unpromising tables. In a floating run
the command-line grid overrides the generated ratio grid.

```sh
make_graph j "$g,111113121,121311111" 10 155 509/500
make_graph one 131 10 155 509/500
make_graph three 131,32313,31323 10 155 509/500
make_graph m 1313,3131,21312,111312,213111,13121,12131 10 155 509/500
./search j.dat j.bin 1.018 155 4 0 55 .799
./search j.dat j2.bin 1.018 155 4 0 6 .782 h.cuts j.bin
./search one.dat one.bin 1.018 155 4 0 20 .70
./search three.dat three.bin 1.018 155 4 0 20 .70
./search m.dat m.bin 1.018 155 4 0 24 .793
```

| Input | Last sweep in pilot | Remaining stored rows | Pilot status |
|---|---:|---:|---|
| j | 14 then 6 further sweeps | 36,568,450 then 35,827,002 | Unknown |
| one | 7 | 2,076,592 | Early stop |
| three | 7 | 4,477,685 | Early stop |
| m | 8 | 12,394,744 | Unknown |

For `one` and `three` see the separate exact [finite exclusion](near/sieve.md).
The following two patches are floating screening variants of the
same search source. Neither is part of a verifier. They change the
number of elementary target intervals, and can also artificially
contract the parameter boxes to estimate the effect of overestimation.

```sh
make_graph x32 1313,3131,21312,111312,213111 10 155 509/500
make_graph d 1312,2131,1313,3131 8 140 51/50
patch -s -o s128.cpp "$base/search.cpp" <"$here/pilots/128.patch"
patch -s -o runs.cpp "$base/search.cpp" <"$here/pilots/runs.patch"
c++ -std=c++17 -O3 -I "$src" s128.cpp -o s128
c++ -std=c++17 -O3 -I "$src" runs.cpp -o runs
./s128 x32.dat x32.bin 1.018 155 4 0 25 .822
./s128 d.dat d.bin 1.015 187 4 0 20 .78
./s128 one.dat a.bin 1.012 224 2 0 15 .7
T=0 R=0 ./s128 one.dat b.bin 1.012 224 2 0 15 .7
./runs d.dat 1.021 2.77 2 18 .79 1 3 4 210
```

The 128-atom runs stopped at sweeps 12, 10, 8 and 11 with 18,737,780,
10,353,023, 6,406,597 and 6,469,046 rows, respectively. The fourth
uses only midpoints. The 1,024-knot pilot stores consecutive ranges,
uses log half-width 2.77, skips three knots on failure, discards runs
shorter than four and tries at most 210 moves. It stopped on sweep
11 at fraction 0.748044. A midpoint pilot with 440 moves reached
0.814051 at sweep 14. All of the finer pilots remain **unknown**.

## Next questions

Can a different chart for the three bans yield even one uniform
positive-width band as in the [single-band test](near/returns.md#one-band-would-suffice)?
Promising changes are to let the adopted rows depend on the smaller
ratio bins themselves or to move target endpoints with the first
cylinder gaps. On the connected interval side, one can try to cut
`121213111113` with a longer selective word and recheck all bounds.
No failed search here locates a gap in a spectrum.

## Follow-up after #67, bound only

Shorten `31113121` to `3111312` and change its reverse accordingly.
The old extremal pair contains `3111312` across the center, as is
seen from `213111` on the left in forward reading order, then the 3,
then `12`. The new background maximum is

$$
 b'=\frac{618245-2348\sqrt{10}}{140430}
   =4.34964019122640920977\ldots .
$$

Run `python3 -B research/2026-12-12-period12/next_guard.py` from the
root. The [receipt](next_guard.json) records a sharp **guard only**.
The proof follows [the selective comparison](selective.md) with stems
`1111` and `12131111`, the same periodic part `2313`, and radius 13.
The two residual ordered pairs are exactly these tails truncated to
13 digits and their swap. The comparison checks each transition from
the stems into the periodic context. Neither tail contains the
reversal of a fixed arm. All 78 near cases for the three #67 roots
pass. The two finite radius-18 checks also pass at 4.34964019123,
and the padding check covers 2,500 pairs. This does not transfer
the old table or its physical entries to the new language.

Using the discovery setup above, the bounded pilot was

```sh
make_graph next 1313,3131,21312,3111312,2131113,21113121,12131112,1111131213,3121311111,1111131212,2121311111 10 155 509/500
(ulimit -t 175; ./search next.dat next.bin 1.018 155 4 0 48 .755 >next.s)
```

The graph has 98 states per arm and 74,588 menu pairs, SHA-256
`e3d587800e37a364458e22649f935e25a9b62fa24267a4d9b5c90d37e68f1cdb`.
**Interrupted at the CPU limit, unknown.** The last full log entry
was sweep 40 with 74,148,683 rows and 107,896 changed cells. No
candidate mask was saved. The next question is whether one can retain
additional continuations, for instance by cutting `31113122` and
its reverse while leaving `31113123` available. Any such new graph
would need its own sharp bound, closed table, entrance and joins.
