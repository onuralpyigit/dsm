"""Canonical descriptor -> the source repositories MDG reads, as local git repositories.

One bare repository per software unit, plus the system and the ansible repository.
Version 1.0.0 is the clean configuration; every variant is one more tag on the
units it changes, so MDG acquires it as a candidate version (SRS DSM-MDG req 12).

Files marked (MDG) are read by unmodified MDG code. The others are formats of this
experiment: MDG's own parsers for them are stand-ins today (STATUS.md).

  <unit>/Makefile, src/<unit>.xml, src/Main.java   (MDG) mandatory files, roles, imports
  <unit>/typesupport.json     topics the unit has type support for, topic-level QoS;
                              type name, fields and criticality (extension)
  <unit>/contracts.json       endpoint-level QoS, partition, type name, fields (extension)
  system_repo/deployment.json application -> node; core demand and masks (extension)
  ansible_repo/inventory.json node -> hardware
"""

from __future__ import annotations

import json
import subprocess
import zlib
from pathlib import Path
from xml.sax.saxutils import quoteattr

import model

BASE = "1.0.0"
SYSTEM, ANSIBLE = "system_repo", "ansible_repo"
CONTRACT_KEYS = ("reliability", "durability", "partition", "deadline_ms", "latency_budget_ms",
                 "liveliness", "lease_ms", "schema", "fields")
MAKEFILE = "include include/Makefile_java.mk\n"


def topic_profiles(desc: dict) -> dict[str, dict[str, str]]:
    """topic -> its topic-level QoS: the strongest level its writers offer."""
    pubs, _ = model.endpoints(desc)
    return {t: {"durability": max((e["durability"] for _, e in eps), key=model.DURABILITY.index),
                "reliability": max((e["reliability"] for _, e in eps), key=model.RELIABILITY.index)}
            for t, eps in pubs.items()}


def files_of(desc: dict, profiles: dict) -> dict[str, dict[str, str]]:
    """repository name -> {path: content}. `profiles` is the topic-level QoS of the
    clean configuration: an endpoint-level change does not rewrite it."""
    topics = model.index(desc)["topics"]
    pubs, subs = model.endpoints(desc)
    support = {}
    for tid, t in topics.items():
        if pubs.get(tid) or subs.get(tid):
            support[tid] = {
                "name": tid, "size": 64 + zlib.crc32(tid.encode()) % 8000,
                **profiles[tid],
                "transport_priority": ("LOW", "MEDIUM", "HIGH")[zlib.crc32(tid.encode()) % 3],
                "type": t["schema"], "fields": t["fields"], "criticality": t["criticality"]}
    repos = {}
    for a in desc["apps"]:
        roles: dict[str, str] = {}
        contracts = {}
        for side, role in (("publishes", "pub"), ("subscribes", "sub")):
            for e in a[side]:
                roles[e["topic"]] = "pubsub" if e["topic"] in roles else role
                contracts[f"{role}:{e['topic']}"] = {k: e[k] for k in CONTRACT_KEYS if k in e}
        manifest = "".join(f"  <topic name={quoteattr(t)} role=\"{r}\"/>\n" for t, r in sorted(roles.items()))
        imports = "".join(f"import a.b.c.{lib}.Utils;\n" for lib in a["uses"])
        repos[a["id"]] = {
            "Makefile": MAKEFILE,
            f"src/{a['id']}.xml": f"<unit>\n{manifest}</unit>\n",
            "src/Main.java": f"package a.b.c.{a['id']};\n\n{imports}\npublic class Main {{\n}}\n",
            "typesupport.json": json.dumps([support[t] for t in sorted(roles)]),
            "contracts.json": json.dumps(contracts, sort_keys=True)}
    repos[SYSTEM] = {"deployment.json": json.dumps(
        [{"app": a["id"], "node": a["node"], "cores": a["cores"], "core_mask": a["core_mask"]} for a in desc["apps"]])}
    repos[ANSIBLE] = {"inventory.json": json.dumps(
        [{"name": n["id"], "hw": f"x86-64/{n['cpu_cores']}c"} for n in desc["nodes"]])}
    return repos


class Repositories:
    """Collects versions of every repository, then writes them with git fast-import."""

    def __init__(self, root: Path, clean: dict):
        self.root = Path(root)
        self.profiles = topic_profiles(clean)
        self.base = files_of(clean, self.profiles)
        self.versions = {u: {BASE: f} for u, f in self.base.items()}

    def add(self, tag: str, desc: dict) -> dict[str, str]:
        """Tags the units `desc` changes; returns {unit: version}, the candidates."""
        return self.add_files(tag, {u: f for u, f in files_of(desc, self.profiles).items() if f != self.base[u]})

    def add_files(self, tag: str, changed: dict[str, dict[str, str]]) -> dict[str, str]:
        for unit, files in changed.items():
            self.versions[unit][tag] = files
        return dict.fromkeys(changed, tag)

    def write(self) -> None:
        for unit, versions in self.versions.items():
            repo = self.root / f"{unit}.git"
            subprocess.run(["git", "init", "-q", "--bare", "--template=", "-b", "main", str(repo)], check=True)
            stream = bytearray()
            for tag, files in versions.items():
                stream += (f"commit refs/tags/{tag}\ncommitter saag <saag@example.invalid> 0 +0000\n"
                           f"data {len(tag)}\n{tag}\ndeleteall\n").encode()
                for path, content in files.items():
                    data = content.encode()
                    stream += f"M 644 inline {path}\ndata {len(data)}\n".encode() + data + b"\n"
            stream += b"reset refs/heads/main\nfrom refs/tags/1.0.0\n\n"
            subprocess.run(["git", "-C", str(repo), "fast-import", "--quiet"], input=bytes(stream), check=True)
