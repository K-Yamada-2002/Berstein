# The interval from √20 to α uses only 1, 2, and 3

Let L₃ and M₃ be the two spectra with all partial quotients in {1,2,3}. We have **[√20, α] ⊂ L₃ ∩ M₃**, with the same exact α as in the [right endpoint certificate](../2026-11-23-right-of-452/README.md). This does not extend the previously proved full-spectrum interval or settle the conjecture near 4.1. The adjacent gap in the full Markov spectrum also excludes these restricted spectra, so α is the exact right endpoint of the restricted component containing 4.52.

## The missing ternary bridge

The existing proof only needed a pair of adjacent 4s to span [4.51050429,4.51050436]. The new bridge starts at the previously audited root 1212 / 3 / 1311, with both words read outward. Each of 19 seed row instances appends a suffix starting with 33 and of length at least three to each fixed arm. Insert (33)^n between the fixed arm and its suffix, for any n≥0. The forbidden words are 31313, 13131, 31213; none contains 33. Length parity, the proper forbidden-prefix suffix and the last two digits are unchanged. Each row's reversed continuant shape belongs to its last-two-digit enclosure: after reversing those digits there are at least two fixed digits, whose finite continued fraction lies in [1/4,4/5] by invariance of that interval. The same [length-four table](../2026-11-22-length4/README.md) supplies the adopted row whenever the physical derivative ratio is in its certified bin. The ordinary descendant-cover argument then realizes every point in the row band.

For an outward word w, denote its continued-fraction map by F_w. The map of 33 is H(x)=(x+3)/(3x+10). Write p=(-3+√13)/2, q=(-3−√13)/2, λ=(11+3√13)/2, ρ=λ^(-2), and t=ρ^n. The fixed height is β=3+F_1212(p)+F_1311(p)=(9812−53√13)/2133. To compare one arm A followed by (33)^n and a seed suffix S, let u be the raw extremal tail selected by context and parity, x=F_S(u), k=(x−p)/(x−q), and let (c,d) be the bottom row of the continuant matrix for A and (c_S,d_S) that for S. Put D₀=cp+d and z=k(c(p−q)/D₀−1). The map H multiplies the cross ratio (x−p)/(x−q) by ρ, so
- (F_A(H^n(x))−F_A(p))/t = (p−q)k/[D₀²(1+tz)], since A is even;
- the full arm denominator at u, divided by λ^n, is D₀(c_S u+d_S)(x−q)(1+tz)/(p−q).

In the derivative ratio the common λ^n cancels. The remaining positive denominator quotient is linear-fractional in t, so its extremes are at 0 and 1. The checker verifies the bin, actual adopted bit, all distinct overlaps within either chain, and overlap between adjacent scales by comparing a band at t with ρ times the normalized band at ρt. The only equality shortcuts are identical knots of the same physical pair. These tests cover all t∈[0,1], with rational enclosures for all operations; the 56-digit greedy extrema enclose the true extremal tails by alternating order and extendability via 2s. The left and right chains approach β from opposite sides. At β the two appended tails are all 3.

The outer endpoints are about 4.51050428964309526654 and 4.51050502960458373013. The checker uses strict rational comparisons to place them past the older ternary endpoints. The [original root audit](../2026-11-22-reuse/README.md) bounds every noncentral height by 4.507210928046, uniformly over both legal continuations of the root, so it applies also after insertion and at β. The [22 separator argument](../2026-11-22-twofour/LAGRANGE.md) gives direct L₃ membership, with legal background bound 4.507208813515.

## The rest of the ternary interval

The [√20 certificate](../2026-11-24-short313-sqrt20/README.md), the [length-four graft](../2026-11-22-length4/README.md) and the [reuse chains](../2026-11-22-reuse/README.md) use only ternary digits. The latter two leave just the span bridged here. In the pinned upstream Markov baseline [4.51104888,4.52], 27 of 64 root rows are entirely ternary. For the remaining 37, all with center 4, the minimum of the coarse lower endpoints is 4207/930>4.52: evaluate each outward arm at terminal 0 for even length and 1 for odd. Hence none of those rows is needed on this baseline. The pinned upstream one-sided concatenation preserves the ternary alphabet.

The positive right attachment, finite grafts and annuli use ternary roots and tails. The two or three forbidden words used there avoid 22 and never begin or end in 2. Applying the same separator argument with background cap <4.517 gives L₃ below α. To reach α, pick marked ternary witnesses at values m_j increasing to α. Include each entire finite exceptional core and collars of length at least 2R_j, with R_j→∞, and join the blocks with 22. A window well inside a block compares to the witness; one intersecting a separator is legal and can be compared with the legal background by padding with 2s. Use the smaller adjacent window radius at each separator. The uniform window error tends to zero and the marked positions approach α, so the limsup is α. For M₃ take a limit in the compact ternary shift of the recentered witnesses; every local height is continuous and bounded by α and the central height attains α. This argument does not use the unrestricted equality of interiors for the restricted spectra.

## Replay

From the repository root:
```
base=research/2026-11-22-length4
new=research/2026-11-25-ternary-bridge
work=$(mktemp -d)
python3 -B -S "$base/unpack.py" "$base/adopted.bits.xz.b64" "$work/adopted.bin"
node "$new/bridge.mjs" "$work/adopted.bin"
node research/2026-11-22-reuse/verify-noncentral.cjs 1212
rm -r "$work"
```

The bridge replay hashes the full 8,092,800-byte immutable mask and verifies the 19 actual row addresses and the new all-scale inequalities. Independent replay matched the 5,851,660 adopted bytes and the pinned off-center bound. For a fresh dense closure replay run the unchanged length-four verifier separately; this bridge checker does not redo closure or constitute a Lean proof.
