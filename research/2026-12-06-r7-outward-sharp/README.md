# Sharp guard of the one-direction R7 refinement

The precise uniform noncentral supremum in the #51 rooted construction
is
[
  gamma=1345911311/615483554-sqrt{10}/446326+
                   6sqrt{252590}/1379
       =4.37347670335604129040107708ldots .
]
The same already verified 4,167,714-row bitmap and its unchanged
physical atom cover ([gamma,4.37347684]) in (L_3cap M_3).
This merely sharpens that construction's lower reach by about
(3.96	imes10^{-12}), and **does not** determine the actual component
endpoint. The registry rounds up conservatively.

At the rational test value (4.3734767033560412904<gamma), a
radius-18 exact Fraction guard and an independent directed integer
guard give the same two bulk exceptions and no near exceptions.
The left unmarked arm uses the reflected chronology and gives the
reflections of the same two cases. For both exceptional pairs take
each one-sided lexicographically optimizing legal continuation,
alternating the preferred digit with the position's parity. Every
allowed suffix in the corresponding language has an outgoing legal
digit. The exact periodic matrices show one maximum strictly below
the other; the larger is the expression above.

As in #50, the inward continuation is **not** assumed legal after it
crosses the mark. Before reaching the mark it sees `33` or
`23121`, according to the side. Neither pattern occurs in either
exceptional pair's optimized continuation. Whichever digit first
differs before crossing is therefore still governed by the relevant
outward rule or its reflection. The actual unmarked heights are
strictly below (gamma). Reversing a bulk window interchanges the
two continued fractions, preserving its height. Explicit finite
grafts, padded legally at both ends, approach the bulk supremum.
The separated-block Perron argument applies with the closed bound
(gamma), so equality is included in both spectra.

Use `bash research/2026-12-06-r7-outward-sharp/verify.sh`.
`--local-only` checks the sharpened guard, exact entry and unchanged
input hashes, and skips rerunning the same already accepted stock
successor table. No new Lean claim is made for this sharpened bound.
