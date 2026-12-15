"""Check finite distance bounds with separate input, level, guard and projection checks."""
import argparse
from fractions import Fraction as F
import importlib.util
import json
from math import floor, ceil
import os
from pathlib import Path
import sys
import tempfile

HERE = Path(__file__).resolve().parent
SHARED = HERE.parent / "2026-12-13-shared-shapes"
GUARD = HERE.parent / "2026-12-04-finite-guard"
spec = importlib.util.spec_from_file_location("projection", SHARED / "verify.py")
driver = importlib.util.module_from_spec(spec)
spec.loader.exec_module(driver)

driver.BANS = {"lower": ("1312", "1313", "2131", "3131"),
               "upper": ("1313", "3131", "21312", "111312", "213111")}
driver.N = {"lower": 24, "upper": 34}
driver.GRAPHS = {
    "lower": "c115db06b6deb323ef7094379c254df7e70cb7fd43b41d51d703dd7a97f61d46",
    "upper": "8e6ee23026d34bc48d901b461077e150748fd5732fa131edcd3e4f4c9b5f97a7",
}
DEPTH = {"lower": 49, "upper": 56}
PRECISION = {"lower": 5*10**12, "upper": 25*10**13}
TOP = ("112/133", "113/1322", "113/1323", "113/133", "11111/1211", "11111/122")
WINDOWS = {
    "lower": [
        ("4.2817441929", "4.29", "4.281744192895", ("112/12",)),
        ("4.29", "4.303", "4.289", ("11/12",)),
        ("4.303", "4.315", "4.289", ("11/12",)),
        ("4.315", "4.32602", "4.289", ("11/12",)),
    ],
    "upper": [("4.32601931", "4.343895", "4.3260193", TOP)],
}


def check_guard(meta, pair, limit):
    arms = pair.split("/")
    bans = meta["forbidden"]
    assert all(len(w) >= 2 and not any(b in w for b in bans) for w in arms)
    args = str(F(limit)), "19", pair, ",".join(bans)
    py = json.loads(driver.run(*driver.PY, GUARD/"finite-guard.py", *args))
    js = json.loads(driver.run("node", GUARD/"check-directed.mjs", *args))
    for data in py, js:
        assert data["passed"] and data["root"] == arms and set(data["bans"]) == set(bans)
        assert F(data["threshold"]) == F(limit) and data["radius"] == 19
        assert {r["position"] for r in data["near"]} == set(range(-19, 20)) - {0}
    pads = py["padding"]
    assert set(pads["pads"]) == set(meta["live_contexts"])
    assert pads["pairs"] == len(meta["live_contexts"])**2
    assert pads["separator"] == max(map(len, bans)) and all(set(b) != {"2"} for b in bans)
    return dict(ceiling=limit, radius=19, joins=pads["pairs"])


def compile_projector(lang):
    src = (SHARED/"cover.cpp").read_text()
    # Only the input caps change. All integer inequalities are inherited.
    for old, new in [("N<=30", "N=="+str(driver.N[lang])),
                     ("factor<=10000000000000LL", "factor<=250000000000000LL"),
                     ("count>3200000", "count>500000")]:
        assert src.count(old) == 1
        src = src.replace(old, new)
    Path("project.cpp").write_text(src)
    driver.build("project.cpp", "project")


def verify(lang, supplied):
    meta, geometry = driver.setup(lang)
    assert meta["grid"] == 64 and meta["width"] == 155
    n, depth, B = driver.N[lang], DEPTH[lang], PRECISION[lang]
    guards = {}
    for start, stop, limit, pairs in WINDOWS[lang]:
        assert F(limit) < F(start)-F(1, B)
        for pair in pairs:
            if pair not in guards:
                guards[pair] = check_guard(meta, pair, limit)
            assert guards[pair]["ceiling"] == limit
    if not supplied:
        source = (driver.LEVELS/"find.cpp").read_text()
        assert source.count("n==26") == 1
        Path("find.cpp").write_text(source.replace("n==26", "n=="+str(n)))
        driver.build("find.cpp", "find")
        log = driver.run("./find", "graph.dat", "cuts", str(depth), "levels")
        assert len(log.splitlines()) == depth
        table = Path("levels")
    else:
        table = supplied
    assert table.stat().st_size == (depth+1)*n*n*155*8
    sha = driver.digest(table)
    driver.build(driver.LEVELS/"check.cpp", "check")
    fixed = json.loads(driver.run("./check", "graph.dat", "cuts", table))
    assert fixed["geometries"] == n*n and fixed["failures"] == 0
    compile_projector(lang)

    def encode(word):
        ctx = max((s for s in meta["live_contexts"] if word.endswith(s)), key=len)
        i = meta["geometry"].index([ctx, len(word) % 2, word[-2:]])
        return [word, *driver.matrix(word), i]

    runs = []
    for start, stop, limit, pairs in WINDOWS[lang]:
        menu = [str(len(pairs))]
        for pair in pairs:
            a, b = pair.split("/")
            menu.append(" ".join(map(str, encode(a)+encode(b))))
        menu.append("0")
        low, high = floor((F(start)-3)*driver.U), ceil((F(stop)-3)*driver.U)
        output = driver.run("./project", "graph.dat", table, str(B), str(low), str(high),
                            str(depth), input="\n".join(menu)+"\n")
        line, uses = output.splitlines()
        count, peak, mn, mx, nodes, visits, end = map(int, line.split())
        counts = list(map(int, uses.split()))
        assert end >= high and len(counts) == len(pairs) and sum(counts) == count
        assert 0 <= mn <= mx <= depth
        runs.append(dict(start=start, stop=stop, bands=count, min_level=mn, max_level=mx,
                         visits=visits, nodes=nodes, peak=peak, end=end, uses=dict(zip(pairs, counts))))
    assert sha == driver.digest(table)
    return dict(graph=driver.GRAPHS[lang], geometry=geometry, bans=meta["forbidden"],
                depth=depth, levels_sha256=sha, finite_check=fixed, guards=guards,
                distance_at_most=str(F(1, B)), gap_at_most=str(F(2, B)), projections=runs)


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    assert sys.byteorder == "little"
    os.environ.pop("PYTHONOPTIMIZE", None)
    ap = argparse.ArgumentParser()
    ap.add_argument("--tables", nargs=2, type=Path, metavar=("LOWER", "UPPER"))
    args = ap.parse_args()
    tables = [p.resolve() for p in args.tables] if args.tables else [None, None]
    result = {}
    for lang, table in zip(("lower", "upper"), tables):
        with tempfile.TemporaryDirectory() as tmp:
            os.chdir(tmp)
            result[lang] = verify(lang, table)
            os.chdir(HERE)
    rows = result["lower"]["projections"] + result["upper"]["projections"]
    assert all(F(a["start"]) < F(b["start"]) <= F(a["stop"]) for a, b in zip(rows, rows[1:]))
    assert F(rows[-1]["stop"]) > F("4.343891464532065090")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
