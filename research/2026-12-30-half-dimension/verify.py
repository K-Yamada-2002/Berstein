"""Write one deterministic report per side. Optional directory exports the witnesses."""
from hashlib import sha256
import json
from pathlib import Path
import sys

from language import Q, core, detector, frontier, inner_graph, outer_words, reduce_graph, require
from pressure import iterate, pressure


def encode(x):
    return json.dumps(x, separators=(",", ":")).encode("ascii")


def digest(x):
    return sha256(encode(x)).hexdigest()


def verify(side, directory=None):
    require(side in ("outer", "inner"))
    inner = int(side == "inner")
    s = ("3.334384607852650644304", "3.334384607852650644305")[inner]
    t = Q(s)
    depth, degree, rounds, bits = 82, 29, 132, 103
    bans = frontier(t, depth)[inner]
    g = detector(bans)
    h = core(g)
    z = reduce_graph(h)
    bound = inner_graph(z, t) if inner else outer_words(bans, t)
    print(side, len(bans), len(g), len(h), len(z), "heights OK", file=sys.stderr, flush=True)
    v = iterate(z, degree, rounds, bits)
    if directory:
        (Path(directory)/(side+".witness")).write_bytes(encode([bans, z, v]))
    out = {"side": side, "cap": s, "depth": depth, "degree": degree, "rounds": rounds,
           "bits": bits, "bans": len(bans), "detector": len(g), "core": len(h), "states": len(z),
           "height_bound": str(bound), "bans_sha256": digest(bans), "graph_sha256": digest(z),
           "vector_sha256": digest(v), "sign": 2*inner-1}
    out.update(pressure(z, v, degree, out["sign"]))
    return out


if __name__ == "__main__":
    print(json.dumps(verify(*sys.argv[1:]), indent=2, sort_keys=True))
