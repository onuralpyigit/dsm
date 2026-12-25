#!/usr/bin/env python3
"""The paper's worked example, end to end: repositories -> MDG -> Model Setup Data -> gate."""
import json
import logging
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from dsm import production, sources  # noqa: E402


def main() -> int:
    logging.disable(logging.CRITICAL)
    clean, bad = (json.loads((HERE / f"{n}.json").read_text()) for n in ("clean", "bad"))
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / "git/org").mkdir(parents=True)
        repos = sources.Repositories(root / "git/org", clean)
        candidates = repos.add("1.0.1", bad)
        repos.write()
        code = None
        for label, cand in (("taban", {}), ("aday", candidates)):
            run = production.produce(root / "git/org", list(repos.base), cand, root / "ws", label)
            if label == "aday":
                print("aday sürümler:", cand)
                print("MSD konu:", json.dumps(run["msd"]["graph"]["topics"][0]))
                print("MSD ilişki:", json.dumps(run["msd"]["graph"]["relationships"]["publishes_to"][0]))
            for view, ext in (("msd", None), ("full", run["contracts"])):
                path = root / "desc.json"
                path.write_text(json.dumps(production.to_canonical(run["msd"], ext)))
                proc = subprocess.run([sys.executable, str(HERE.parent / "gate/gate.py"), "--view", view, str(path)],
                                      capture_output=True, text=True)
                code = proc.returncode
                print(f"{label}, görünüm {view}: çıkış {code}, {json.dumps(json.loads(proc.stdout)['violations'])}")
    return code


if __name__ == "__main__":
    sys.exit(main())
