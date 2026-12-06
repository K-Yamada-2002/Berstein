# Left accumulation at the #52 bound

The exact certified left reach
`gamma = 1345911311/615483554 - sqrt(10)/446326 + 6 sqrt(252590)/1379`
is a left accumulation point of **both** ternary spectra, using the same
sequence of periodic values. No open gap can end at gamma immediately
from below. This does **not** show any interval to its left, rule out
gaps accumulating there, or move the certified connected reach.

## All lengths, not extrapolation from a point net

Use the chronological background language of #52 with its eight forbidden
words. Let `T = 5466845879195051613/1250000000000000000`, the exact
rational used in its radius-18 finite cover. Both `cyclic_gamma.py` and
`cyclic-gamma-independent.mjs` independently exhaust the relevant
37-letter windows. The unrestricted tail enclosure is [1/4,4/5].
Digits 1 and 2 need no such window (local height at most 18/5). For
a 3, any height greater than T must be centered in one of these two
chronological windows:

```
3231323111312121213111312121212131113
2231323111312121213111312121212131113
```

In the first window the unique maximizing continuations, in outward
coordinates, are
`121212131113231323 (1323)^infty` and
`111312121212131113 (12121212131113)^infty`. The two sides use the
reversed and forward forbidden lists, respectively. Greedy minima and
maxima alternate because the branch maps reverse order; a strict
first difference gives strict inequality. The independent script
reconstructs the maximizing rays and the second window's strictly
smaller maximum. The full radical identity for the larger height is
checked exactly by `exact-gamma.py`.

For any n >= 12, m >= 5, put
`A_n = 121212131113231323 (1323)^n` and
`B_m = 111312121212131113 (12121212131113)^m`.
Repeat the cyclic word

```
(2)^50 reverse(A_n) 3 B_m .
```

Here the terminal point denotes the end of the word, not another digit.
No additional pad digit is necessary at these phases. Check the single
base cycle (n,m)=(12,5). Each of its two repeat runs is longer than
37, as is the separator. Every window touching a boundary therefore
sees at most one boundary between a run and a fixed segment, or
lies in the fixed central part including its boundaries exactly as
before. Extending a run by a whole number of periods leaves all
such windows, including their phases, unchanged; the newly inserted
interior windows are pure-period windows. Accordingly this single
finite scan plus the two rotational scans proves legality and uniqueness
of the first exceptional window at the chosen center for **all** n,m,
not just for the sampled lengths. In more detail, a window cannot
see the two ends of either repeat run, so the windows not wholly
contained in a repeated run correspond to the same windows near
the same fixed words in the base cycle, with the same multiplicities.

The center's finite-prefix **lower** bound with the base prefixes
A_12 and B_5 is strictly above T with any ternary continuation.
It is therefore the actual maximum of the periodic word. It is
strictly below gamma: exact attainment in the first exceptional
window requires the two maximizing rays, neither of which contains
`22`, whereas both tails of the periodic word meet the all-2 separator.
As n,m go to infinity, the two center tails agree on arbitrarily long
prefixes with those exact maximizing rays. Cylinder contraction shows
the marked values converge to gamma from below. For a periodic
bi-infinite sequence the Markov supremum and the one-sided Perron
limsup are both the maximum over one period. Thus these are true
values of L and M, not just large local values. For example, lengths
205 and 385 give distances about 5.29e-51 and 1.31e-82 below gamma,
respectively. The decimal displays of these distances are not used
in the argument.

## Exact finite mesh at less extreme distances

A separate branch using the old R7 bans plus `21311131212` on the
two outward arms of `11133/12132` has its previously tested all-position
bound below 4.373438365 and legal padding. Its `(2)^infty` completions
thus give true marked Markov values in the two mesh windows, and
the separated-block construction gives L as well. The small neighborhood
[4.3734767029,T] was split into 8,192 bins, each with a checked point.
A second window [4.37347668,4.3734767029] has 32,768 filled bins.
Independent integer checks give respective upper bounds
1.112e-13 and 1.391e-12 on a possible gap entirely in either window.
They do not certify interval inclusion; the analytic family above,
not the mesh, proves the endpoint is accumulated from below.

## Reproduce

From a checkout of this private work branch, run these commands in
this directory. The source is the **released** #52 input, not a
search snapshot. Python's finite cylinder bounds and the independent
Node check use different subdivision/order and arithmetic.

```sh
S=fixture
python3 cyclic_gamma.py "$S" > cyclic-gamma.tmp.json
node cyclic-gamma-independent.mjs cyclic-gamma.tmp.json "$S/sharp25.json"
python3 exact-gamma.py cyclic-gamma.tmp.json
python3 stratified.py 4.3734767029 4.3734767033560412904 8192 grid1.txt > grid1.json
node check-stratified.mjs grid1.json grid1.txt
python3 stratified.py 4.37347668 4.3734767029 32768 grid2.txt > grid2.json
node check-stratified.mjs grid2.json grid2.txt
```

The guarded root for the mesh uses the rational bound
4.373438365, not the algebraic sharp bound of that different language.
No new global successor table was needed or used for the periodic claim.

The two vendored #52 inputs came byte-for-byte from main commit
`14bacf5f70efe248460ce7632bf3987119d94bb2`, whose original directory
is `research/2026-12-06-r7-outward-sharp/`. The equivalent guard and
seam commands for the mesh branch are:

```sh
B=1313,3131,21312,311131213,312131113,131212131,3121213,21311131212
python3 fixture/outward-guard.py 874687673/200000000 24 11133/12132 "$B"
node fixture/outward-guard.mjs 874687673/200000000 24 11133/12132 "$B"
python3 fixture/outward_seams.py "$B" 24 > seams.tmp.json
node fixture/independent_outward_seams.mjs seams.tmp.json
```
