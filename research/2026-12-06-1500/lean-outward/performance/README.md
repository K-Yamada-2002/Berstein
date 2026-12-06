# Faster untrusted witness generation

Apply the patch to a copy of the pinned exporter (SHA-256
`8829d56c1272eb032cc5f82c5c4f4cfa2c13ea5b1f94607bdc0149d0defb98e4`)
and compile with `c++ -std=c++17 -O3`. The only change delays allocating
error strings until tests actually fail. The Lean checker is unchanged.

On the fixed outward graph and bitmap, [0,4) (8,059 rows), all four
produced geometry tapes match byte for byte. The same-run wall times
were 14.12 and 5.32 seconds with other verification lanes active,
not a projection to larger runs. No upstream source was changed.
