"""Replays the finder and exports its candidate word pairs to a chosen TSV."""
import sys
from pathlib import Path
import repair

if __name__ == "__main__":
    before = repair.near
    with Path(sys.argv[1]).open("w") as output:
        def emit(target, root, spans, error):
            w, v = before(target, root, spans, error)
            tag = 'p' if root == repair.DONOR else 't'
            print(tag, w, v, sep='\t', file=output)
            return w, v
        repair.near = emit
        repair.main()
