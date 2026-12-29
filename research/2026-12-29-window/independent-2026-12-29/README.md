# Independent full replay of the centered-height window extension

Both complete supplement replays were freshly executed on the pinned
owner source 2d7d427ca46f62498eba38f0f082e038a15100ab, normal and GNU
cross/undefined-behavior sanitizer. Each full JSON matched the owner
receipt byte-for-byte, and all 15,824 ordered deferrals (including
visits) matched. The **unchanged** rank inputs were restored from the
previous 19-layer independent replay with the complete archive
manifest and all four hashes checked. The prior full and independently
verified 11-rule complement (#177) was **reused, not regenerated**:
the entire old receipt and raw 3,892-item ordered pending list matched
the new source's expected inputs. The new 18,028 history-specific
coverage obligations were all replayed from scratch.

For reproduction follow the original [window.py](../README.md)
instructions with the pinned cached ranks. On this cloud, Clang was
not available, so GNU C++17 + UBSAN ran the alternate cross checking.
The [independent guard and arithmetic proof review](math-audit/proof-review.md)
checks the contextual/literal equivalence, all noncentral heights,
entry and padding, and the centered difference arithmetic. In a scratch
copy of math-audit, restore chart with zstd -d chart.zst -o chart;
then check SHA256SUMS.chart and run the following commands (OWNER is
the pinned owner checkout and CACHE is the verified full rank cache):

    python3 -BS bind_inputs.py "$OWNER" | diff -u binding-receipt.json -
    python3 -BS check_literal_generation.py | diff -u literal-generation-receipt.json -
    python3 -BS audit_literal.py | diff -u literal-receipt.json -
    python3 -BS audit_machine_entrance.py "$CACHE/rows" "$OWNER" | diff -u machine-entrance-receipt.json -
    python3 -BS audit_center.py | diff -u center-receipt.json -

The old
nonnested compactness proof was independently audited in #177.
Rebuild trace logs by concatenating each ordered part then zstd -d,
and check both part and uncompressed hashes.

This extends the already verified connected component to
4.311552360426048341 (rounded inward) in both spectra; no Lean
formalization of this extension is claimed.
