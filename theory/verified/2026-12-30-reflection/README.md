# Long low-parity blocks and restrictions on rational left endpoints

Independent review of owner PR #152 at fixed revision
[442cd4f374b579f0eb48222303e4796027df8729](https://github.com/K-Yamada-2002/Berstein/tree/442cd4f374b579f0eb48222303e4796027df8729/research/2026-12-30-reflection),
including the earlier 334-period moving-ceiling table from the same
fixed source and the already independently verified [departure theorem](../2026-12-29-departures/README.md).
Let J=[4.1,4.52], epsilon=10^-4, and S be the support of variation
of the one-arm sublevel dimension d(t).

On J the following are equivalent:

* t belongs to S.
* There exists an irrational with Lagrange constant t and natural
  density of digit 2 equal to 1.
* There exists an irrational with Lagrange constant t with
  arbitrarily long blocks on which one fixed parity of the block
  has all its heights <=t-epsilon. The choice of parity can depend
  on the block.

For compact K in J without S, there are uniform N and eta>0 so
that every expansion of Lagrange constant t in K has, in every
sufficiently remote length-N block, a height >t-epsilon+eta on
each parity. The same holds in at least one direction for any
bilateral word of maximum t. "Sufficiently remote" may depend on
the individual word. No estimate uniform up to S is claimed.
Consequently Berstein is equivalent to producing such expansions
on a dense subset of the target; the proof is not their construction.

For a left endpoint a of a genuine gap (a,b) of L or M, with
4.1<=a<b<=4.312, consider respective centered witnesses (in L
only bilateral limits at peaks of genuine Lagrange generators).
If the central parity's limsup on one end is <=b-epsilon then
that terminal cycle belongs to the 334-table. For L this also
forces a in S. If the central parity is low on **both** ends and
a is rational, both outward cycles have the same color-preserving
period in the following six necessary windows for b:

|period|lower b|upper b|
|---|---:|---:|
|2231223123|4.120130795959|4.120131621326|
|12233132|4.136294505005|4.136310043496|
|122132333132|4.137790982397|4.138359722210|
|13313231|4.205010043772|4.205059921848|
|21323133|4.207852585439|4.208015900764|
|11311231|4.229508876320|4.229509640051|

No assertion of an actual gap or that these six possibilities
are exhaustive absent the low-tail hypothesis. These are b windows. By the separately verified
[full target mesh](../../../research/2026-12-28-codex-audit/mesh.md),
any gap within J has width strictly less than 10^-13, since
every point of J has distance at most 1/(2*10^13+1) from L3 intersect M3.
Thus for each row the left endpoint satisfies lower b minus 10^-13 < a < upper b. This conclusion applies to either L or M.

The [proof](proof.md) reviews the finite reduction, exact cuts,
infinite compactness, and reflection/norm arguments. General
left-endpoint reflection signs are also verified for nonperiodic
centered witnesses. The source is archived locally with imports
flattened and no changed arithmetic. replay.sh checks the entire
334-period table from scratch, displays its counts, compares all
cut and rational-window receipts byte for byte, and rechecks all
8,704 strict inequalities by distinct radical arithmetic. The full
Linux Python run took 112.765 user + 1.170 system seconds for
the table regeneration; all three further checks completed in
under 1 second total CPU, with exact agreement. See replay.log. Example
signs are illustrative, not a premise. This is neither a Lean
proof nor a new interval inclusion.

[Follow-on exact finite search](refinement.md) checks all remaining
norm discriminants and deeper outgoing/inward mismatch candidates.
No further window reduction resulted.
