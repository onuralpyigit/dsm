#!/usr/bin/env python3
"""Conformance matrix: one writer and one reader per case.

Exhaustive over reliability x durability x partition relation (4 x 9 x 10; Fast DDS has no PERSISTENT),
over deadline, latency budget and liveliness levels one policy at a time, plus
type name, plus 400 random combinations of everything. Writes the oracle input
and the reference model's own verdict for each pair.
"""
import itertools
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import model  # noqa: E402

PARTS = [("-", "-"), ("A", "A"), ("A", "B"), ("-", "A"), ("A", "-"), ("A,B", "B,C"), ("A,B", "C,D"),
         ("AB", "A*"), ("A*", "BC"), ("A*", "A*")]
DL, LB, LK, LS = (-1, 20, 100), (0, 5, 10), (0, 1, 2), (-1, 200, 500)
BASE = dict(rel=(1, 1), dur=(1, 1), part=("-", "-"), dl=(-1, -1), lb=(0, 0), lk=(0, 0), ls=(-1, -1), ty=("T", "T"))


def cases():
    for r, d, p in itertools.product(itertools.product((0, 1), repeat=2),
                                     itertools.product(range(3), repeat=2), PARTS):
        yield "rel-dur-partition", {**BASE, "rel": r, "dur": d, "part": p}
    for name, key, levels in (("deadline", "dl", DL), ("latency-budget", "lb", LB)):
        for x in itertools.product(levels, repeat=2):
            yield name, {**BASE, key: x}
    for k, s in itertools.product(itertools.product(LK, repeat=2), itertools.product(LS, repeat=2)):
        yield "liveliness", {**BASE, "lk": k, "ls": s}
    yield "type", {**BASE, "ty": ("T", "U")}
    rng = random.Random(2027)
    for _ in range(400):
        two = lambda xs: (rng.choice(xs), rng.choice(xs))  # noqa: E731
        yield "random", dict(rel=two((0, 1)), dur=two(range(3)), part=rng.choice(PARTS), dl=two(DL),
                             lb=(0, 0), lk=two(LK), ls=two(LS), ty=rng.choice([("T", "T")] * 9 + [("T", "U")]))


def ep(c, i):
    e = {"reliability": model.RELIABILITY[c["rel"][i]], "durability": model.DURABILITY[c["dur"][i]],
         "partition": [""] if c["part"][i] == "-" else c["part"][i].split(","),
         "latency_budget_ms": c["lb"][i], "liveliness": model.LIVELINESS[c["lk"][i]]}
    if c["dl"][i] >= 0:
        e["deadline_ms"] = c["dl"][i]
    if c["ls"][i] >= 0:
        e["lease_ms"] = c["ls"][i]
    return e


if __name__ == "__main__":
    out = Path(sys.argv[1])
    with open(out / "pairs_cases.tsv", "w") as fc, open(out / "pairs_model.tsv", "w") as fm:
        for n, (group, c) in enumerate(cases()):
            for i, side in enumerate("PS"):
                print(f"p{n}", side, *(c[k][i] for k in ("rel", "dur", "part", "dl", "lb", "lk", "ls", "ty")),
                      sep="\t", file=fc)
            p, s = ep(c, 0), ep(c, 1)
            ok = model.partitions_match(p, s) and model.offered_satisfies(p, s) and c["ty"][0] == c["ty"][1]
            print(f"p{n}", group, int(ok), sep="\t", file=fm)
