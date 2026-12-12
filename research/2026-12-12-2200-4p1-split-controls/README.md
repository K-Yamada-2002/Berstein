# 4.1: relax the ratio and shape obligations on a frozen chart

No new interval or gap. This is a finite negative result about a
particular proof chart, not a spectral obstruction at 4.1.
Keep the smallest five-ban input of
[draft #65](https://github.com/K-Yamada-2002/Berstein/pull/65):
24 states per side, 32 atoms, 281 ratio bins of pitch 51/50, same
shape boxes, moves and state definitions. Its graph hash is
`c790df8afe7742e50b0ed845b2fe9825a75e89bb81a7408e4bdda2039267b4e5`.
All modes start with all 5,179,392 atoms and delete in place.

| Test | Survive sweep 12 | End |
|---|---:|---|
| Pinned common-bin relaxation (AND) | 0 | zero at 12, independently reproduced |
| Deliberately permissive full-box union (OR) | 2,553,389 | 2,067,713 after 30, not settled |
| One sample per each of four pieces, child intersection by piece | 0 | zero at 12 |
| Four exact ratio samples, unrefined derivative bounds | 0 | zero at 12 |
| Four exact ratio samples and fixed shape midpoints, point derivative enclosures and possible-bin union | 260 | zero at 13 |

See [sweep counts](rounds.tsv). The last three modes kept all
50,554,740 reflected rows of the successful #66 certificate intact
in full-sweep positive controls. The reported count is double the
stored half. The extra positive bin of the original input was
empty in that control. This is not a second proof of #66.

## Why the strongest relaxation is a necessary test

Use one dyadic midpoint in each of the two rounded shape boxes and
the four exact ratios `P^(k+(2j+1)/8)` in a parent bin. A uniform
proof of the parent atom must cover those four sample points, even
if it splits shape/ratio boxes and picks a different donor chain
at every point. There need not be continued-fraction prefixes
realizing the samples; the claim is about coverage of the whole
frozen box.

For each move compute the derivative multipliers at those shapes,
with exact continued-fraction extension matrices and the outward
48-bit anchor enclosures. For one side at shape r, parent anchor x,
child anchor y and extension matrix a,b,c,d, the multiplier is
`((1+r*x)/(d+r*b+(c+r*a)*y))²`. Use directed Wide integer arithmetic
to enclose it. Given multiplier intervals A,B, the resulting
child ratios lie in the sample's ratio times
`[B.lower/A.upper, B.upper/A.lower]`; equal constant tags keep the
ratio. Use lower and upper enclosures for the powers in the direction
that enlarges the list of possible bins. Include both bins when a
ratio may lie at a cut. A candidate donor may use any child atom
present in *any one* of those bins. This union over-enrolls
incompatible donors, and a chain at one sample need not work at
another. At the sample, enclose all donor intervals outwards,
the target band inwards, and test coverage by the merged union.
These relaxations can only retain more atoms.

If a proof table were present before a deletion, each of its
actual donors at any selected sample is available in this relaxed
test, so its claimed parents cannot be deleted. Induction also
works for the in-place pass. Empty final mask rules out nonempty
closed families in this *same* chart for coverage of the whole
parent boxes, even with arbitrary splitting simply to choose
donors for the same fixed moves, knots, and coarse child chart.
It does not rule out changing shapes that must be covered,
refining the child chart, designing new moves or knots, or other
proofs. The deliberately weaker full-bin OR is not a valid way to
pick donors: it may use a donor at an incompatible ratio.

In the intermediate point test the original derivative enclosures
must entire fit in the required child range; we check only the
necessary bins at each ratio sample and intersect the rows on
those. The quarter test requires only one rational midpoint per
quarter but uses full-quarter child bounds. Neither intermediate
test is assumed equivalent to the final shape-point relaxation.

## Replay

Use the clean sources of main `88870cc9570fb14eced40600f8026471eecb5768`
(in particular `research/2026-11-29-evening-palindrome/src`) and the
`powers.py` and `necessary.cpp` of #65 head
`950b9d24c5fa96bb5f2ad7476113f620ab305317`. Use `cuts.py` from
#66 head `470c47308e09a11b13d28d0a4c94edcb8e4762d6`. From a new
temporary directory with files beside the README identified by
`$here`, and the pinned paths identified by `$src`, `$draft65`,
`$draft66`:

```sh
python3 -B "$src/generate-selective.py" base 131,2132,3132,2312,2313 \
  --memory 2 --depth 4 --spine 10 --width 140 --pitch 51/50 --shape-steps 10 --grid 32
python3 -B "$src/bands-atomic.py" base atomic
python3 -B "$src/add-balanced.py" atomic input 3/2
echo 'c790df8afe7742e50b0ed845b2fe9825a75e89bb81a7408e4bdda2039267b4e5  input.dat' | sha256sum -c
python3 -B "$src/audit-input-unfolded.py" input.dat input.json
python3 "$draft65/powers.py" input.json > cuts
python3 "$draft66/cuts.py" input.json 4 > quarters
python3 "$draft66/cuts.py" input.json 8 > eighths
python3 -c 'import json;print(*(w or "_" for w in json.load(open("input.json"))["ext"]),sep="\n")' > exts
c++ -std=c++17 -O3 -I "$src" "$draft65/necessary.cpp" -o necessary
for t in union quarter point shape-point; do
  c++ -std=c++17 -O3 -I "$src" "$here/$t.cpp" -o "$t"
done
./necessary input.dat cuts 18
./union input.dat cuts 30  # exits 3 (unknown/nonempty)
./quarter input.dat quarters 18
./point input.dat eighths 18
./shape-point input.dat eighths 18
python3 "$here/shifts-check.py"  # 16,107 rational boundary-near checks for quarter shifts
```

To repeat the positive control, generate the #66 input with its
recorded seven bans, width, grids and shape steps. Materialize
`entry.bin`-style 0/1 bytes by expanding each little-endian
64-bit word into 64 atoms; fill positive bin k with the negative
bin -1-k of the reversed geometry. Keep the extra positive bin
empty. Generate the fine cuts and ext words from the same control
JSON. Run each of the last three checks with 1 sweep and pass that
expanded bitmap as the optional last argument. The frozen half-mask
and graph hashes are those of the #66 receipt. This tests the
deletion logic on a known nonempty certificate, not its physical
entrance. No use of these results to change the interval atlas.
