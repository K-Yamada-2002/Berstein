# Literal golden-tail annulus at tenfold finer resolution

Pinned main after #97: ec5021cbbd0fdc652fffdc35e21f962a8f7d67ea.
This refines the single-branch calculation of [#96](README.md), not the
interval frontier. The upstream pin is unchanged.

The literal \(q\) lies in \([1.1458655349676919,1.1458655349676920]\).
With \(H,K,\alpha=g^2\) as in the original proof, both closed bands
\(0.00229\le|h|\le0.006\) lie within \(2\cdot10^{-8}\) of \(H(K)+qH(K)\).
Two directed covers have 108,644 attained witnesses each. The separate
integer verifier sorts and checks the union of guaranteed intervals;
it does not call the finder. It also encloses \(q\) from the full
literal denominator matrices at \(g\).

The branch-relative limsup in the tangent identity is below
\(8.74\cdot10^{-6}\) for this literal pair, ten times smaller than the
old bound. A bound \(8.93\cdot10^{-6}\) holds over the old wider
\(q\)-range: \(|H(y)|\le0.415\) and perturbing \(q\) over that range
moves each attained point by less than \(4.3\cdot10^{-10}\).

## Transport to absolute height

Let \(p=4.3435429833261154297533771948744\ldots\) be the marked height
with the two infinite runs of ones. Let \(D\) be the physical left
derivative magnitude at the golden tail. For \(0<|z-p|\le3.13\cdot10^{-26}\),
choose \(z-p=-D(-\alpha)^nh\) with \(n\ge15\) and
\(0.006\alpha\le|h|\le0.006\). The rescaled annuli cover both signs, and
the verified inequality \(3.13\cdot10^{-26}<0.006D\alpha^{15}\)
ensures the minimum scale index. Prefix both tails of a tangent
witness with \(1^n\). The pointwise linearization remainder from #96
is at most \(0.004\alpha^n\) in rescaled units. Thus

$$
\operatorname{dist}(z,L_3\cap M_3)
\le |z-p|\frac{2\cdot10^{-8}+0.004\alpha^n}{0.00229}
<10^{-5}|z-p|.
$$

The witnesses all lie in the branch, where the existing guard applies.
This is a relative-density bound, not absence of all gaps or interval
inclusion.

## Replay

Python 3.10+, assertions enabled. Run from the repository root.

    set -eo pipefail
    d=research/2026-12-17-inner-slices
    tmp=$(mktemp -d)
    python3 -B "$d/literal_annulus.py" "$tmp/witness.tsv" > "$tmp/result.ndjson"
    python3 - "$tmp/result.ndjson" "$d/literal-annulus.json" <<'PY'
    import json, sys
    from pathlib import Path
    assert [json.loads(x) for x in Path(sys.argv[1]).read_text().splitlines()] == json.loads(Path(sys.argv[2]).read_text())
    PY
    python3 -B "$d/verify_literal_annulus.py" "$tmp/witness.tsv" "$d/literal-annulus.json"

The finder took 162.744 s elapsed / 162.258 s user CPU. The independent
integer replay took 55.097 s elapsed / 54.652 s user CPU. Witnesses
are generated on demand, not committed. Inclusion of the zero-error
tangent annulus remains open.

## Finite entry cases for the zero-error test

In the tangent model, a pair attaining one of these bands has an
initial 1 on each side, and the earlier first departure is after at
most six ones. With no initial 1 on one side, an equal sign cannot
cancel it; an opposite sign first appears at least one scale later.
The residual magnitude is at least
`0.191 - 1.15 × 0.382 × 0.415 > 0.006`, even for the lighter arm.
If both arms start with seven ones, the full magnitude is at most
`2.15 × 0.415 × 0.382^7 < 0.00229`. This reduces the entry cases to
six possible common initial lengths before a departure. The earlier
non-1 term dominates any opposite sign, so the positive band only
needs odd lengths 1, 3, 5 and the negative band even lengths 2, 4, 6.
This reduction does not assume that either suffix is uniquely determined. Reduce
the root rectangles by the first non-1 digit on each side before
descending into the overlapping cylinders.

The finer certificate itself uses only six concrete entry rectangles.
The negative band uses the ordered next-digit pairs (2,1) and (1,2)
after four common ones (90,950 and 17,694 witnesses). The positive
band uses (2,1) after three common ones (75,380), and (1,2), (1,3),
(2,2) after five (26,964, 3,969 and 2,331). These counts describe a
sufficient finite-error cover, not necessary choices for an exact proof.
