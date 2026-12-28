# Search record

28 December 2026 JST. Base `fc56adec37e9cfc4bdd098616e43efd81accc111`,
pinned original `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` unchanged.
Local Python 3.12.2, one process at a time. Discovery files were
in `work/odd-lock` and `work/bands`.

The [band search](../2026-12-28-bands/experiments.md) had suggested the
period `33132132` near 4.12737. Early cycle estimates had errors as
recorded there. We instead enumerated every phase change in both
directions with 12 prior digits and a 12-digit test for further
continuation. The three surviving phase choices, their extremizers,
and padding are certified in [locked.py](locked.py). The temporary
`python3 -BS work/odd-lock/fit.py` used 2 through 7 copies of
`23133231`, precision $10^{-40}$ and completion to 150 digits with
periodic context 42 at cap 4.1273712970176547 to find the competing
left tail for lengths $8n+7$. For the final proof only the tests
in [runs.py](runs.py) are needed, including the lower cap for $n=1$.

For alternate centered realizations `python3 -BS other.py` and
`other.search(range(1,3001))` in the temporary directory tried
rational translations with $-q/10$ rounded down through $q/2$
rounded down as numerator bounds, using at most 200 digits to
detect a period. Only the original pair was returned. This was
inconclusive because a long preperiod or period could be missed.
`python3 -BS powers.py` tried exponent cutoffs (160,260), (240,384),
(302,480), (400,630), (600,950) with partial trial division below
300. `python3 -BS limits.py` tried (700,1100) and division through
2,000, and `v2.test(700,1100)` through 10,000. The resulting
49 denominators gave only the original pair in the earlier search.

For a direct denominator check `python3 -BS farey.py` tried powers
of ten from $10^3$ through $10^6$ with just ternary cylinders.
It returned 10,685 fractions at the last scale before testing
individual digits. `python3 -BS prune.py` used the height cap 4.12738
for $10^4$ through $10^8$ and finished in the 20 CPU second limit.
Both searches used `Fraction.limit_denominator` at the midpoint.
The final [direct verifier](rational.py) instead proves a Farey
bracket by integer determinants and checks the resulting fractions
by [exact digit rejection](periods.py). It agreed with the earlier
count at $10^8$, including the translation zero.

All four [replay commands](README.md#checks) finished and matched.
Neither a finite denominator bound nor a period bound with arbitrary
preperiod tests all algebraic representations. In particular, the
existence of an alternative representation of $E$ avoiding the 16
matching digits in both directions remains open.
