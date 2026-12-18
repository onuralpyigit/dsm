🇹🇷 [Türkçe](0002-deployment-configuration-and-offline-delivery.tr.md)

# ADR-0002: Deployment, configuration and offline delivery

| Field | Value |
|---|---|
| Status | Accepted |
| Date | 2026-12-07 |
| Deciders | — |
| Consulted | — |
| Traces | DSM-MDG req 4; cross-cutting the deployment, configuration, offline delivery and logging of every component, and the one workspace root [ADR-0001 R4, R7](0001-component-architecture-and-integration.md); SDP §4, §5 ([ADR Roadmap §2](roadmap.md#2-adr-catalog)) |
| Settles | — |
| Decide by | 2026-09-07, Increment 0 ([ADR Roadmap §3](roadmap.md#3-decision-schedule)) |
| Supersedes | — |

<!-- The English file is the authoritative text; its Turkish translation is the sibling NNNN-title.tr.md, updated in the same pull request. Cite requirements as the SRS numbers them: DSM-MDG req 4, DSM-MDG req 2.1. -->

## Context and Problem Statement

The six components ship as one offline offering on a host where no package index, broker or
service registry is reachable at run time
([SDP §5](../../plan/SDP.md#5-technology-stack)).
[SDP §4](../../plan/SDP.md#4-project-structure) fixes six Python distributions, each with its
own wheelhouse, packed by `dev/bundle.sh` into a repository tarball, and
[SDP §5](../../plan/SDP.md#5-technology-stack) names a packaged `.ini` per component and
leaves how the host overrides it open. ADR-0001 deliberately left two things open: the process footprint its R7
permits, "where and how an operation runs is ADR-0002's and ADR-0006's decision"
([ADR-0001 R7](0001-component-architecture-and-integration.md)), and the one workspace root its R4
assumes, "a configuration row that belongs to ADR-0002". Neither is resolved in code today: each
component defaults its workspace under its own package directory and the configuration loader reads
only the packaged `.ini`, with no host layer.

**Question:** How is DSM installed, configured, started and logged on an offline target host, and how
do the six components agree on the workspace they share?

## Decision Drivers

* An offline target host: no package index, message broker, service registry or supervisor is
  reachable at run time ([SDP §5](../../plan/SDP.md#5-technology-stack)).
* One demonstrable system per increment on a clean installed system; Increment 0 must install offline
  from the wheelhouses and run each suite ([SDP §2](../../plan/SDP.md#2-incremental-development-plan)).
* Per-component distributions and wheelhouses, so a dependency added to every component is a delivery
  burden added to every component ([SDP §4](../../plan/SDP.md#4-project-structure); ADR-0001).
* The workspace shared by six components must resolve to one host-chosen root that survives
  reinstalls and holds the retained artefacts the traceability requirements ask for (ADR-0001 R4;
  DSM-MDG req 19; DSM-SMM req 15).
* Data-source settings are "user-definable and savable configuration information" (DSM-MDG req 4).
* Offline delivery must be reproducible: two packs of one commit must install the same versions.
* The execution model, its concurrency, and the operation, finding and provenance records are
  ADR-0006's, not this ADR's (ADR-0001 R7).

## Considered Options

* One system on one host: six offline wheel installs into one environment, a DSM-home configuration
  tree over packaged `.ini` defaults, one `dsm` command, one shared workspace root, per-component
  wheelhouses each with a frozen lock.
* One self-contained appliance image: a frozen installer with an embedded interpreter, everything
  baked in.
* Orchestrated per-component services: six systemd units or a compose file on the host, each with its
  own configuration, environment and store.
* Portable per-component bundles: each component ships its own virtualenv and its own workspace, with
  no shared root and no single command.

## Decision Outcome

Chosen option: "One system on one host", because it is the only option that keeps SDP §4's
per-component wheelhouses and SDP §5's packaged-`.ini`-plus-host-file configuration on an offline
single host, resolves ADR-0001's one shared workspace root as a single host-owned value that lives
outside the installed packages, starts the whole CSCI with the one `dsm` command Increment 0
demonstrates, and fixes the footprint ADR-0001 R7 permits without deciding the execution model that
belongs to ADR-0006.

### Rules

The rules are obligations on the DSM CSCI as delivered, not on any one component, and they hold
wherever the system runs.

* **R1 Offline offering.** The six distributions install offline into one Python environment as one
  CSCI offering, with no package index reached at install or run time. The development Docker Compose
  MySQL and Gitea are developer-machine stand-ins for the four external sources (DSM-MDG req 2, 4);
  they are not part of the delivered bundle, and the target host reaches its real sources.
* **R2 One install.** All six distributions install together, in dependency order, by one offline
  command that reads the wheelhouses. No component ships a dependency another component must fetch
  from an index ([SDP §4](../../plan/SDP.md#4-project-structure); ADR-0001).
* **R3 Frozen delivery.** `dev/bundle.sh` fills a per-component wheelhouse for the target platform
  (CPython 3.9, manylinux x86_64) and writes a hash-pinned requirements lock for that component into
  the wheelhouse. The offline install replays that lock with `--no-index`, so one pack installs the
  same versions every time and the wheel list a reviewer checks is the wheel list installed.
* **R4 DSM home.** The host's configuration lives under one directory, `$DSM_HOME`, taken from the
  environment, else `/etc/dsm`, else `~/.dsm`. It holds the shared `dsm.ini`, an optional
  `<component>.ini` override per component, and the workspace. It sits outside the installed packages,
  so a reinstall never moves a host setting or an artefact.
* **R5 Configuration layering.** A component's effective configuration is its packaged
  `<component>.ini`, overridden by `$DSM_HOME/dsm.ini`, overridden by `$DSM_HOME/<component>.ini`,
  lowest to highest; a missing file or option yields the layer below; it is read once per process.
  Credentials — the LDAP bind, database and repository passwords — are not stored in these files;
  keeping them is ADR-0004's decision.
* **R6 One workspace root.** `dsm.ini` names the single absolute workspace root every component reads,
  defaulting to `$DSM_HOME/workspace`; the artefact stores of ADR-0001 R4 hang off it (DSM-MDG req 19).
  A relative configured path resolves against the DSM home, never against a package directory. A
  component reaches another's artefacts only through that component's store port (ADR-0001 R4, R5),
  never by reaching into this root.
* **R7 One entry point.** The delivered system is started by the single `dsm` command, which serves the
  API on the configured host and port and owns the process tree of the production runs, so stopping it
  stops them (DSM-DVE req 6). How those runs execute, how many run at once, and where operation,
  finding and provenance records are kept is ADR-0006's, not this ADR's (ADR-0001 R7).
* **R8 Operational logging.** Logging is configured in one place per process: a console handler on the
  standard error of the DSM logger trees at the configured level, the root left above the application
  level so a third-party record is never created; each production run also writes a durable log into
  its own workspace run directory, beside the artefacts it explains. These are operator-facing logs;
  the operation, finding and provenance records are ADR-0006's.
* **R9 Source configuration is data.** A data source's type, name, access method, address and user
  (DSM-MDG req 4) are configuration the user sets through the interface or the override file. The same
  shape serves the development stand-ins and the target's real configuration-management database,
  source-code repository, network-topology source and directory service; only the addresses and the
  credentials differ.

**Table 1. Host concerns, where they live, and who decides their content**

| Concern | Lives under | Layered over / beside | Content decided by |
|---|---|---|---|
| packaged defaults | each wheel's `<component>.ini` | — | that component's ADR |
| shared workspace root | `$DSM_HOME/dsm.ini` | packaged `[workspace]` | this ADR (R6) |
| per-component override | `$DSM_HOME/<component>.ini` | packaged defaults | that component |
| data sources (DSM-MDG req 4) | `dsm.ini` / saved config | packaged defaults | ADR-0005 (the Model Setup Data they yield) |
| credentials | — (never in an `.ini`) | referenced by config | ADR-0004 |
| API bind, session, upload, log level | `<component>.ini [api]` | packaged defaults | ADR-0003 (the interface they serve) |
| wheelhouses and per-component lock | `dev/bundle.sh` → `<component>/wheelhouse` | `setup.py` | this ADR (R3) |
| execution, concurrency, records | — | — | ADR-0006 |

### Consequences

* Good, because artefacts and host settings sit outside `site-packages`, so a `pip` reinstall never
  moves them (R4, R6).
* Good, because the frozen lock makes Increment 0's "installs offline and runs its suite" reproducible
  and auditable (R3).
* Good, because the six components read one workspace root, which is the configuration row ADR-0001 R4
  required and deferred (R6).
* Good, because development and target share one configuration shape — only addresses and credentials
  differ — so a path proven against the Compose stand-ins is the path delivered (R9).
* Bad, because the DSM home is a single integration point: a wrong workspace row strands every
  component's artefacts, the very failure ADR-0001 feared, so the system must check the root and refuse
  to start on a bad one (R6).
* Bad, because a frozen lock turns every dependency bump into a re-pack of that component's wheelhouse
  (R3).
* Bad, because per-run logs under the workspace duplicate the console and grow with the runs; their
  retention joins ADR-0006's record retention (R8).
* Bad, because one command on one host is a single point of failure; no requirement asks for high
  availability, but Increments 8 and 9 must live with one process tree.
* Bad, because configuration is split across packaged defaults, `dsm.ini`, an override file and
  credentials held elsewhere, so a misconfiguration can be a precedence bug; the layered loader is the
  one place the effective answer is composed (R5).

**Follow-up work.** Each component complies from its next change: its configuration loader reads
through the layered rule of R5 and resolves the workspace root as the shared absolute root of R6, and
`dev/bundle.sh` writes the per-component lock of R3 and fills the wheelhouse of each distribution as
that distribution is created. Increment 0's acceptance criteria check this shape — every distribution
installs offline from its wheelhouse, every suite runs, and the development sources serve a selected
context — and Increment 0 closes on it.
[SDP §5](../../plan/SDP.md#5-technology-stack) stays a short list of general technology choices, so the
mechanics of R3–R6 are recorded here and not repeated there. This ADR settles no clause deferred to the
critical design phase, so nothing is marked settled in
[ADR Roadmap §4](roadmap.md#4-critical-design-phase-register).

### Confirmation

A start-up assertion that the workspace root is absolute, present and writable, and a review checklist
item on every pull request that adds configuration, a filesystem root, or a log sink:

* a new setting is read through the layered loader of R5, never by a direct file read;
* a component that needs a filesystem root reads the shared workspace root of R6, never its package
  directory;
* no credential is written to an `.ini` file (R5; ADR-0004);
* a new durable log is written under the run's own directory (R8);
* the offline install path of R1–R3 is exercised by Increment 0's Demo on a clean installed system.

## Pros and Cons of the Options

### One system on one host

Six offline wheel installs into one environment, a DSM-home configuration tree over packaged `.ini`
defaults, one `dsm` command, one shared workspace root, and a per-component wheelhouse each with a
frozen lock.

* Good, because it is what SDP §4 and §5 already describe, so the delivered system needs no new
  delivery or configuration mechanism beyond the workspace root, the lock and the host layer.
* Good, because every hand stays a file the operator can read, keep and replay under one root, which is
  how the traceability requirements are met after the producing run (ADR-0001 R4).
* Good, because the six suites stay independent (ADR-0001 R8) even though the six distributions install
  together.
* Neutral, because artefacts still need their own contract versions; a shared root is a location, not a
  version.
* Bad, because it is one host and one process tree, so it offers no independent scaling; that is a
  revisit condition, not a requirement today.

### One self-contained appliance image

A single installer with an embedded CPython interpreter and all dependencies frozen inside, so the
target needs neither a system Python nor pip.

* Good, because nothing about the host's Python matters and the interpreter version cannot drift — the
  3.9 pin of R3 holds by construction.
* Good, because one file is copied and one command unpacks; installation cannot miss a wheelhouse.
* Neutral, because the wheelhouses still exist at build time, just inside the image.
* Bad, because it forfeits SDP §4's per-component distributions and wheelhouses and the six independent
  suites ADR-0001 R8 keeps: the components stop being separately installable.
* Bad, because a single dependency CVE is re-shipped as a whole new image rather than re-packed for one
  component, heavier than R3's per-component lock.
* Bad, because the embedded interpreter is a second Python to keep patched on an offline host that
  cannot fetch updates.

### Orchestrated per-component services

Six long-running services, each a systemd unit or a compose service, each with its own configuration,
environment and store, reached over host-local endpoints.

* Good, because each component is placed, restarted and scaled on its own.
* Good, because process isolation per component is explicit.
* Bad, because it gains a supervisor and one availability dependency and one network edge per boundary
  on an offline host — the deployment model ADR-0001 already weighed and set aside, and a footprint
  question ADR-0001 and ADR-0006 own, not gained here.
* Bad, because the one workspace root of R6 becomes six stores, which is exactly the coupling ADR-0001
  R4 argues against.
* Bad, because authentication then applies across six service boundaries as well as the interface
  (DSM-DVE req 3), widening a requirement for no need.

### Portable per-component bundles

Each component ships its own virtualenv and its own workspace; there is no shared root and no single
command.

* Good, because each component is fully self-contained and movable on its own.
* Neutral, because offline delivery still works — six times over.
* Bad, because with no single entry point, Increment 0's one `dsm` demonstration has nothing to run.
* Bad, because the workspace fragments into six, so a Model Setup Data file MDG writes is not where SMM
  looks — the coupling ADR-0001 R4 removes.
* Bad, because a dependency shared by all six is delivered and versioned six times.

## More Information

* [ADR Roadmap](roadmap.md): §2 for this entry, §3 for the increment it is decided by, §5 for the
  requirements it traces; this ADR is cross-cutting and adds no §5 row, as §5 states.
* [SRS](../../requirements/SRS.md) DSM-MDG req 4 for the source configuration and DSM-MDG req
  2, 19 and DSM-SMM req 15 for the artefacts the workspace holds;
  [SDP](../../plan/SDP.md) §4 for the project structure and §5 for the technology stack these
  rules are written against.
* Related ADRs: ADR-0001, whose R4 workspace root and R7 footprint this completes; ADR-0004, which
  keeps the credentials this ADR references but never stores; ADR-0003, the API the entry point serves;
  ADR-0005, the Model Setup Data the configured sources yield; ADR-0006, execution, concurrency and
  records, which owns the operation, finding and provenance records and log retention.
* Revisit when DSM must run across more than one host or place a component on its own host, which moves
  R7's footprint and reopens ADR-0001 R7; when a package index or artifact repository becomes reachable
  at run time, which relaxes R1 and R3; when configuration must be managed centrally across many hosts,
  which outgrows the single `dsm.ini` of R4; when log volume forces rotation beyond the per-run files of
  R8; or when the target is not CPython 3.9 on manylinux x86_64, which changes the wheelhouse tags of R3.
