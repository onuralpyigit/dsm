#!/usr/bin/env python3
"""Compare the gate's verdicts with what Fast DDS reported. Writes oracle_summary.json."""
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

out = Path(sys.argv[1])


def tsv(name):
    return [line.rstrip("\n").split("\t") for line in open(out / name)]


dds = {x: defaultdict(list) for x in ("pairs", "oracle")}
for x in dds:
    for case, _, _, matched, incompatible in tsv(f"{x}_dds.tsv"):
        dds[x][case].append((int(matched), int(incompatible)))

pairs, differ = Counter(), Counter()
silent = [0, 0]  # partition-only mismatches: [cases, cases with any QoS status event]
for case, group, ok in tsv("pairs_model.tsv"):
    eps = dds["pairs"][case]
    assert len(eps) == 2, case
    matched = all(m > 0 for m, _ in eps)
    pairs[group] += 1
    if matched != bool(int(ok)):
        differ[group, "gate says " + ("match" if int(ok) else "mismatch")] += 1

topics, disagree = Counter(), []
for case, op, flagged, rules in tsv("oracle_gate.tsv"):
    eps = dds["oracle"][case]
    assert eps, case
    faulty = any(m == 0 or q > 0 for m, q in eps)
    topics["n"] += 1
    topics["dds_faulty"] += faulty
    isolated = any(m == 0 for m, _ in eps)
    topics["isolated"] += isolated
    assert not (isolated and flagged == "0"), f"gate missed an unmatched endpoint: {case}"
    topics["agree"] += faulty == bool(int(flagged))
    if faulty != bool(int(flagged)):
        disagree.append((case, rules, eps))
    if rules == "PARTITION_MISMATCH":
        silent[0] += 1
        silent[1] += any(q > 0 for _, q in eps)

res = {"pairs": sum(pairs.values()), "pairs_by_group": dict(pairs),
       "pairs_disagree": {" / ".join(k): v for k, v in differ.items()},
       "topics": topics["n"], "topics_dds_faulty": topics["dds_faulty"], "topics_isolated": topics["isolated"], "topics_agree": topics["agree"],
       "partition_only": silent[0], "partition_with_status_event": silent[1], "topic_disagreements": disagree[:20]}
(out / "oracle_summary.json").write_text(json.dumps(res, indent=1))
print(json.dumps(res, indent=1))
