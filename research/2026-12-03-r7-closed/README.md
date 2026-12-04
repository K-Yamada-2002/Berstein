# A seven-digit blocker and a different root

The exact rational interval **[4.373476835167, 4.37363719]** lies in
$L_3 \cap M_3$. Its upper end strictly overlaps the
[W13 certificate](../2026-12-03-w13-closed/README.md) above
4.373637185009. This is a lower reach for the verified interval
containing 4.52, not a determination of the component's left endpoint.

Keep the six November 29 bans and their normalized chart coordinates.
Replace the extra 13-digit ban in W13 by the palindrome `3121213`,
splitting the original 60 single-tail states into 62. The two languages
are not asserted to be comparable. An independently audited fixed
bitmap is regenerated and checked by the replay command below,
using the same exact closure verifier as W13.

The marked digit is 3 with outward prefixes `11133 / 12132`. One
exact physical entry places the entire interval in consecutive
adopted atoms. The continued-fraction cylinders converge along
successor paths since at least one side grows at each step and the
anchor derivative ratio stays bounded away from zero and infinity.
The [finite noncentral guard](../2026-12-04-finite-guard/README.md)
uses radius 20, with the same fixed prefixes. At every position
other than the mark it gives the uniform upper bound
**4.373476835167**. Beyond the inspected finite window the tail is
enclosed with no avoidance assumption, including when it can later
cross the mark. A separate directed-integer replay checks that bound.
Thirteen is not a
padding requirement in this altered language: the new audit uses
nine consecutive 2s and independently checks all 841 ordered pairs
of endpoint suffixes with the appropriate pads.

As for W13, the resulting infinite word has the marked height as
the Markov maximum. Join successively longer centered blocks with
the checked pads, giving the same value as a Lagrange limsup.
The proof is computer-assisted, not a Lean theorem. A fixed-root
height-image exclusion for a different pair of prefixes is not a
gap in either full spectrum.

Run:

```sh
bash research/2026-12-03-r7-closed/verify.sh
```

`--local-only` skips the full successor closure; see the full replay
and [verification record](verification.json) for the pinned scope.
