# Independent relaxed-height witness and length-ten flag audit

Pinned old Hazel chart SHA-256 `8ebf9c3df98756f5f58741be21344aa61a2c9217ef153b046f2f0f9d34a775fd`. The decoded full adopted rows SHA-256 is `97828b0f11b1209d6d0a7ffa5136442d3b136cfb56a0014da17242367651b3f0` (different from compressed certificate hash). Exact rank residuals lowres SHA `7f633d103575bce716f580c66daa387e47aba6cc73cea824787d24f62d13c858` and bres SHA `3f81a05b2bf7be8916d799b8fe843f592fa6e390abbf4ddd9cee9388e85a9935`. These are the prior independently replayed rank inputs, not newly recomputed here.

## Periodic obstruction (relaxed guard only)

`audit_period.py` uses the independently pinned old chart transition list and active-mask statistics, plus the literal periodic digits. It does not import the witness generation script or its numerical extremizer. Checks cyclic seams (two successive periods), all 11 literal forbidden words, all four old state-aware forbidden words, and exact quadratic values at every cyclic center. The 368-digit period closes at ordinary state16, has maximum active run 10, and has unique maximal center 187. Exact value enclosure:
```
4.31180159050316831368837559763500335149273136
< maximum <
4.31180159050316831368837559763500335149273137
```
B* minus this lies between 4.53131187634041003104871936e-18 and 4.53131187634041003104871937e-18. Thus this actual cycle survives forbidding *any* state-aware or literal all-active path of length at least 11, and even the rank-derived relaxed history rule that only constrains runs beginning at length17. The maximum of any such relaxed background cannot fall below B*−1e−17. This is not a statement about rank-realizable trajectories or a global spectral gap.

## Length-ten extensions of the five-word guard

The three new words have length10, the two surviving old words length11/12. Every full monitored word has length bigger than either (maximum 8-digit) arm of a hand. Choose the word onset if on a hand boundary, otherwise the hand end. A 6-symbol upper bound for a short internal active suffix follows from prior width-necessity enumeration; long hands (>8 total digits) are restricted to terminal internal active run≤2. The previous width bound for length1/2 is checked to dominate all legal width ratios. Thus only count0..6 marks are needed and potentially remaining length≥4. All distinct possible nonempty prefix keys total22 (actual candidate16), so signed int shifts with bit indices1..22 are safe; zero count has its separate always-on bit.

`audit_six.py` independently eliminates all potential p=4 terms from the three length10 words. Enumerate every legal source prepath of length1 or2 to the ordinary origin; append the six-symbol active prefix; use actual old dyadic shape/hull ranges and conservative rational width bounds; compare to every other landing state with other-side length≤8−k. The necessary upper ratio is normalized width_upper/(c0 × other_width_lower). It must be at least c0. Max ratios 0.0147774959, 0.0147141180, 0.00252056042, far below c0=0.08892161745916. Counts 1890/1890/1596. Long hands cannot have a six-symbol internal suffix by their ending restriction. Consequently no p4 flags are missing; the final cutoff4 remains conservative even without a final cutoff3 protection pass.

The old guard history generation `c.landing` must still use only bres (pass5..18) with original rank-rule audit; concatenated lowres/bres may be used solely to collect the necessary residual bins. The state-aware monitor graph deletes every completion of a full banned word, hence no surviving path can pass through a removed completion. The cap must independently bound both arm and fixed central-prefix contributions, plus the same splice margin; an isolated cap screen is not an interval proof.

The prior padding test `max(pad)<first` is unnecessarily restrictive for first=4. A cut immediately after a non-active digit resets active history. The exact pads (maximum length4, e.g. state9→1322) are shorter than the minimum *full* forbidden word length10 and shorter than 17-symbol history-rule onset. They therefore do not complete a forbidden word after that cut. State16 has inactive all-two loop, so no active history grows during the infinite pad. This leaves previous continuity/error and splice proof unchanged. The old C++ `prep` supports exact rank passes1..4 in lowres. Short remaining duties that fall below cutoff are conservatively refused; reducing cutoff is a search choice and does not weaken the rank descent or prohibition checks.

## Rank premises and independent shortest-pass census

All 416,633 generated flags were checked against the exact pinned decoded old rows and rank files. Every atom appears in an adopted row. All nondeletion flags (416,568 records, including repeated row/atom at different word conditions) appear in the exact residual pass corresponding to their remaining word length, so their assigned rank is strictly greater. Header masks, plan SHA, sixteen prefix keys and 65 unconditional deletions match, and entry row 62405 has no flag. No p4 marks occur by the independent width exclusion above. Distinct residual atom counts by pass: 5→47,109; 6→198,055; 7→95,144; 8→42,847; 9→8,105; 10→5,653; 11→5,096; 12→193.

The separate rational pass-5 landing census derives all possible interior prepaths and width bounds, exact normalized endpoint coordinates, and other-arm interval overlap. It does not call the original candidate generator. It enumerates 184 possible terms, 15,156 eligible residual term records across 100 geometry groups, and exactly reproduces the 47,109 pass-5 flags (state17/1121311231: 23,668; state17/1131211231: 23,441). Zero unexpected or missing flags. Passes6–12 were subsequently independently duplicated by the full direct-inversion census below.

Reproduction from this directory (replace paths as appropriate):
```
python3 -B audit_period.py periodic-input.json chart layers.json hazel.json
python3 -B audit_six.py chart layers.json length10-plan.json
python3 -B audit_flags.py length10-plan.json length10.flags.txt lowres bres rows layers.json
python3 -B audit_p5.py chart layers.json length10-plan.json length10.flags.txt bres
```
The chart, decoded rows and rank data are the previously independently checked files; the flag set is the candidate whose SHA-256 is `ab10df06d951990e84c8f4a73c1aa8da7c4b5aae3d24779ce30dcd1156cdacea`. All these audits are preparatory and do not assert that every associated inverse replacement or final protection succeeds.

## Full streamed direct-inversion census

To reproduce the complete geometric flag set independently, `audit_full.py` enumerates all legal incoming prefixes of length1–7 from every original state, computes exact joint rational width bounds and aggregates by total hand size; then streams rank residuals by pass and geometry. For each opposite axis outer interval [l,h] in integer units, the original compatibility test `l <= floor(H)+1 && h >= floor(L)` is equivalent to `H >= l-1 && L < h+1` (with H=max and L=min over parent ratio endpoints). Solving these two linear-fractional inequalities in the integer target atom index directly gives a half-open interval with lower bound ceil(min threshold)−1 and upper bound ceil(max threshold). Union these integer runs and intersect the exact failed-rank atom set. Both side orders and reflection are handled before inversion. This is algebraically the same outward compatibility condition but calculated without importing the original candidate generator or calling its per-atom overlap routine. The independent pass-five direct rational census is a separate positive check.

The full streamed census completed after 344.6 seconds: 93,576 incoming paths; 6,044 possible landing terms (matches original); 417,986 residual-term hits across 3,993 actual pass/geometry groups; exactly all **416,568** nondeletion flags with zero missing or unexpected. Counts by remaining pass: 5:47,109; 6:199,623; 7:97,572; 8:50,043; 9:10,657; 10:6,239; 11:5,132; 12:193. Pass4 independently impossible by exact width bound. Complete set equality, not merely aggregate counts.

Run `python3 -B audit_full.py chart layers.json length10-plan.json length10.flags.txt bres` for this independent census. The exact flags are still an input to a pending rank-repair proof; no global conclusion is derived from the audit alone.
