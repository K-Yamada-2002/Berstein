# Independent replay and proof review

The two complete tracker replays produced byte-identical receipts
matching the pinned original, using the exact same rank and original
legacy inputs as the window extension. Normal and GNU UBSAN runs
both checked the actual finite tracker. The complete [Window
independent replay](../../2026-12-29-window/independent-2026-12-29/README.md)
supplies the required cover. The [independent mathematical review](proof/review.md)
checks the finite elimination semantics, stable interior and uniform
radius, and dimension-drop arguments. Only the Window language has
its full cover certified; the eleven/pair alternatives remain
conditional. No CP35 or 4.1 conclusion.
