# Further simplification: only thirteen literal bans

A greedy removal of reversal groups from the 26-ban language retains
only the original eleven Hazel bans and the two new length-eleven
words. The 13-ban background strictly contains R26 itself: the
independent witness periodic word `11111111113211232222222222`
contains `321123`, now permitted. The literal graph with 49,547 states,
144,776 edges and 48,205 digit-3 edges has **the same checked upper
bound** 4.311667730243656... (exact rational in audit13.json).
Every literal state reaches and is reachable from the all-two hub.

The new width chart has 49 states rather than 81 (R11) or 67 (R26).
All 64 concrete guarded roots are independently checked. The bridge
root is now row 35614, atom 24, and the physical band is unchanged:
[4.3118014717929575536570213540295,
4.3118033220207562515908394267516].
Neither this nor atom 23 is a closed recursive cover.

An additional selective extension search of the two length-eleven bans
to length thirteen gains a mere 190 length-14 words out of more than
3.6 million, at cost of 14 extra compact language states and four
instead of two added bans. This is a discovery comparison, not a
claim that the longer language closes more easily. The shorter R13
chart is the more attractive concrete alternative. Other short-ban
replacements and their exact compact cap screens are recorded in
results.json; only the R13 guard has a full independent literal audit.

## Reproduce

From the parent directory, run its replay first. Then run
`sh r13/replay.sh` from the same checkout location. Both generation
and independent audit use only local pinned sources and exact arithmetic.
