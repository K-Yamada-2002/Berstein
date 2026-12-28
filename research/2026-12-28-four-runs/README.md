# The exact cost of any maximal run of 4s

28 December 2026 JST. Base `6dc46723426f6e1ffbf1ccd8a67f762ed59530e1`.
The pinned source `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537` is unchanged.

For a bilateral positive integer word use
$h_i=a_i+[0;a_{i-1},\ldots]+[0;a_{i+1},\ldots]$ and $H=\sup_i h_i$.
Fix $n\ge1$. A *run* means a maximal string of consecutive 4s,
with **both neighbors different from 4** in the finite case.
Let $\mu_n$ be the minimum of $H$ over words having a run of
length $n$ somewhere. It is also the least Lagrange value of a
one-sided word having infinitely many such runs. At the bilateral
minimum the word is unique up to shift.

Write $F_d(x)=1/(d+x)$ with matrix $\left(\begin{smallmatrix}0&1\\1&d\end{smallmatrix}\right)$
and extend this notation multiplicatively to words. Let $f=F_4$,
$\tau=\sqrt5-2$ and $d_0=1,d_1=4,d_{n+2}=4d_{n+1}+d_n$.

* For $n=2k+1$, the answer is
  $$\mu_n=\sqrt{(9/2)^2+4/d_n^2}.$$
  Repeat `4` $n$ times followed by $313(1213)^k13$ periodically.
* For $n=2k$ put $x=[0;313,(1213)^k,31,A,\overline Q]$,
  with digit strings as below. Then
  $$\mu_n=4+x+f^{n-1}(x).$$
  The two arms outward from the run are both $x$.
* A half-infinite run with a transition has minimum **4.5**.
  Its unique extremal exterior is $[0;313,\overline{1213}]$.
  The all-4 word is separate, of height $\sqrt{20}$.

| $k$ | $A$ | $Q$ | $\mu_{2k}$, truncated, for the first $k$ of the row |
|---:|---|---|---:|
| 1 | empty | `1313122313121112331312121121` | 4.498461954488373330162667 |
| 2 | `131312113132` | `13131223131211` | 4.499995222599003471796065 |
| 3 | empty | `13131211313313121331` | 4.499999985163199974113253 |
| $\ge4$ | empty | `13131211313443131213121331` | 4.499999999953922536803008 |

The even values increase strictly to $9/2$ and the odd values
decrease strictly to $9/2$. In particular $H\le4.5$ allows
arbitrarily long even runs and no finite odd run, whereas a
fixed cap below 4.5 bounds the lengths in every mixed word.
At $4.52$ the run of length one is still forbidden. These are
constraints on witnesses. They do not open gaps in the spectra.
The first row recovers the
[earlier threshold for genuinely mixed 4s](../2026-11-26-first-mixed-four/README.md)
by a different argument, rotating its period by seven digits.

* [Local identity, odd runs and the limiting run](identity.md)
* [Even runs, exclusion of alternatives, all sites and splicing](even.md)

## Replay and scope

```sh
set -eo pipefail
d=research/2026-12-28-four-runs
python3 -BS "$d/runs.py" | diff -u "$d/runs.json" -
```

Python 3.12.2. The [integer and rational replay](runs.py)
passed. It checks the numerical bounds in the proofs, including
191 first deviations, 32 additional nodes and 824 positions for
attainment and exit. The formulas for all lengths and the limiting
arguments are analytical.

For discovery, a floating search (`work/pressure/seek.py`,
`go(1, False, t, past, 4, 360, 10, T=(.2,5/6), cut=False)`)
began just after the forced `31`, with the reversed preceding
digits through the run and the same tail hull. It tried
$t=4.5-.0277\tau^{2(n-1)}$ then updated twice to the estimated
endpoint height. Shorter probes of length 130 included $k=1$
through 7. We took the eventually periodic guesses for $k=1$
through 4 from the longer run. Only the exact checks prove
optimality. An exploratory propagation of upper bounds for the
remaining tail on deviations used up to 36 preceding letters
and 12 further digits. The proof only uses separate window
bounds with up to 20 and 4 digits respectively.

The next question here is to determine how closely successive
prescribed runs may be spaced near their thresholds. The
unrestricted inclusion down to 4.1 is still open.
