# A genuine slit of the fixed root, not an absolute spectrum gap

Keep the marked 3 and the outward initial words `111321 / 121331`, with the original six tail bans. The exact attainable *marked-height* image of this model omits the open interval with endpoints

- 4.3735085002155743563379931259209515980…
- 4.3735085031964274531248868378308589956…

Adding W13 leaves both endpoints unchanged. Replacing W13 by the shorter palindrome `3121213` leaves the lower endpoint identical and moves the upper endpoint to 4.3735085031964274541353442209055157437…, increasing the width by about 10⁻¹⁸. The rounded endpoints are displays; the JSON records give exact radicals and period words.

Partition pairs of legal tails by the short prefix cylinders that separate rational target 4.3735085015 from every possible height. A raw rational invariant hull suffices to form the finite partition (56 nodes when separating the point). For each left leaf choose the larger continued fraction independently on both arms, and choose the smaller on each right leaf. Uniformly ordered digit cylinders, reversed at odd depth, justify alternating greedy digit choices in the finite live avoidance suffix automaton; the returned periods are actual legal continuations. The maximum of the left leaf heights and minimum of the right leaf heights identify the exact relative endpoints. As a separate control using raw rational bounds only, a 58-node partition excludes the strict inner band [4.373508501,4.373508502] under the shorter palindrome.

In the `3121213` model the independently replayed rational all-other-position cap `4.3735` is strictly below both endpoint heights. Hence these endpoints themselves also give points of L and M by the standard padded-word construction. **None of these checks exclude any height from the full spectra.** Other roots or legal models can bridge this interval. Even a much larger certificate with the same six bans and root cannot cross the fixed-root slit.
