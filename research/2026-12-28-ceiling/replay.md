# Provenance and checks

Base `628b5c5d0c4418b30062ada3b8b3c901e99f4b5d`,
upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` unchanged.
This is a mathematical proposal in the continuing draft.
It uses the [all-period exponential estimates](../2026-12-28-periods/README.md)
and [fixed-cap smoothing](../2026-12-28-absolutely/smoothing.md).
The lower derivative claim on the spectrum also uses the
[trial argument](../2026-12-28-absolutely/typical.md).
The method of smoothing the periodic measure of maxima was
proposed in [PR 132](https://github.com/K-Yamada-2002/Berstein/blob/c44a2df4b09d279c50dedd4b72c3fb8ed66b6523/research/2026-12-25-revisable/periodic/README.md).
Here we first replace that measure separately on each short
interval by a single-site law. The error for *two* high sites
uses the longer arc for both free tails, retaining the full
exponent $2d(b)$. This bypasses a variable maximum test in
the smoothing calculation and gives a local total variation
statement. No external PR code was run.

Python 3.12.2, individual CPU cap 30 seconds. All comparisons
passed.

```sh
set -eo pipefail
ulimit -t 30
p=research/2026-12-28-ceiling
l=research/2026-12-28-periods
v=theory/verified
time python3 -BS "$p/check_arms.py" | diff -u "$p/arms.json" -
time python3 -BS "$l/check_cuts.py" | diff -u "$l/cuts.json" -
time python3 -BS "$v/check-binary-pressure.py" | diff -u "$v/binary-pressure.json" -
```

The [finite test](check_arms.py) enumerates interior words
over digits 1 through 4 of lengths 0 through 5 for the two
high sites, and all splits of words of lengths 0 through 4
for the marked trace formula. It checks 10,920 cross maps
including adjacent sites and 25,488 marked trace identities
by integer arithmetic, with [results here](arms.json).
These are sanity checks on identities proved for all lengths.
The indicator over infinitely many sites and all limiting
arguments are analytical.

The next local question is to apply (10) in a shrinking band
around 4.1 with a common upper ceiling. In (1) the error there
is smaller by a power than the known variation, because the
exact 4.1 fiber has positive dimension. For Berstein one
would still need to prevent the disappearance of **all**
mass near a ceiling elsewhere in the target, even on much
shorter intervals.
