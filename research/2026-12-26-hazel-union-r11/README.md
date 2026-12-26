# Length-eleven symmetric envelope of the two short Hazel languages

26 December 2026. New conditional background and entry geometry, **not
interval inclusion**. The short languages A and B from the previous
[mixed-arm proof](../2026-12-26-mixed-short-guards/README.md) are each
restricted differently and have the same cap near 4.311667686668.
Take the union of their actual languages and the languages reflected
in word order. Permit exactly the length-eleven words on those four
shifts, forbidding every minimal absent word.

This produces a reversal-symmetric SFT with 44 bans and 143,210 actual
length-eleven words. Every source is strictly included (explicit
periodic counterexamples certify strictness), but the safe height
upper bound increases only about 4.36e-8 relative to the source cap.
Independent literal de Bruijn replay on 49,118 viable states and
47,507 digit-3 edges gives the rational cap

$$1303121611172689818277341/302231454903657293676544
<4.311667731.$$

All states admit return to the all-2 loop. The independent word-language
check enumerates the actual length-eleven words in each source and
compares the set union to the emitted language, rather than trusting
a quotient or finite approximation of the spectral values.

A chart with width 160, normalized grid 128 and one optional 23
restriction has 81 states (60 ordinary and 21 restrictions).
Using the [sharper all-2 background guard](../2026-12-26-low-union-guards/README.md),
all 62 proposed physical root atoms pass independent exact binding and
noncentral height checks. For example, pair 1122121 / 1211122, row
259994 atoms 63--64, gives the conditional band

[4.3117589695308490804093702609532,
 4.3117611723303318829082932078896],

strictly above its noncentral bound 4.311694246 and below the current
certified connected component. The guard and root do not establish
a closed cover. A rooted search on atom 64 remained unclosed.

## Replay

    set -eo pipefail
    work=$(mktemp -d)
    python3 -BS audit-envelope.py | diff -u envelope-audit.json -
    GUARD_SHARP=1 ROOT_TOP=4.311801590503168318 ROOT_MIN=4.31167 \
      python3 -B prepare.py "$PWD/union.json" "$work/root" 160 128 1 23
    python3 -B audit-root.py "$work/root" > "$work/audit.json"
    python3 - "$work" <<'PY'
    import sys,json
    from pathlib import Path
    w=Path(sys.argv[1])
    r=json.load(open(w/'root/roots.json'));r.pop('source')
    a=json.load(open(w/'audit.json'));a.pop('candidate')
    assert r==json.load(open('roots.json'))
    assert a==json.load(open('root-audit.json'))
    PY

The candidate cap and geometry are verified via exact integer/rational
checks. No numerical registry or figure changes.
