"""Runs MDG's production over the repositories of dsm/sources.py.

Unmodified MDG code: ProduceModelSetupData and its services, the git adapter, the
manifest and Java import parser, the mandatory file and field checks, the graph
builder and the file store. Supplied here through MDG's ports: an in-memory
configuration management database and file-reading parsers in place of MDG's four
stand-in parsers. `endpoint_contracts` is the extension the paper argues for; it
reads what Model Setup Data does not carry today.
"""

from __future__ import annotations

import json
import re
import shutil
import time
from pathlib import Path

from mdg.adapters.model_setup_data.filesystem_model_setup_data_store import FilesystemModelSetupDataStore
from mdg.adapters.source_code.git_source_code_repository import GitSourceCodeRepository
from mdg.adapters.source_code.gmake_build_runner import GmakeBuildRunner
from mdg.adapters.source_code.mandatory_files import MandatoryFiles
from mdg.adapters.source_data.source_code_parser import SourceCodeParser
from mdg import MANDATORY_FIELD_RULES
from mdg.config import load
from mdg.domain.inventory import CandidateUnitVersion, SoftwareUnitVersion
from mdg.domain.project_context import PlatformRecord, ProjectRecord, VersionRecord
from mdg.domain.source_data import ConnectsTo, Network, Node, Topic
from mdg.domain.workspace import Workspace
from mdg.ports.ansible_repo_parser import IAnsibleRepoParser
from mdg.ports.config_management_repository import IConfigManagementRepository
from mdg.ports.message_file_parser import IMessageFileParser
from mdg.ports.system_repo_parser import ISystemRepoParser
from mdg.ports.type_support_parser import ITypeSupportParser
from mdg.services.acquire_project_context import AcquireProjectContext
from mdg.services.acquire_source_code import AcquireSourceCode
from mdg.services.build_software_unit_inventory import BuildSoftwareUnitInventory
from mdg.services.check_mandatory_fields import CheckMandatoryFields
from mdg.services.produce_model_setup_data import ProduceModelSetupData

from .sources import ANSIBLE, BASE, SYSTEM

P, L, V = "saag", "synthetic", "1.0.0"


class ConfigDb(IConfigManagementRepository):
    def __init__(self, units):
        self._units = [SoftwareUnitVersion(u, BASE) for u in units]

    def list_projects(self):
        return [ProjectRecord(P, P)]

    def list_platforms(self, project_id):
        return [PlatformRecord(L, P, L)]

    def list_versions(self, project_id, platform_id):
        return [VersionRecord(V, P, L, V, is_effective=True)]

    def list_unit_versions(self, project_id, platform_id, version_id):
        return list(self._units)

    def get_system_hierarchy(self, unit_name):
        return None


class SystemParser(ISystemRepoParser):
    def __init__(self, repo_dir, *_):
        self._rows = json.loads((repo_dir / "deployment.json").read_text())

    def get_app_node_relation(self):
        return [(r["app"], r["node"]) for r in self._rows]

    def get_app_role_relation(self):
        return {}

    def get_app_criticality_relation(self):
        return {}


class AnsibleParser(IAnsibleRepoParser):
    def __init__(self, repo_dir, *_):
        self._rows = json.loads((repo_dir / "inventory.json").read_text())

    def get_nodes(self):
        return [Node(r["name"], group="processors", hw=r["hw"]) for r in self._rows]

    def get_networks(self):
        return [Network("lan")]

    def get_connects_to(self):
        return [ConnectsTo(r["name"], "lan") for r in self._rows]


class TypeSupport(ITypeSupportParser):
    def __init__(self, run_dir):
        self._run_dir = run_dir

    def get_topic_list(self):
        return {Topic(t["name"], t["size"], t["durability"], t["reliability"], t["transport_priority"])
                for t in _type_support(self._run_dir)}


class NoMessages(IMessageFileParser):
    def __init__(self, run_dir):
        pass

    def get_message_list(self):
        return set()

    def get_message_relations(self):
        return []


def _type_support(run_dir: Path):
    for path in sorted(run_dir.glob("*/typesupport.json")):
        yield from json.loads(path.read_text())


def produce(repos: Path, units, candidates: dict[str, str], workspace: Path, run_id: str) -> dict:
    """One MDG run. Returns {msd, contracts, seconds, phases, errors, statuses}."""
    settings = load()
    files = MandatoryFiles(settings.mandatory_files.makefile_include_patterns)
    db, ws = ConfigDb(units), Workspace(workspace)
    service = ProduceModelSetupData(
        config_repo=db, acquire_context=AcquireProjectContext(db), build_inventory=BuildSoftwareUnitInventory(db),
        acquire_source_code=AcquireSourceCode(GitSourceCodeRepository(str(repos.parent), repos.name, "", "", files, SYSTEM)),
        system_repo_parser=SystemParser, ansible_repo_parser=AnsibleParser,
        source_code_parser=SourceCodeParser(settings.source_parser, files), type_support_parser=TypeSupport,
        message_file_parser=NoMessages, build_runner=GmakeBuildRunner(files),
        check_mandatory_fields=CheckMandatoryFields(MANDATORY_FIELD_RULES),
        store=FilesystemModelSetupDataStore(ws), workspace=ws, system_repo_name=SYSTEM, ansible_repo_name=ANSIBLE)
    phases: dict[str, float] = {}
    t0 = last = time.perf_counter()

    def progress(_percent, phase):
        nonlocal last
        now = time.perf_counter()
        phases[phase] = phases.get(phase, 0.0) + now - last
        last = now

    result = service.execute(P, L, V, run_id, candidates=[CandidateUnitVersion(u, v) for u, v in candidates.items()],
                             progress=progress)
    seconds = time.perf_counter() - t0
    run_dir = result.file.parent
    try:
        t1 = time.perf_counter()
        contracts = endpoint_contracts(run_dir)
        phases["contracts"] = time.perf_counter() - t1
        msd = json.loads(result.file.read_text())
    finally:
        shutil.rmtree(run_dir)
    return {"msd": msd, "contracts": contracts, "seconds": seconds, "phases": phases,
            "statuses": {u.unit_name: s.value for u, s in result.units}}


def endpoint_contracts(run_dir: Path) -> dict:
    """The extension: endpoint contracts, type identity, criticality and core demand."""
    return {
        "endpoints": {p.parent.name: json.loads(p.read_text()) for p in sorted(run_dir.glob("*/contracts.json"))},
        "topics": {t["name"]: {k: t[k] for k in ("type", "fields", "criticality")} for t in _type_support(run_dir)},
        "deployment": {r["app"]: r for r in json.loads((run_dir / SYSTEM / "deployment.json").read_text())}}


# Our mapping of MDG's provisional, QoS-derived topic criticality onto the rubric's levels.
DERIVED = {"minimal": "auxiliary", "low": "auxiliary", "medium": "mission", "high": "mission", "critical": "safety"}


def to_canonical(msd: dict, contracts: dict | None) -> dict:
    """Model Setup Data (+ the extension) -> the descriptor the gate checks.

    Relations, topics, nodes and libraries always come from the Model Setup Data
    graph; the extension only adds attributes to them."""
    g = msd["graph"]
    name = {x["id"]: x["name"] for k in ("nodes", "topics", "applications", "libraries") for x in g[k]}
    ext = contracts or {"endpoints": {}, "topics": {}, "deployment": {}}
    apps = {}
    for a in g["applications"]:
        d = ext["deployment"].get(a["name"], {})
        apps[a["name"]] = {"id": a["name"], "node": None, "cores": d.get("cores", 0), "core_mask": d.get("core_mask", []),
                           "publishes": [], "subscribes": [], "uses": []}
    for r in g["relationships"]["runs_on"]:
        apps[name[r["from"]]]["node"] = name[r["to"]]
    for r in g["relationships"]["uses"]:
        apps[name[r["from"]]]["uses"].append(name[r["to"]])
    for kind, side, role in (("publishes_to", "publishes", "pub"), ("subscribes_to", "subscribes", "sub")):
        for r in g["relationships"][kind]:
            app, topic = name[r["from"]], name[r["to"]]
            extra = ext["endpoints"].get(app, {}).get(f"{role}:{topic}", {})
            apps[app][side].append({"topic": topic, **extra})
    topics = []
    for t in g["topics"]:
        e = ext["topics"].get(t["name"])
        topics.append({"id": t["name"], "schema": e["type"], "fields": e["fields"], "criticality": e["criticality"]}
                      if e else {"id": t["name"], "criticality": DERIVED[t["criticality"]]})
    return {"nodes": [{"id": n["name"], "cpu_cores": int(re.search(r"/(\d+)c", n["hw"]).group(1))} for n in g["nodes"]],
            "topics": topics, "apps": list(apps.values()), "libraries": [{"id": x["name"]} for x in g["libraries"]]}


def normal(desc: dict) -> dict:
    """Order-free form for comparing the reconstructed descriptor with the injected one."""
    used = {e["topic"] for a in desc["apps"] for e in a["publishes"] + a["subscribes"]}
    return {
        "nodes": {n["id"]: n["cpu_cores"] for n in desc["nodes"]},
        "topics": {t["id"]: (t["schema"], t["fields"], t["criticality"]) for t in desc["topics"] if t["id"] in used},
        "apps": {a["id"]: (a["node"], a["cores"], a["core_mask"], sorted(a["uses"]),
                           {e["topic"]: e for e in a["publishes"]}, {e["topic"]: e for e in a["subscribes"]})
                 for a in desc["apps"]}}
