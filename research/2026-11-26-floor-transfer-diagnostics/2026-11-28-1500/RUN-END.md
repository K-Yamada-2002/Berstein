# Afternoon checkpoint

The independent checks for the small unchanged-mask extensions merged as #41 and #42. This draft is for discovery only. It changes neither the certified figure nor upstream.

- chart-435126: stop after r25, 8,962,334 adopted candidates and 593,743 removals on that pass. Relative-coordinate recentering helped modestly but did not close. The frozen dependency-path heuristic collapsed. Keep the exact 29-hole readback as a diagnostic, not a spectrum statement.
- For 4.3737, the nine-digit surgical pair produced a fresh fixed point with 16,725,724 rows. Root arithmetic and all-position exact guards were independently checked, but the separate all-geometry exact audit is the acceptance condition. Any verified result, immutable mask, and reproduction will live in a separate proof PR, not in this diagnostics draft. The shorter palindromic surgery has no accepted mask yet.
- Future shorter grammar worth testing, separate from short-4: 1313,3131,21312,13121,12131. The last two replace 1113121 and 1213111, preserving the analytic maximum of the lower chart but excluding more continuations. Do not infer closure. 
- Suggested next sequence for the lower chart: compare this shorter alternative, the longer context-specific relaxation, and deeper concrete guarded roots on matched physical ranges before another expensive full pass. Near 4.1 the two-3 witness and tighter dimension bounds complement, not replace, the prior binary fiber classification.
