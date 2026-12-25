#!/usr/bin/env python3
"""Fault injection through DSM's Model Data Generator (MDG).

1. Per configuration: write its source repositories, one git tag per variant.
2. Per variant: run MDG's production with the changed units as candidate versions,
   turn the Model Setup Data (+ the endpoint contract extension) into the gate's
   descriptor, check that it equals the injected one, and run the gate.

Scenarios: clean, one injected fault or benign edit, delta-aware runs on a baseline
with legacy debt, and faults of the data acquisition itself.
Needs `mdg` importable. Writes results.csv, acquisition.csv and the oracle inputs.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import logging
import os
import pickle
import random
import shutil
import subprocess
import sys
import tempfile
import zlib
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import model  # noqa: E402
import operators  # noqa: E402
import rubric  # noqa: E402
from dsm import production, sources  # noqa: E402
from gate.gate import audit  # noqa: E402
from gate.generate import EVAL_PROFILES, generate  # noqa: E402
from operators import Expectation  # noqa: E402

VIEWS = ("full", "topic-max", "topic-min", "msd")
FIELDS = ["config", "profile", "kind", "operator", "variant", "view", "exp_rule", "exp_severity",
          "exp_block", "exit_code", "n_viol", "matched", "sev_ok", "n_extra", "case"]
ACQ_FIELDS = ["config", "profile", "fault", "share", "units", "hit", "rep", "recorded", "n_viol", "exit_code"]
CONTRACT = {"RXO_MISMATCH", "PARTITION_MISMATCH", "SCHEMA_MISMATCH"}
FAULTS = [o for o, f in operators.REGISTRY.items() if f.__module__.endswith("faults")]
ACQUISITION = ("inaccessible", "no_manifest", "malformed_manifest")
SHARES = (0, 0.05, 0.10)  # 0: a single unit


def seed_of(*parts) -> int:
    return zlib.crc32("|".join(map(str, parts)).encode())


def digest(desc: dict) -> str:
    return hashlib.sha1(json.dumps(production.normal(desc), sort_keys=True).encode()).hexdigest()


def matches(v: dict, exp: Expectation) -> bool:
    members = set(v.get("members") or [])
    return v["rule"] == exp.rule and (v["entity"] == exp.entity or exp.entity in members
                                      or v["entity"] in set(exp.members))


def score(exp: Expectation, viols: list[dict]) -> dict:
    hit = [v for v in viols if exp.rule and matches(v, exp)]
    return {"n_viol": len(viols), "matched": int(bool(hit)),
            "sev_ok": int(any(v["severity"] == exp.severity for v in hit)),
            "n_extra": len(viols) - len(hit)}


def oracle_lines(case: str, desc: dict, tid: str) -> list[str]:
    pubs, subs = model.endpoints(desc)
    out = []
    for side, eps in (("P", pubs.get(tid, [])), ("S", subs.get(tid, []))):
        for _, e in eps:
            out.append("\t".join(map(str, [
                case, side, model.RELIABILITY.index(e["reliability"]), model.DURABILITY.index(e["durability"]),
                ",".join(p for p in e["partition"]) or "-", e.get("deadline_ms", -1), e.get("latency_budget_ms", 0),
                model.LIVELINESS.index(e.get("liveliness", "AUTOMATIC")), e.get("lease_ms", -1), e["schema"]])))
    return out


def changed_topic(before: dict, after: dict) -> str | None:
    """The single topic whose endpoints differ (benign edits carry no entity)."""
    def per_topic(d):
        p, s = model.endpoints(d)
        return {t: (p.get(t), s.get(t)) for t in {*p, *s}}
    a, b = per_topic(before), per_topic(after)
    diff = [t for t in b if b[t] != a.get(t)]
    return diff[0] if len(diff) == 1 else None


# --- step 1: configurations, variants and their repositories -------------------------------

def prepare(args) -> list[Path]:
    """Writes one configuration's repositories and its task files; returns the tasks."""
    a, root, profile, seed = args
    cfg = f"{profile}_s{seed}"
    clean = generate(profile, seed)
    repos = sources.Repositories(root / "git" / cfg, clean)
    tasks: list[dict] = []

    def scenario(tag, desc, **extra):
        return {"candidates": repos.add(tag, desc), "digest": digest(desc), **extra}

    def task(kind, exp, variant, steps, **extra):
        tasks.append({"config": cfg, "profile": profile, "kind": kind, "exp": exp, "variant": variant,
                      "steps": steps, **extra})

    task("clean", Expectation("clean", "clean"), 0, [scenario("clean", clean)])
    for op in a.operators:
        for v in range(a.variants):
            res = operators.apply(op, clean, seed_of(cfg, op, v))
            if res is None:
                continue
            desc, exp = res
            topic = changed_topic(clean, desc) if v < a.oracle_variants else None
            if op.startswith("orphan") or op == "field_schema_mismatch":
                topic = None
            task(exp.kind, exp, v, [scenario(f"{op}.{v}", desc)], topic=topic)
    for v in range(a.delta_variants):
        _delta_task(a, cfg, clean, v, scenario, task)
    units = [x["id"] for x in clean["apps"]]
    for fault in ACQUISITION:
        for share in SHARES:
            for rep in range(a.acquisition_reps):
                rng = random.Random(seed_of(cfg, fault, share, rep))
                hit = rng.sample(units, max(1, round(share * len(units))))
                tasks.append({"config": cfg, "profile": profile, "kind": "acquisition", "fault": fault, "share": share, "rep": rep,
                              "units": len(units), "hit": hit, "candidates": _break(repos, fault, share, rep, hit)})
    repos.write()
    paths = []
    for i, t in enumerate(tasks):
        t["unit_names"] = list(repos.base)
        path = root / "tasks" / f"{cfg}.{i:05d}.pickle"
        path.write_bytes(pickle.dumps(t))
        paths.append(path)
    return paths


def _delta_task(a, cfg, clean, v, scenario, task) -> None:
    """A baseline carrying legacy debt; one benign edit and one new fault on top of it."""
    rng = random.Random(seed_of(cfg, "delta", v))
    debt, touched = clean, set()
    for _ in range(a.debt):
        res = operators.apply(rng.choice(FAULTS), debt, rng.getrandbits(32))
        if res:
            debt, e = res
            touched |= {e.entity, *e.members}
    steps = [scenario(f"debt.{v}", debt), None, None]
    for _ in range(20):
        res = operators.apply(rng.choice(operators.BENIGN), debt, rng.getrandbits(32))
        if res:
            steps[1] = scenario(f"debt_benign.{v}", res[0])
            break
    new = None
    for _ in range(20):
        res = operators.apply(rng.choice(FAULTS), debt, rng.getrandbits(32))
        if res and not ({res[1].entity, *res[1].members} & touched):
            steps[2], new = scenario(f"debt_new.{v}", res[0]), res[1]
            break
    task("delta", new, v, steps)


def _break(repos, fault, share, rep, hit) -> dict[str, str]:
    tag = f"{fault}.{share}.{rep}"
    if fault == "inaccessible":  # the configuration database names a version the repository lacks
        return dict.fromkeys(hit, tag)
    changed = {}
    for unit in hit:
        files, manifest = dict(repos.base[unit]), f"src/{unit}.xml"
        if fault == "no_manifest":
            del files[manifest]
        else:
            files[manifest] = files[manifest].replace("</unit>", "<unit>")  # not well-formed
        changed[unit] = files
    return repos.add_files(tag, changed)


# --- step 2: production and gate -----------------------------------------------------------

def gate(desc: dict, tmp: Path, baseline: dict | None = None) -> tuple[int, list[dict]]:
    path = tmp / f"{os.getpid()}.json"
    path.write_text(json.dumps(desc))
    cmd = [sys.executable, "-S", str(HERE / "gate/gate.py"), str(path)]
    if baseline is not None:
        base = tmp / f"{os.getpid()}.baseline.json"
        base.write_text(json.dumps(baseline))
        cmd += ["--baseline", str(base)]
    proc = subprocess.run(cmd, capture_output=True, text=True, timeout=600)
    if proc.returncode not in (0, 1):
        raise RuntimeError(f"gate error: {proc.stdout}{proc.stderr}")
    return proc.returncode, json.loads(proc.stdout)["violations"]


def work(path: Path) -> dict:
    logging.disable(logging.CRITICAL)
    t, root = pickle.loads(path.read_bytes()), path.parent.parent
    tmp = root / "tmp"
    out = {"rows": [], "acq": [], "cases": [], "verdicts": []}

    def produce(candidates):
        return production.produce(root / "git" / t["config"], t["unit_names"], candidates, root / "ws",
                                  f"{path.stem}")

    if t["kind"] == "acquisition":
        run = produce(t["candidates"])
        code, viols = gate(production.to_canonical(run["msd"], run["contracts"]), tmp)
        out["acq"].append({"config": t["config"], "profile": t["profile"], "fault": t["fault"], "share": t["share"], "units": t["units"],
                           "hit": len(t["hit"]), "rep": t["rep"],
                           "recorded": sum(run["statuses"][u] != "ok" for u in t["hit"]),
                           "n_viol": len(viols), "exit_code": code})
        return out

    def row(kind, exp, view, code, viols, case=""):
        out["rows"].append({"config": t["config"], "profile": t["profile"], "kind": kind, "operator": exp.operator,
                            "variant": t["variant"], "view": view, "exp_rule": exp.rule or "",
                            "exp_severity": exp.severity or "", "exp_block": int(exp.block), "exit_code": code,
                            **score(exp, viols), "case": case})

    descs, msds = [], []
    for step in t["steps"]:
        if step is None:
            descs.append(None)
            continue
        run = produce(step["candidates"])
        desc = production.to_canonical(run["msd"], run["contracts"])
        if digest(desc) != step["digest"]:
            raise RuntimeError(f"{path.stem}: Model Setup Data does not reproduce the injected descriptor")
        descs.append(desc)
        msds.append(run["msd"])

    if t["kind"] == "delta":
        none, (debt, benign, new) = Expectation("debt_only", "debt"), descs
        row("debt_absolute", none, "full", *gate(debt, tmp))
        if benign:
            row("absolute_benign", none, "full", *gate(benign, tmp))
            row("delta_benign", none, "full", *gate(benign, tmp, debt))
        if new:
            row("delta_new", t["exp"], "full", *gate(new, tmp, debt))
        return out

    desc, exp, topic, case = descs[0], t["exp"], t.get("topic"), ""
    if topic:
        pubs, subs = model.endpoints(desc)
        if not any(e["durability"] == "PERSISTENT" for _, e in pubs[topic] + subs[topic]):  # Fast DDS has none
            case = f"{t['config']}.{exp.operator}.{t['variant']}"
            out["cases"] = oracle_lines(case, desc, topic)
    for view in VIEWS:
        if view == "full":
            code, viols = gate(desc, tmp)
            if case:
                rules = sorted({v["rule"] for v in viols if v["entity"] == topic} & CONTRACT)
                out["verdicts"].append(f"{case}\t{exp.operator}\t{int(bool(rules))}\t{'|'.join(rules) or '-'}")
        else:
            viols = audit(production.to_canonical(msds[0], None) if view == "msd" else desc, view)
            code = int(any(rubric.blocks(v["severity"]) for v in viols))
        row(t["kind"], exp, view, code, viols, case)
    return out


def main(argv=None) -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--profiles", nargs="+", default=EVAL_PROFILES)
    ap.add_argument("--seeds", type=int, default=5)
    ap.add_argument("--operators", nargs="+", default=list(operators.REGISTRY))
    ap.add_argument("--variants", type=int, default=8)
    ap.add_argument("--oracle-variants", type=int, default=4)
    ap.add_argument("--delta-variants", type=int, default=10)
    ap.add_argument("--debt", type=int, default=3)
    ap.add_argument("--acquisition-reps", type=int, default=4)
    ap.add_argument("--jobs", type=int, default=max(1, (os.cpu_count() or 4) - 4))
    ap.add_argument("--outdir", default=str(HERE / "out"))
    a = ap.parse_args(argv)
    root = Path(tempfile.mkdtemp(prefix="saag-"))
    try:
        for d in ("git", "tasks", "tmp", "ws"):
            (root / d).mkdir()
        with ProcessPoolExecutor(a.jobs) as pool:
            tasks = [p for ps in pool.map(prepare, [(a, root, p, s) for p in a.profiles for s in range(a.seeds)]) for p in ps]
            print(f"{len(tasks)} tasks", flush=True)
            results = list(pool.map(work, tasks, chunksize=4))
    finally:
        shutil.rmtree(root, ignore_errors=True)
    out = Path(a.outdir)
    out.mkdir(parents=True, exist_ok=True)
    for name, fields, key in (("results", FIELDS, "rows"), ("acquisition", ACQ_FIELDS, "acq")):
        with open(out / f"{name}.csv", "w", newline="") as fh:
            w = csv.DictWriter(fh, fields)
            w.writeheader()
            w.writerows(r for res in results for r in res[key])
    (out / "oracle_cases.tsv").write_text("".join(x + "\n" for r in results for x in r["cases"]))
    (out / "oracle_gate.tsv").write_text("".join(x + "\n" for r in results for x in r["verdicts"]))
    print(json.dumps({"rows": sum(len(r["rows"]) for r in results), "acquisition": sum(len(r["acq"]) for r in results)}))


if __name__ == "__main__":
    main()
