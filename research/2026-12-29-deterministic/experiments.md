# Recurrent arm reversal

29 December 2026 UTC. Base `b81ea4e5bbd1d508c31f27fd25ebbfbeeea6775b`
with the same upstream `3d149dc34f94e67fee0bd2a9a51642a9ba8fd537`.
The earlier paper arguments used here are linked from
[the previous graph upper bound](../2026-12-29-graphs/windows.md)
and [the state lower bound](../2026-12-29-loss/states.md).
All measurements are local user + system CPU seconds / limit.

Tested the reversal of stream 1 on
`orders.data(q)[0]`, both levels, 2.40+.06/13.
The trial used the nonempty-set comparisons of `reversal.compare`
with an upper limit of 16,384 paired sets. All 610 and 3,294
sets respectively agreed in all three transitions. The greatest
first access lengths were 13 and 21.

```sh
d=research/2026-12-29-deterministic
out=work/deterministic
mkdir -p "$out"
python3 -BS "$d/reversal.py" > "$out/reversal.json"
```

5.69+.19/24. Also compare the uncontracted graph and its reverse,
yielding 988 and 6,237 paired sets. At the two prescribed entrance
vertices, checked all possible access parities and three distinct
loops each emitting 15 digits. The maximal lengths to reach every
vertex and parity, in paired graph edges, are 61 and 59.
The file contains digests of the transition tables in the product
of the two subset machines. Removed an unused import and unused
choice of direction for the initial loop search.

At `c5691217c4771cea9d7bab6c6eb8c57a84a765fd`, generated
[reversal.json](reversal.json) by the final script and compared
byte for byte with the first full output, 4.60+.04/26.
The tests use stream 1 on both graphs. All comparisons passed.
They check the structural inputs for the two-position argument.
The asymptotic proof and its uniform constants are mathematical
arguments outside this computation. The resulting dimension
bounds still leave the local interval problem open.

One more check on the three loop words of each level, .02+.02/4.
For each word $w$ and $w^*$ form $F_w(J)$ by starting at
$[1/4,4/5]$ and replacing $[a,b]$ by
$[1/(d+b),1/(d+a)]$ for the digits from the end. Sort the
three rational intervals by left endpoint. All four pairs of
adjacent gaps (two levels and two orders) are greater than
$10^{-12}$. The middle words in reversed-cylinder order, listed
in the original direction, are `112113222111222` at 4.1 and
`111112321322211` at 4.3.
