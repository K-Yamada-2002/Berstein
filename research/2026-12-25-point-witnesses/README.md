# Exact points in two target physical root bands (not interior)
The isolated defect formed by reversing the left word, inserting the marked digit 3, and appending the right word is padded on both ends by infinitely many 2s. The noncentral 3 positions have height strictly <4, checked by exact Q(sqrt(2)) iterated inverse maps; centers 1 and 2 also have height <4. The central heights are strictly inside their target band:
- A: defect 32232131122223, mark index6, height (960255164+6808 sqrt(2))/224250233 ≈4.282112794798891.
- B/J/AB: defect 3312311312111111, mark index7, height (2710292−493 sqrt(2))/631858 ≈4.288297042553469 (AB reverses the defect).

Thus each number belongs to M using the isolated defect. For L, put copies of the same finite defect in a two-sided sequence with successive gap lengths of digit 2 tending to infinity in the forward direction. At every center3 within a copy, the local CF sums converge to the corresponding isolated-defect value by uniform contraction in the continued-fraction tails. No additional 3 occurs in the padding, and other digits have height <4. Hence limsup equals the central exact radical. No interval, density, gap, or endpoint result is claimed.
Float discovery ranks possible ultimately-2 words; `audit_point.py` independently computes the exact values without using discovery matrices or language cap/guard assumptions. From this directory, replay:
```sh
for n in A B J AB; do
  python3 find_point.py "$n" > "$n/replayed-point.json"
  cmp "$n/point.json" "$n/replayed-point.json"
  python3 audit_point.py "$n" > "$n/replayed-audit.json"
  cmp "$n/point-audit.json" "$n/replayed-audit.json"
done
```
