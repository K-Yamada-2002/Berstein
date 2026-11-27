# A tighter relative gap bound on a wider collar of 4.1

**Theorem.** Let $J$ be an open interval on either side of $q=4.1$,
lying entirely within distance $0.0022889$ of $q$. If $d$ is the
distance of its nearer endpoint from $q$ and $|J|>d/10000$,
then $J\cap L_3\cap M_3\ne\varnothing$.
This is neither interval inclusion nor a proof of a gap.

[The earlier theorem](../2026-11-26-4p1-relative-gap/README.md)
used radius $0.00000999$ and relative bound $1/1000$.
The radius is now about 229 times larger and the relative
bound is ten times smaller.

## A wider guarded tail language

Each outward arm starts with two binary digits. Within the arms,
forbid only `131,2132,3132,2312,2313`. This allows some occurrences
of `132` and `231`, unlike the previous grammar. An unmarked 3 has
its radius-two window completely in one arm. The maximum of the
allowed radius-two upper bounds, using the invariant ternary tail
range $[5/19,19/24]$, is $139957/34155<4.097702$. Centers at 1
and 2 are lower. The exact checker verifies a uniform ceiling
of $4.097702$, below every selected marked height.

Every recorded word is followed by an all-2 tail and includes
any padding needed for that tail to be legal. To realize the same
value in $L_3$, concatenate increasingly long copies with all-2
separators. Unmarked centers remain below the uniform guard and
the marked heights converge to the Markov value.

## Three exact meshes

Write $X,Y$ for the two tail values and put $Z=11/10-Y$.
Inserting `12221` after `12` on the left and `22112` after `21`
on the right sends $(X,Z)$ to $(F(X),F(Z))$, where
$F(x)=(73x-27)/(100x-37)$. The replay checks the matrix identities
and legality of zero, one and two insertions. This suffices for
all insertions: a forbidden word has length at most four and
hence cannot cross two seams of an inserted length-five block.

For $\alpha=(11+\sqrt{13})/20$, $\beta=(11-\sqrt{13})/20$ and
$h(x)=(x-\alpha)/(x-\beta)$, let $D=(\alpha-\beta)(h(X)-h(Z))$.
The signed distance to $q$ after $n$ insertions is
$$
\frac{\lambda^n D}{(1-\lambda^n h(X))(1-\lambda^n h(Z))},
\qquad \lambda=-1/(100\alpha-37)^2.
$$
The exact checks give $0.000770<|\lambda|<0.000771$ and
$|h(X)|,|h(Z)|<1/8$.

- **Zero insertions**: 725,574 witnesses ordered by actual
  distance $|X-Z|$ on each side, reaching beyond $0.0022889$.
- **One insertion**: 415,104 witnesses ordered by the actual
  distance *after* inserting the two blocks. A separate check
  here avoids using the first-return denominator distortion
  as a uniform error term.
- **At least two insertions**: 415,110 base witnesses ordered
  by $|D|$. Each denominator factor differs from 1 by less
  than $7.5\times10^{-8}$ for every $n\ge2$. Both base signs
  occur, so transported sheets cover both sides at each $n$.

The raw ratios of consecutive distances are at most
1.000086535025, 1.000088277470 and 1.000089388798, respectively.
After the third mesh's small distortion the bound is still
strictly below $1+10^{-4}$. Point order after transport need
not be preserved: the union of closed segments between
consecutive transported points still connects the first and
last ones, and each segment satisfies the ratio bound in
either order. The end-to-end spans overlap from zero to one
insertion, from one to two, and uniformly from $n$ to $n+1$
thereafter. The overlaps and ratio bounds are all checked
outward by integer arithmetic. Thus for $d>0$ a point strictly
beyond $d$ occurs at distance at most $(1+10^{-4})d$.
For $d=0$ there are witnesses accumulating at $q$ from both
sides.

## Reproduce

Run `bash replay.sh` (tested with Node 24.22.3). Floating-point
discovery regenerates three deterministic word tables, then
checks their exact bytes against `SHA256SUMS`. Discovery may miss
sample targets: the proof checks *all* consecutive witnesses
that actually remain. Two independent continued-fraction
evaluations (matrix and reciprocal folds) use exact integer
arithmetic and outward bounds at scale $10^{34}$ to check the
words, guard, ratios and overlap. Nothing assumes the discovery
heuristic is complete. The result and counts are in
`verification.jsonl`. No closed successor cover is asserted.
