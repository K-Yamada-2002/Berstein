# Fixed fine-atom comparison of two bridge enlargements
24 December 2026 JST. From the preceding height-local diagnostic
take the exact 5,310 still-uncovered subatoms at D=3328, depth8.
The donor mask is the same frozen old 53-state locally proved mask
throughout, not the old wanted mask. Compare preserving the old chart
geometry, adding a single bridge at state35 (X, 57 states), then also
state18 (Y, 58 states). X and Y are the independently audited
safe-language bridge graphs. A new bridge yields additional legal
moves but the original old widths, shapes and endpoint coordinates are
unchanged. The Y guard/cap bound comes from the earlier 13-local
background. This is local sufficient coverage, not an interval result.

| Detector | Exact accepted out of 5,310 |
|---|---:|
| old P | 0 |
| X, only original proved donor rows | 3 |
| Y, only original proved donor rows | 321 |
| X, with new bridge outer-hull candidate rows | 292 |
| Y, with new bridge outer-hull candidate rows | 991 |

Every pass set is included in the appropriate larger case (X→Y with
the same donor-mask policy; blank new rows→candidate new rows with
the same graph). The 321 in Y-old are accepted using only old proved
donor rows, not speculative new donor bands. The additional 670 use
the new-state outer-candidate policy and remain conditional on their
donors. No new true interval or closure is asserted.

Public replay does not need the massive original checkpoint.
Instrumenting the two donor-row access loops of the original kernel
over all five queries retained 50,011 old row IDs, including 35,124
nonempty rows and 34,709,760 D3328 atoms. Other old-mask rows are
blanked. The compressed frozen donor projection is included.
The uninstrumented independently replayed checker regenerates the
bridge rows and all 26,550 query ID/acceptance triples, comparing
ordered receipt hashes with the full original-mask experiments.
The new-state candidate data are computed from their exact rational
outer hulls, not assumed valid bands. Run:

    python3 -B replay.py /path/to/Berstein /fresh/work

Requires the previously published height-local source and original
product chart. The enlarged chart semantics, shape support and noncentral
guard are separate graph audits; the included fixed charts and receipt
inputs do not constitute an accepted successor table.
