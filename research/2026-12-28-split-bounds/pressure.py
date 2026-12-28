"""One-sided pressure using necessary exclusions only."""
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "2026-12-28-components"))
from ceiling import run

if not __debug__:
    raise SystemExit("enable assertions")

print(json.dumps([
    run(3, """1113111 1121131113 1211131122 12211311122 13111311212 1312 1313
           211131123 21211311131 2131 22111311221 2211311121 221131113
           3111311211 311131122 311131123 3131 321131112 321131113""",
        "4.216372", ".674"),
    run(3, """111113122 1113121 1213111 1313 211113122 2111312 212131122
           212131123 2131112 2131113 21312 221131212 221131213 221311111
           221311112 3111312 312131122 312131123 3131 321131212 321131213""",
        "4.31158", ".685")
], indent=2))
