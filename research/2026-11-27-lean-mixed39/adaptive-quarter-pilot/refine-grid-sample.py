"""Refine the four pinned #66 witness chains without re-running path search.

The mask words, transition identities, derivative boxes and transport bounds
are unchanged. Recompute only parent and derivative-shift cut enclosures.
"""
import re
import sys
from fractions import Fraction
from math import isqrt
from pathlib import Path

data = Path(sys.argv[1]).read_text()
unit = 2**48
pitch = Fraction(509, 500)


def cut(n, e):
    v = unit**n * pitch**e
    f = int(v)
    for _ in range(n.bit_length() - 1):
        f = isqrt(f)
    assert f**n <= v < (f+1)**n
    return f, f + int(f**n != v)


def nums(s):
    return list(map(int, re.findall(r'-?\d+', s)))


print("import AdaptiveGrid\nimport AdaptiveState0\n\nnamespace Berstein.AdaptiveGrid")
print("open Berstein.AdaptiveQuarter Berstein QBounds\nset_option maxRecDepth 50000\nset_option maxHeartbeats 3000000")
print("def chart66 : Shape := ⟨56, 155, 64⟩")
for n, grid in ((8, "oct"), (16, "sixteenth")):
    count = 0
    pattern = r'def sample\d : Piece := ⟨([^\n]+) \[\n(.*?)\n  \], ⟨dy \((-?\d+)\), dy \((-?\d+)\)⟩⟩'
    for header, hops, p, q in re.findall(pattern, data, re.S):
        a, b, _, _ = nums(header)
        for s in range(a*n//4, b*n//4):
            t = s+1
            lo, hi = cut(n,s)[0], cut(n,t)[1]
            print(f"\ndef p{n}_{count} : Piece := ⟨{s}, {t}, {lo}, {hi}, [")
            lines = []
            for h in hops.splitlines():
                raw, mask = h.strip().strip(',').removeprefix('⟨').removesuffix('⟩').split('[', 1)
                hvals = nums(raw)
                assert len(hvals) == 17
                j, k = hvals[5:7]
                hvals[13] = cut(n, n*j-s)[1]
                hvals[14] = cut(n, n*(k+1)-t)[0]
                lines.append('  ⟨' + ', '.join(map(str,hvals)) + ', [' + mask + '⟩')
            print(',\n'.join(lines))
            print(f'  ], ⟨dy ({p}), dy ({q})⟩⟩')
            count += 1
    assert count == n
    r = ','.join(f'p{n}_{i}' for i in range(n))
    print(f'def row{n} : List Piece := [{r}]')
    for i in range(n):
        print(f'theorem p{n}_{i}_ok : check {grid} chart66 p{n}_{i} = true := by decide +kernel')
    print(f'theorem row{n}_ok : rowCheck {grid} chart66 (-102) row{n} = true := by')
    print(f'  have h : layout ({-102*n}) ({-101*n}) row{n} = true := by decide +kernel')
    print(f'  have h0 : (!row{n}.isEmpty) = true := by decide +kernel')
    print(f'  have h1 : row{n}.all (check {grid} chart66) = true := by')
    print(f'    simp [row{n}, '+', '.join(f'p{n}_{i}_ok' for i in range(n))+']')
    print(f"  change (((!row{n}.isEmpty) && layout ({-102*n}) ({-101*n}) row{n}) && row{n}.all (check {grid} chart66)) = true")
    print(f'  simpa only [Bool.and_eq_true] using And.intro (And.intro h0 h) h1')
    print(f'theorem missing{n}_reject : layout ({-102*n}) ({-101*n}) (row{n}.eraseIdx 2) = false := by decide +kernel')
    print(f'''theorem row{n}_transport {{ratio leftShape rightShape : ℝ}}
    (hr : 0 ≤ ratio) (hl : sampleShape.mem leftShape) (hh : sampleShape.mem rightShape)
    {{X Y : Nat → ℝ}} (hX : ∀ i, (sampleTails i).mem (X i))
    (hY : ∀ i, (sampleTails i).mem (Y i)) (p : Piece) (hp : p ∈ row{n}) :
    let eval := evalState0 ratio (modelCoords leftShape X) (modelCoords rightShape Y)
    localBounds (eval 0 0 28) (eval 0 0 29)
      (p.hops.map (fun h => h.interval eval)) p.bounds ratio := by''')
    print(f'  simp only [row{n}, List.mem_cons, List.not_mem_nil, or_false] at hp')
    print('  rcases hp with ' + ' | '.join('rfl' for _ in range(n)))
    for i in range(n):
        j = i // (n // 4)
        print(f'  · exact sampleState0_local sample{j} (by simp [samples]) hr hl hh hX hY')
    print(f'''theorem row{n}_real {{ratio z leftShape rightShape : ℝ}}
    (hr : ratio ∈ Set.Icc ((pitch ^ (-102 : ℤ) : ℚ) : ℝ)
                           ((pitch ^ (-101 : ℤ) : ℚ) : ℝ))
    (hl : sampleShape.mem leftShape) (hh : sampleShape.mem rightShape)
    {{X Y : Nat → ℝ}} (hX : ∀ i, (sampleTails i).mem (X i))
    (hY : ∀ i, (sampleTails i).mem (Y i))
    (x y : Hop → ℝ)
    (hx : ∀ p ∈ row{n}, ∀ h ∈ p.hops, x h ∈ Set.Icc (dy h.xL : ℝ) (dy h.xU : ℝ))
    (hy : ∀ p ∈ row{n}, ∀ h ∈ p.hops, y h ∈ Set.Icc (dy h.yL : ℝ) (dy h.yU : ℝ))
    (hz : let eval := evalState0 ratio (modelCoords leftShape X) (modelCoords rightShape Y)
      z ∈ Set.Icc (eval 0 0 28) (eval 0 0 29)) :
    let eval := evalState0 ratio (modelCoords leftShape X) (modelCoords rightShape Y)
    ∃ p ∈ row{n}, ∃ h ∈ p.hops, ∃ i : ℕ, ∃ hi : i < h.masks.length,
      z ∈ Set.Icc (h.interval eval).1 (h.interval eval).2 ∧
      ratio * (y h / x h) ∈ Set.Icc (((pitch ^ (h.a+i) : ℚ)) : ℝ)
        (((pitch ^ (h.a+i+1) : ℚ)) : ℝ) ∧
      ∀ j : ℕ, h.first ≤ j → j < h.stop → (h.masks.get ⟨i, hi⟩).testBit j = true := by
  have hpow : 0 < ((pitch ^ (-102 : ℤ) : ℚ) : ℝ) := by
    rw [Rat.cast_zpow]
    exact zpow_pos (by norm_num [pitch]) _
  have hr' : ratio ∈ Set.Icc ({grid}.root ^ (({grid}.n : ℤ)*(-102)))
    ({grid}.root ^ (({grid}.n : ℤ)*((-102)+1))) := by
    simpa only [originalEndpoint, show (-102 : ℤ)+1 = -101 by decide] using hr
  simpa only [originalEndpoint] using row_sound {grid} chart66 row{n}_ok hr' hz _ x y
    (row{n}_transport (hpow.le.trans hr.1) hl hh hX hY) hx hy''')
print(r'''theorem bad_mask_reject : check sixteenth chart66
    {p16_0 with hops := p16_0.hops.map fun h => {h with masks := []}} = false :=
  by decide +kernel
theorem cut_inward_reject : check sixteenth chart66 {p16_0 with u := p16_0.u - 1} = false :=
  by decide +kernel
theorem repeated_piece_reject :
    layout (-1632) (-1616) (p16_0 :: row16) = false := by decide +kernel
theorem wrong_geometry_reject :
    check sixteenth chart66 {p16_0 with
      hops := p16_0.hops.map fun h => {h with lg := 56}} = false :=
  by decide +kernel
#print axioms wrong_geometry_reject
#print axioms row8_transport
#print axioms row16_transport
#print axioms row8_real
#print axioms row16_real
#print axioms originalEndpoint
#print axioms row_sound
#print axioms row8_ok
#print axioms row16_ok
#print axioms bad_mask_reject
#print axioms cut_inward_reject
#print axioms repeated_piece_reject
#print axioms sameMultiplier_sound
''')
print('end Berstein.AdaptiveGrid')
