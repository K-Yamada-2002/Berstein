# Sharp noncentral cap of the 220-block, cap-4.2 maximal background

The previously verified maximum upper enclosure is sharpened to the exact attained radical

`B=(97409-1795 sqrt(35))/20676 = 4.197602862707303...`.

An exact maximum is realized by the two outward greedy arms `1322132 + periodic(312132)` and `22132 + periodic(312132)` at a central 3. Their period matrix has discriminant 20160=24²·35. Fractional-linear fixed-point arithmetic in Q(√35) gives the expression above. Every other legal 3 center context is either a reversed equal maximum or strictly below the rational lower enclosure of B; the saved independent verification records 4,901 strict contexts and all exact ties. Digit-1 and digit-2 centers are <4. This is a sharp attained **background** maximum, not an interval/gap claim for the spectra.

Reproduce in a scratch copy of the verified n5 package, placing `sharp_cap_affine.py` from this supplement alongside it:

```sh
python3 sharp_cap_affine.py maximal-5-safe-pilot-4.2.json 35 -1795/20676 97409/20676 | diff -u sharp-cap-n5-420.json -
```

The code checks every legal central context and reconstructs exact periodic arms before any tie is credited. It is an affine-radical variant of the previously independently replayed sharp-cap verifier.
