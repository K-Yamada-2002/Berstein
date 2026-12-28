# Tenfold finer local gap bound and finite form test at the current frontier

28 December 2026 UTC. Main base d5e72329918810d1e5167b3db1b202c044108632, upstream fixed at 3d149dc34f94e67fee0bd2a9a51642a9ba8fd537. Independent narrowed-window extension of the already verified [finite proximity method](../2026-12-28-mesh/proof.md), with the same one-ban language and same 79 entries. The window is concentrated below/around the latest established left frontier rather than rerunning the full conjecture mesh.

Put W=[4.31,4.311783] and B=2·10^14+1. For every t∈W the following is rigorously established:

* dist(t,S)≤1/B, where S is the support of variation of d(t). In particular dist(t,L∩M)≤1/B. Every complementary interval of either spectrum wholly contained in W, and every constant open interval of d contained in W, has width at most 2/B<10^-14. This improves the previous local width bound by a factor ten.
* There exists a z modulo 1 such that for all integral p and 1≤q≤1,430,000,

      |(p-qz)^2−t²q²/4| > 1+1/10000.

  The entire arc of radius 10^-18 about that z remains admissible with slack 1/20000. Thus any exact finite circle cover disproving t∈M must use a denominator greater than 1,430,000. This is a finite-denominator obstruction, not simultaneous validity at all denominators.

No true gap is detected or excluded at arbitrarily small scale; no interval is newly established. All estimates concern the whole real target window, with fixed positive errors. The finite denominator criterion below is equivalent to actual M membership only when every finite cutoff succeeds at each fixed t.

## Proof and exact replay

[Proof](proof.md). The new inputs use tuple (24,4,3,12,28), inverse B, a single window, and the existing exact C++ chain mechanism. All 110 geometry maps, 26 literal continuation edges, 245 exceptional comparisons, and nine legal suffix-to-padding contexts are independently reconstructed by the previously verified audit.py. The projected chain reaches the outward-rounded upper endpoint in 497,413 advances and 47,073,942 visits, with exact recorded arithmetic receipt.

From the repository root:

    p=research/2026-12-28-frontier-fine
    python3 -BS "$p/check.py" --recorded
    python3 -BS "$p/check.py"
    python3 -BS "$p/check.py" --ubsan

The first verifies source pins, regenerates all input data and guard inequalities, validates the recorded exact stdout (including three deliberate receipt mutations rejected). It does not rerun C++ projection. The second independently rebuilds all rows and the projected chain and checks byte identity and exact margins. The third adds undefined-behavior sanitizer and disable-recovery. The original run took 165.60 CPU seconds (304.52 elapsed) on the shared local cloud execution environment, and used no paid computation. The second fresh replay used GCC with UBSAN: 255.595 user seconds, 1.843 system seconds, 272.757 elapsed; exit 0, no sanitizer diagnostic, and byte-identical stdout. Receipt file records the actual raw stdout hash, input hash, counts, and rational form margins.

The C++ projection method is the same verified implementation, not an alternate mathematical proof. Form-margin audit is separate, with no dependence on any later owner's unreviewed rank, form, rational trace or analytical extension.
