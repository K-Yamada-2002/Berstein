# B7 wave 15: exact demand and independent thin recorded-proof replay

2 January 2027, evening checkpoint. Exploratory draft #201, no new
spectral interval or Lean claim. The frozen wave14 candidate and its
physical 4,796-entry donor atoms are unchanged from the completed
afternoon checkpoint.

## Exact demand

The new winner-bitset memo, unlike the earlier per-atom memo, stores
disjoint first-valid record masks per row. Validity is computed against
the fixed full candidate and hence independent of the changing demanded
worklist. Every live atom is assigned only its first intact recorded
choice in exactly the existing bank ordering. The 200 synthetic
controls match the original program byte for byte. On the complete
previous wave14 actual input, the new program also produces byte-identical
wanted and repair files (239,170,248 and 1,701,816 atoms respectively);
7,178,471 record queries versus 9,939,077 before. Under concurrent load
the new actual control took 11m19s; no elapsed-time speedup is asserted.

On the final wave14 mask, wave15 terminates with **238,173,208 demanded
atoms in 2,069,511 rows and 1,320,571 repair atoms in 312,107 rows**.
The independent complete one-pass bitset audit verifies all 4,796 root
incidences and the partition into 236,852,637 supported atoms and
1,320,571 repairs, zero invalid, over 8,331,412 records and 560,899,400
spans. Repair count is 22.4% lower than in wave14; this compares
successive frozen masks and banks, not a controlled causal attribution.

Raw exact demand archive B7-2027-01-02-wave15-demand.tar.zst
SHA256 89a8c1b3c2251e243d77d875e49fc480030f39b873172c52b24546f0313433b7,
all archived member hashes rechecked. Included source replay script
regenerates the two exact files:
- wanted SHA256 69b1b1586c0509df2467802cdf116eb6f1c92f93fe1a8e0fa0638daddda542f7
- targets SHA256 ac55428e249858085a45ca2a5581d616407e9aa19209b38a2356afd0a4b38111

The compacted bank experiment also passes all 200 synthetic controls,
and exact support preprocessing yields 245,800,417 packed spans from
555,684,687 historical spans (1,966,403,336 bytes). Its actual traversal
was stopped without a terminal result, so no claim of a complete real
match or elapsed-time improvement. A RAM variant is compiled but
not yet tested on the full actual input.

## Exact thin replay of captured dependencies, not only the full candidate

For an accepted parent atom z, collect *only* those captured donor
spans whose parent interval contains z. Check every span lies in the
frozen predecessor, construct a sparse per-atom donor table from their
union, and replay the independent geometric verifier on z with no
fallback to the full candidate. This is a stronger audit of each
recorded proof's real dependency set. The proof is the same independent
exact geometric checker with an explicit sparse donor lookup: replacing
the donor table by a subset cannot enable new invalid geometric exits.
Every selected donor is checked on the original shape/range chart.

All **1,588,091** wave14 retained tested atoms have now passed this exact
recorded-donor replay. The base checker accepts 1,587,432 in 47.37s
geometry time, 659 deferred; all 659 belong to the specialized
737 history/fine-partition rescues, and all 659 then pass the independently
checked specialized thin verifier in 88.35s. Exact identity sets are
disjoint and equal the original accepted target partition. This verifies
local geometry of the exact dependency records; it is still not global
closure of the table.

## Clip stale history, then prove again

A target atom may have an old record invalidated by a few removed
donors. Rather than recomputing all moves from scratch, gather the
surviving donor spans of all old records associated with that atom.
This is only a *proposed* thin donor set. No incomplete old proof
receives credit. Re-run both exact geometry implementations on that
set, using the same frozen predecessor. A new variant lets each
historically associated donor row supply all its remaining live bands,
then captures only the donors actually used by the new successful proof;
independent replay of those narrower captures is mandatory.

On 4,096 deterministic random wave14 repair rows (18,242 atoms), exact
clip-only proposals associate 13,010 atoms; both independent arithmetic
implementations freshly prove 10,059 (55.1% of all targets). Expanding to
all surviving bands of the same donor rows increases the verified count
to 10,688 with 62,764 exact captured spans, no independent thin
replay failures. This is a matched pilot on the old actual frozen
wave14 repair targets, not a closed table. Actual wave15 continuation
is ongoing and no prospective acceptance is credited here.

The raw thin replay identity/receipt archive
B7-2027-01-02-thin-replay.tar.zst SHA256
3338af6a1f2cc467303b2ce03a7fe75eda4406168503645f992017c9c1d96797
contains exact accepted/failed/rescue IDs and pilot capture subsets.
All archive file hashes were checked after extraction. Source and
concise receipts are in jan2-night-source-phase1.tar.zst SHA256
213f1f85b739b1705fb4e3a57d022eaa00876a57a8772b84c79c51aefa9f480e.
Extract into a scratch workspace and check its MANIFEST.sha256.
No raw whole historical bank is included; restore the exact preceding
checkpoint as documented. The included covariant-tail grid note
is an exploratory local algebraic identity and negative floating
pilot, not a proof of closure or exact finite obstruction.
