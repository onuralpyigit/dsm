#!/usr/bin/env python3
"""Open reference implementation of the SaaG rule catalog (canonical schema).

This is a separate, clean implementation of the catalog described in the
paper. It is NOT the internal prototype.

--view selects what configuration data the gate can see:
  full        endpoint-level QoS and partitions, extended RxO policies,
              message fields, core masks
  msd         what MDG's Model Setup Data carries today: publish/subscribe
              relations, placement and library use; one QoS value per topic, so
              no offered/requested pair, no type name and no core demand
  topic-max   topic-level data: one offered and one requested level per topic,
              taken as the strongest declared by any endpoint; type name only;
              host capacity only (no masks, no extended policies, no fields)
  topic-min   as topic-max, but the offered level is the weakest writer's

Output: JSON {"violations": [{"rule","entity","severity",...}], "blocking": bool}.
Exit 0 = pass, 1 = S1/S2 present (blocked), 2 = error.

  --baseline FILE   delta-aware: ignore violations also present on the baseline
  --waivers FILE    JSON list of {"rule","entity","expires": "YYYY-MM-DD"}
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import model  # noqa: E402
import rubric  # noqa: E402

VIEWS = ("full", "topic-max", "topic-min", "msd")


def audit(desc: dict, view: str = "full") -> list[dict]:
    out: list[dict] = []
    topics = model.index(desc)["topics"]
    pubs, subs = model.endpoints(desc)
    contract = _endpoint_contract if view == "full" else _topic_contract

    for tid in sorted(topics):
        p, s = [e for _, e in pubs.get(tid, [])], [e for _, e in subs.get(tid, [])]
        if not p or not s:
            out.append(_v(desc, "ORPHAN_TOPIC", tid,
                          detail="no subscribers" if p else "no publishers"))
            continue
        if view == "msd":
            continue
        schema = topics[tid].get("schema")
        if any(ep.get("schema", schema) != schema for ep in p + s):
            out.append(_v(desc, "SCHEMA_MISMATCH", tid))
        fields = topics[tid].get("fields")
        if view == "full" and any(ep.get("fields", fields) != fields for ep in p + s):
            out.append(_v(desc, "SCHEMA_FIELD_MISMATCH", tid))
        part, policies = contract(p, s, view)
        if part:
            out.append(_v(desc, "PARTITION_MISMATCH", tid))
        if policies:
            out.append(_v(desc, "RXO_MISMATCH", tid, policies=policies))

    load = model.node_load(desc)
    masks: dict[str, list[int]] = {}
    for a in desc["apps"]:
        masks.setdefault(a["node"], []).extend(a.get("core_mask", []))
    for n in desc["nodes"] if view != "msd" else ():
        nid = n["id"]
        if load.get(nid, 0) > n["cpu_cores"]:
            out.append(_n(desc, "CPU_OVERALLOC", nid,
                          detail=f"{load[nid]} > {n['cpu_cores']} cores"))
        used = masks.get(nid, [])
        if view == "full" and len(used) != len(set(used)):
            out.append(_n(desc, "CORE_MASK_OVERLAP", nid))

    for comp in model.tarjan_scc(model.depends_on(desc)):
        out.append({"rule": "CYCLE", "entity": comp[0], "members": comp,
                    "severity": rubric.apps_severity(desc, "CYCLE", comp)})
    return out


def _endpoint_contract(p: list[dict], s: list[dict], _view) -> tuple[bool, list[str]]:
    """Every writer and every reader needs a peer in a shared partition, and
    every pair that shares a partition must satisfy RxO."""
    policies: set[str] = set()
    has_reader = [False] * len(p)
    isolated = False
    for sep in s:
        found = False
        for i, pep in enumerate(p):
            if model.partitions_match(pep, sep):
                found = has_reader[i] = True
                policies.update(model.incompatible_policies(pep, sep))
        isolated |= not found
    return isolated or not all(has_reader), sorted(policies)


def _topic_contract(p: list[dict], s: list[dict], view: str) -> tuple[bool, list[str]]:
    pick = max if view == "topic-max" else min
    def level(eps, attr, order, fn):
        return fn((e[attr] for e in eps), key=order.index)
    offered = {"reliability": level(p, "reliability", model.RELIABILITY, pick),
               "durability": level(p, "durability", model.DURABILITY, pick)}
    requested = {"reliability": level(s, "reliability", model.RELIABILITY, max),
                 "durability": level(s, "durability", model.DURABILITY, max)}
    part = not any(model.partitions_match(a, b) for a in p for b in s)
    return part, [] if part else model.incompatible_policies(offered, requested, extended=False)


def _v(desc: dict, rule: str, topic: str, **extra) -> dict:
    return {"rule": rule, "entity": topic,
            "severity": rubric.topic_severity(desc, rule, topic), **extra}


def _n(desc: dict, rule: str, node: str, **extra) -> dict:
    return {"rule": rule, "entity": node,
            "severity": rubric.node_severity(desc, rule, node), **extra}


def key(v: dict) -> tuple:
    return v["rule"], tuple(v.get("members") or [v["entity"]]), tuple(v.get("policies") or [])


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("descriptor")
    ap.add_argument("--view", choices=VIEWS, default="full")
    ap.add_argument("--baseline")
    ap.add_argument("--waivers")
    a = ap.parse_args(argv)
    try:
        viols = audit(json.loads(Path(a.descriptor).read_text()), a.view)
        if a.baseline:
            known = {key(v) for v in audit(json.loads(Path(a.baseline).read_text()), a.view)}
            viols = [v for v in viols if key(v) not in known]
        if a.waivers:
            today = dt.date.today().isoformat()
            live = {(w["rule"], w["entity"]) for w in json.loads(Path(a.waivers).read_text())
                    if w["expires"] >= today}
            viols = [v for v in viols if (v["rule"], v["entity"]) not in live]
    except Exception as exc:  # parse or model error -> exit 2 (fail-closed upstream)
        print(json.dumps({"error": f"{type(exc).__name__}: {exc}"}))
        return 2
    blocking = any(rubric.blocks(v["severity"]) for v in viols)
    print(json.dumps({"violations": viols, "blocking": blocking}, indent=1))
    return 1 if blocking else 0


if __name__ == "__main__":
    sys.exit(main())
