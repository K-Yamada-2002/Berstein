# November 29 afternoon: mandatory-digit folding and an alternative left seam

These are discovery charts, not interval certificates. The verified main
at start was `ecf294ef83f85b3e87e6bd2cbea2376ed1a0aa48`, with left
extent γ = 4√1302/33. The proof registry, figure and pinned upstream
are unchanged by this draft.

## 4.1: eliminate a degree-one state, not a new ban

In the language excluding `131,132,231`, the sole continuation from
avoidance state `13` is `3`; the resulting state is the empty avoidance
suffix. Thus the suffix-13 tail set is the image of the empty-suffix
tail set by φ₃(x) = 1/(3+x). A legal arm reaching that state is replaced
by the same arm followed by 3, exactly preserving the set of physical
values. Its continuant matrix changes from (a,b;c,d) to (b,a+3b;d,c+3d),
the parity flips and c/d goes to 1/(3+c/d). Closure obligations are in
the reduced graph, not at its eliminated intermediate states. Extension
indices refer to the same nominal catalogue (229 extension columns,
11,327 ordered move pairs); each actual appended word is checked per
state, including on a spine. Endpoints and derivative factors are
recomputed for that actual word. The no-fold control regenerates the
old DAT byte for byte. Independent input replay checks 2,464 transitions
in 16 sides (down from 18); 224 actual extensions used the extra digit.
Deliberately omitting that digit fails validation.

A separate split-ratio variant keeps the folded sides, but replaces each
original bin by two exact dyadic-enclosed rational half-bins. The
midpoint is the arithmetic mean of the two original ratio boundaries.
Relative child-bin offsets depend on the parity of the parent bin. The
independent semantic audit verifies the absolute grid and all four
phase/endpoint offset lists. Closed-family replay, if reached, uses the
absolute grid, with no dependence on the discovery offset optimization.

The same physical root `1212/212` binds the first captured open masks
across [4.09688, 4.10008], with a separate BigInt graft audit. The
folded coarse cell g139/bin16 failed the independent one-step check on
atoms 6,7,20. With exactly the same child mask copied into both halves
and no added atoms, the independent check at each of g139/bin32 and
g139/bin33 recovers atom 20 but still misses 6,7. Consequently the coarse
ratio width contributes to, but does not entirely explain, this loss.
An independently evolved split mask cleared all three at the physical
bin33; it was not a matched-round comparison or fixed-family proof.

The inherited auditor converted an extreme derivative quotient to a
dyadic integer *before* checking whether it could fit on the grid.
Extra digits can make this overflow; it failed closed (no acceptance).
Apply the same necessary grid rejection as a 128-bit cross-product
comparison before quotient rounding, retaining the original rounded
tests afterward. The positive 14-atom narrow-seam regression below
produces identical exact counters with and without this prefilter.

## A mild additional palindrome below γ

Screen length 7–11 subwords in an attained maximizing background of
the #43 grammar, adding each subword and its reversal only. The modest
single addition `131212131` gives a 60-side chart and exact cap
(3605320−13996√10)/814203 ≈ 4.3736767880593455. The marked root
`111321/121331` has that same competing-height upper bound by the
reversed-cut verifier, and independently passes the raw rational
radius-20 test at 4.37367679. The previously accepted #43 table only
supplies a heuristic seed projected by suffix/parity. On that seed
g1352/bin−61/atoms17–30 bind one exact guarded physical interval
[4.37367679, 4.37373]; every selected atom passes the independent
one-step check against that same seed. This does **not** validate
successor closure or prove any new inclusion.

An independent demand experiment starts from those 14 atoms, contracts
each selected child interval while retaining the exact endpoint and
adjacent overlap inequalities, and follows only the resulting atom
dependencies. At 1,800 checked cells the raw witnesses discovered
156,501 rows and the tightened witnesses 72,621; neither queue closed.
The exact next-step check includes all possible child ratio bins. Choice
of a short witness affects search only, never the final full audit.

## Replay

Run `bash setup.sh /path/to/local-output` from this source directory
in a private checkout that also has #43's pinned commit object. Only the
local output directory is populated; no GitHub or upstream write is needed.
From that output directory, the discovery commands are:

```sh
./search-cached upper/candidate.dat upper/extend --resume upper/seed.bin --round-limit 36
./search-cached fold/folded.dat fold/folded-run --resume fold/projected.bin --round-limit 24
./search-phase fine/candidate.dat fine/phase --resume fine/seed.bin --round-limit 16
./search-cached surgical/candidate.dat surgical/palindrome --resume surgical/seed.bin --round-limit 20
```

The `controls/` artifacts show the inspected early masks and scoped
audits. A provisional `.checkpoint.bin` is atomically written after
every round. Count rows, pin the actual bytes, and independently replay
every geometry surviving a claimed closed-family gate before updating
any interval. Do not infer a spectral gap from a failed finite table.
