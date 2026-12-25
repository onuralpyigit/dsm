#!/usr/bin/env python3
"""Sequential timing per profile: MDG production (by phase) and the gate process.

The repositories are local, so clone times exclude the network and are a lower bound.
"""
import json
import logging
import statistics as st
import subprocess
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from dsm import production, sources  # noqa: E402
from gate.generate import EVAL_PROFILES, generate, size  # noqa: E402

SEEDS, PRODUCTIONS, GATE_RUNS = 5, 4, 21  # the first repetition of each is a warm-up


def main() -> None:
    logging.disable(logging.CRITICAL)
    res = {}
    for p in EVAL_PROFILES:
        prod, phases, gate, sizes = [], [], [], []
        for s in range(SEEDS):
            clean = generate(p, s)
            sizes.append(size(clean))
            with tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                repos = sources.Repositories(root / "git" / "org", clean)
                (root / "git" / "org").mkdir(parents=True)
                repos.write()
                for k in range(PRODUCTIONS):
                    run = production.produce(root / "git" / "org", list(repos.base), {}, root / "ws", f"r{k}")
                    if k:
                        prod.append(run["seconds"])
                        phases.append(run["phases"])
                path = root / "desc.json"
                path.write_text(json.dumps(production.to_canonical(run["msd"], run["contracts"])))
                for k in range(GATE_RUNS):
                    t0 = time.perf_counter()
                    subprocess.run([sys.executable, "-S", str(HERE / "gate/gate.py"), str(path)],
                                   check=True, capture_output=True)
                    if k:
                        gate.append(time.perf_counter() - t0)
        scale = run["msd"]["graph"]["metadata"]["scale"]
        res[p] = {"n_prod": len(prod), "prod_s": st.median(prod), "n_gate": len(gate),
                  "phases_s": {x: st.median(ph.get(x, 0) for ph in phases) for x in phases[0]},
                  "gate_ms": 1000 * st.median(gate), "gate_p95_ms": 1000 * sorted(gate)[int(.95 * len(gate)) - 1],
                  "v": [x[0] for x in sizes], "e": [x[1] for x in sizes], "scale": scale}
        print(p, json.dumps(res[p]), flush=True)
    (HERE / "out/timing.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
