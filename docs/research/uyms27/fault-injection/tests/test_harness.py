"""Needs `mdg` importable (pip install -e ./mdg from the repository root)."""
import json
import logging
import random
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import model  # noqa: E402
import operators  # noqa: E402
import run  # noqa: E402
from dsm import production, sources  # noqa: E402
from gate.gate import audit, key  # noqa: E402
from gate.generate import PROFILES, generate  # noqa: E402

CONFIGS = [generate("tiny", s) for s in range(4)]
BENIGN = operators.BENIGN
FAULTS = run.FAULTS
MSD_VISIBLE = {"orphan_no_subscribers", "orphan_no_publishers", "dependency_cycle"}


@pytest.fixture(autouse=True)
def quiet():
    logging.disable(logging.CRITICAL)
    yield
    logging.disable(logging.NOTSET)


@pytest.mark.parametrize("profile", list(PROFILES))
def test_generated_configs_are_clean_and_deterministic(profile):
    desc = generate(profile, 0)
    assert audit(desc) == []
    assert desc == generate(profile, 0)


@pytest.mark.parametrize("op", FAULTS)
def test_fault_operators_match_the_catalog(op):
    for i, desc in enumerate(CONFIGS):
        before = json.dumps(desc)
        for v in range(10):
            res = operators.apply(op, desc, i * 100 + v)
            if res is None:
                continue
            mutated, exp = res
            viols = audit(mutated)
            hit = [x for x in viols if run.matches(x, exp)]
            assert hit and len(hit) == len(viols), (op, exp, viols)
            assert all(x["severity"] == exp.severity for x in hit)
            assert bool([x for x in audit(mutated, "msd") if run.matches(x, exp)]) == (op in MSD_VISIBLE)
        assert json.dumps(desc) == before


@pytest.mark.parametrize("op", BENIGN)
def test_benign_operators_are_not_flagged(op):
    for i, desc in enumerate(CONFIGS):
        for v in range(10):
            res = operators.apply(op, desc, i * 100 + v)
            assert res is None or audit(res[0]) == [], op


def ep(**kw):
    return {"reliability": "RELIABLE", "durability": "VOLATILE", "partition": [""], **kw}


@pytest.mark.parametrize("a,b,ok", [
    ([""], [""], True), (["A"], ["B"], False), (["A", "B"], ["B"], True), ([""], ["A"], False),
    (["AB"], ["A*"], True), (["A*"], ["A*"], False)])
def test_partition_rule(a, b, ok):
    assert model.partitions_match(ep(partition=a), ep(partition=b)) is ok


def test_request_offered_rule():
    assert model.incompatible_policies(ep(), ep()) == []
    assert model.incompatible_policies(ep(), ep(durability="TRANSIENT_LOCAL")) == ["DURABILITY"]
    assert model.incompatible_policies(ep(deadline_ms=200), ep(deadline_ms=20)) == ["DEADLINE"]
    assert model.incompatible_policies(ep(), ep(deadline_ms=20)) == ["DEADLINE"]
    assert model.incompatible_policies(ep(), ep(liveliness="MANUAL_BY_TOPIC")) == ["LIVELINESS"]


def test_delta_keeps_only_new_violations():
    debt, _ = operators.apply("partition_split", CONFIGS[0], 1)
    new, exp = operators.apply("core_overalloc", debt, 2)
    known = {key(v) for v in audit(debt)}
    assert [v["rule"] for v in audit(new) if key(v) not in known] == [exp.rule]


@pytest.fixture
def org(tmp_path):
    (tmp_path / "git" / "org").mkdir(parents=True)
    repos = sources.Repositories(tmp_path / "git" / "org", CONFIGS[0])
    return tmp_path, repos


def produce(org, candidates, run_id="r"):
    root, repos = org
    return production.produce(root / "git" / "org", list(repos.base), candidates, root / "ws", run_id)


def test_model_setup_data_reproduces_the_injected_descriptor(org):
    _, repos = org
    variants = [(op, operators.apply(op, CONFIGS[0], 3)) for op in ("partition_split", "core_overalloc", "dependency_cycle")]
    tags = [(repos.add(op, res[0]), res[0]) for op, res in variants]
    repos.write()
    for i, (candidates, desc) in enumerate([({}, CONFIGS[0]), *tags]):
        out = produce(org, candidates, f"r{i}")
        assert set(out["statuses"].values()) <= {"ok", "not_acquired"}
        assert production.normal(production.to_canonical(out["msd"], out["contracts"])) == production.normal(desc)


@pytest.mark.parametrize("fault,recorded", [("inaccessible", True), ("no_manifest", True), ("malformed_manifest", False)])
def test_what_mdg_records_about_an_acquisition_fault(org, fault, recorded):
    _, repos = org
    unit = random.Random(0).choice([a["id"] for a in CONFIGS[0]["apps"]])
    candidates = run._break(repos, fault, 0, 0, [unit])
    repos.write()
    out = produce(org, candidates)
    assert (out["statuses"][unit] != "ok") is recorded
    assert audit(production.to_canonical(out["msd"], out["contracts"])) != []


def test_worked_example():
    proc = subprocess.run([sys.executable, str(ROOT / "example/run.py")], capture_output=True, text=True)
    assert proc.returncode == 1 and '"severity": "S1"' in proc.stdout.splitlines()[-1]
    assert "aday, görünüm msd: çıkış 0, []" in proc.stdout
