# Independent audit of the short subcritical languages (PR #106)

Reviewed commit `4b16f1e5327b89052453dd2f50f82b3b879ad1e4`.
This note checks only the short-language portion, not Hazel's interval proof.
No new interval, gap, endpoint, proof of (H), or Lean result is claimed.

The check imports no project arithmetic. It uses the original three integer-polynomial inputs, and an explicit copy of the thirteen-word list from PR #105 head `db6a38607f59f5368e3af58b59e71c3bc8cf9677`.
The simultaneous-admission table compares languages, rather than literal ban lists.

- Independent suffix-prefix DFA, two-sided live-state trimming, strong connectivity, and shortest return to the all-2 hub: X/A/B have 20/29/32 states and returns of at most 3/5/3 digits.
- Independent raw-window search and eventual-periodic maximizers give all three maxima exactly `(609-31*sqrt(26))/110`, with rational comparisons of distinct terminal windows. Each winning pair has its reversed counterpart.
- Independent power bounds using the binomial series with 400 terms, 72-term Taylor coefficient bounds, and a rational absolute-tail estimate prove the three stated dimension brackets to the requested 10^-12 accuracy.
- Forced words, legal all-2-completion witnesses, overlap lengths, and the dangerous center-height lower bounds used in the maximality classification were recomputed. For length <=6, gluing the permitted 2112312 with U=123121 forces height >4.1; for length <=7 it forces a ban on 1U. If 2U occurs, gluing with U2 or U3 forces >4.1. Under reversal closure this yields exactly A or B as maximal safe extensions **containing X**; neither contains the other. The periodic example 2112312312113 has maximum strictly between 4.08019193 and 4.08019194 and witnesses the minimum memory length 7.
- New comparison: both A and B are strict sublanguages of the older short13; B is also strictly contained in cp33. Thus using A/B as different arms cannot enlarge the realizable sum beyond short13×short13. Reducing state/shape boxes may still improve a finite certificate. This comparison does not constrain languages outside the tested families.

Replay at repository root (requires the three #106 coefficient files):
```sh
set -eo pipefail
d=research/2026-12-23-short-independent
sha256sum -c "$d/source.sha256"
python3 -B -S "$d/audit.py" | diff -u "$d/audit.json" -
(cd "$d" && sha256sum -c SHA256SUMS)
```

If auditing the original scratch copy, `BERSTEIN_ROOT` and `SHORT106_INPUT` point to the pinned repository and the three input coefficients respectively. The default paths use the checkout itself. The source list and witnesses are in audit.py, common.py, max_audit.py and dim_audit.py; the exact output is audit.json.
