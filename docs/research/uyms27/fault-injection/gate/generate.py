#!/usr/bin/env python3
"""Generate clean descriptors at the scale of the five platform profiles.

Only |V|, |E| and the host count come from the published profiles (Middleware
'26 submission, Table 6). The split into applications, topics and libraries is
our choice inside the published ranges, and every topology is synthetic.

A clean descriptor satisfies the whole catalog: data flows strictly forward
through layers (no cycle), offered QoS dominates requested QoS inside each
flow, every endpoint has a peer, core masks are disjoint.
"""

from __future__ import annotations

import argparse
import json
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import model  # noqa: E402

PROFILES = {
    # name: (apps, topics, libraries, brokers, hosts, target |E|)
    "msa": (180, 1278, 40, 1, 1, 4800),        # maritime surveillance aircraft
    "coastal": (240, 1872, 60, 3, 25, 7100),   # coastal surveillance
    "usv": (220, 1918, 60, 1, 1, 7000),        # unmanned surface vehicle
    "amphib": (280, 2360, 90, 5, 65, 9600),    # amphibious ship
    "corvette": (320, 2800, 110, 4, 20, 11500),
    "tiny": (24, 60, 5, 1, 4, 260),            # tests only
}
EVAL_PROFILES = [p for p in PROFILES if p != "tiny"]
LAYERS = 6
P_REDUNDANT = 0.15   # topics with a second (redundant) writer in the same partition
P_TWO_FLOWS = 0.10   # topics carrying two partitioned flows with their own QoS
P_TIMED = 0.20       # flows that declare DEADLINE, LATENCY_BUDGET and LIVELINESS
P_PINNED = 0.25      # applications with dedicated cores
FIELDS = ["id", "time", "pos", "vel", "cov", "class", "status", "src"]


def generate(profile: str, seed: int) -> dict:
    n_apps, n_topics, n_libs, n_brokers, n_nodes, target_e = PROFILES[profile]
    rng = random.Random(f"{profile}:{seed}")
    apps = [{"id": f"app_{k}", "node": None, "cores": 0, "core_mask": [],
             "publishes": [], "subscribes": [], "uses": []} for k in range(n_apps)]
    layers = [apps[i::LAYERS] for i in range(LAYERS)]

    topics, flows = [], []
    for k in range(n_topics):
        tid = f"t_{k}"
        fields = rng.sample(FIELDS, rng.randint(3, 6))
        topics.append({"id": tid, "criticality": rng.choices(model.CRITICALITY, [4, 4, 2])[0],
                       "schema": f"Msg_{tid}", "fields": fields})
        src = rng.randrange(LAYERS - 1)
        redundant = rng.random() < P_REDUNDANT
        two = not redundant and rng.random() < P_TWO_FLOWS
        names = [["A"], ["B"]] if two else [rng.choice([[""], [""], ["A"], ["B"]])]
        writers = rng.sample(layers[src], max(len(names), 2 if redundant else 1))
        for i, part in enumerate(names):
            qos = {"reliability": rng.choice(model.RELIABILITY),
                   "durability": rng.choice(model.DURABILITY[:3])}
            if rng.random() < P_TIMED:
                qos |= {"deadline_ms": rng.choice([20, 50, 100]), "latency_budget_ms": rng.choice([0, 5]),
                        "liveliness": rng.choice(model.LIVELINESS), "lease_ms": rng.choice([200, 500])}
            base = {"topic": tid, "partition": part, "schema": f"Msg_{tid}", "fields": fields}
            for w in (writers if redundant else [writers[i]]):
                w["publishes"].append({**base, **qos, "partition": list(part), "fields": list(fields)})
            flows.append((src, base, qos))

    for a in apps:
        a["uses"] = sorted(rng.sample([f"l{k}_lib" for k in range(n_libs)], rng.randint(1, 4)))
    subscribed: set[tuple[str, str]] = set()
    for f in flows:
        _subscribe(rng, layers, f, subscribed)
    fixed = (n_apps + n_brokers + n_topics + sum(len(a["uses"]) + len(a["publishes"]) for a in apps)
             + (n_nodes - 1))  # RUNS_ON, ROUTES, USES, PUBLISHES_TO, CONNECTS_TO (host chain)
    while fixed + len(subscribed) < target_e:
        _subscribe(rng, layers, rng.choice(flows), subscribed)

    nodes = [{"id": f"node_{k}", "cpu_cores": 0} for k in range(n_nodes)]
    for i, app in enumerate(apps):
        node = nodes[i % n_nodes]
        app["node"] = node["id"]
        app["cores"] = rng.choice([1, 2]) if i < 2 * n_nodes or rng.random() < P_PINNED else 0
        app["core_mask"] = list(range(node["cpu_cores"], node["cpu_cores"] + app["cores"]))
        node["cpu_cores"] += app["cores"]
    for node in nodes:
        node["cpu_cores"] += rng.randint(2, 4)
    brokers = [{"id": f"broker_{k}", "node": nodes[k % n_nodes]["id"],
                "routes": [t["id"] for t in topics[k::n_brokers]]} for k in range(n_brokers)]
    return {"profile": profile, "seed": seed, "nodes": nodes, "brokers": brokers, "topics": topics,
            "apps": apps, "libraries": [{"id": f"l{k}_lib"} for k in range(n_libs)]}


def _subscribe(rng, layers, flow, subscribed) -> None:
    src, base, qos = flow
    app = rng.choice(layers[rng.randrange(src + 1, LAYERS)])
    if (app["id"], base["topic"]) in subscribed:
        return _subscribe(rng, layers, flow, subscribed)
    subscribed.add((app["id"], base["topic"]))
    ep = {**base, "partition": list(base["partition"]), "fields": list(base["fields"]),
          "reliability": _at_most(rng, model.RELIABILITY, qos["reliability"]),
          "durability": _at_most(rng, model.DURABILITY, qos["durability"])}
    if "deadline_ms" in qos:
        ep |= {"deadline_ms": qos["deadline_ms"] * rng.choice([1, 2]),
               "latency_budget_ms": qos["latency_budget_ms"] + rng.choice([0, 5]),
               "liveliness": _at_most(rng, model.LIVELINESS, qos["liveliness"]),
               "lease_ms": qos["lease_ms"] * rng.choice([1, 2])}
    else:
        ep["latency_budget_ms"] = 0
    app["subscribes"].append(ep)


def _at_most(rng, order, level):
    return order[rng.randint(0, order.index(level))]


def size(desc: dict) -> tuple[int, int]:
    v = sum(len(desc[k]) for k in ("nodes", "brokers", "topics", "apps", "libraries"))
    e = (len(desc["apps"]) + len(desc["brokers"]) + sum(len(b["routes"]) for b in desc["brokers"])
         + sum(len(a["uses"]) + len(a["publishes"]) + len(a["subscribes"]) for a in desc["apps"])
         + len(desc["nodes"]) - 1)
    return v, e


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--profiles", nargs="+", default=EVAL_PROFILES)
    ap.add_argument("--seeds", type=int, default=5)
    ap.add_argument("--out", default="out/configs")
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    for p in a.profiles:
        for s in range(a.seeds):
            d = generate(p, s)
            (out / f"{p}_s{s}.json").write_text(json.dumps(d))
            print(p, s, "|V|=%d |E|=%d" % size(d))


if __name__ == "__main__":
    main()
