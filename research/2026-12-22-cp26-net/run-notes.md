# Further search diagnostics (not certificates)
- CP26's marked root gaps are real for that root, but other root
  pairs realize spectral points within every one of the 78 tested
  inner gaps. This supports branch switching, not just deeper search.
- The candidate transports for CP26 and Wave did not close at the
  tested starting bands (even all-orders depth 10). A finite layer
  without holes is not a closed table.
- Exact outer-only macro return for Short13 state 22, height grid 96,
  width grid 24, scale 1.5, emptied at depths 8,10,12: surviving
  atoms 1386/1393/1398 -> 173 -> 7 -> 0. Two-state variants
  {22,0} and {22,26} also emptied at depth 12. These are limitations
  of the restricted return schemes only, never spectral gaps.
- A lower-height chain with only 131 forbidden reached 4.216371–4.242642.
  Alternate guarded roots and CP28 repaired 219 complement windows;
  the last 15 were all repaired by adding just 11111 or 1113111 to CP26.
  Clean independent replay verifies the entire lower mesh to 1e-8.
- CP30 covers [4.19,4.216371] to 1e-8 and [4.199,4.201] to 1e-9.
  Below 4.19 the same 11/11 root did not give a full 1e-8 net.
  A preliminary comparison inadvertently used only the first 60 printed
  complement windows; after lifting the print limit, 216 common windows
  remain in the four finite outer complements (CP30/31/33/34).
  The residuals were then repaired by switching to CP34 root 22/133,
  whose finite complement is disjoint from CP31 root 11/11 throughout
  this target. This extends the full mesh down to 4.1699999. No spectral
  gap or interval inclusion is asserted.
- Narrow dependency closed-subtable extraction was independently
  checked for Bud and Hazel (see sibling batched-closure directory).
