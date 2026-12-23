🇹🇷 [Türkçe](0001-component-architecture-and-integration.tr.md)

# ADR-0001: Component architecture and integration

| Field | Value |
|---|---|
| Status | Accepted |
| Date | 2026-12-07 |
| Deciders | — |
| Consulted | — |
| Traces | DSM-MDG req 1; DSM-SCG req 7; DSM-ADM req 2–3; DSM-SMM req 16–17; DSM-DVE req 1–2; cross-cutting every component boundary ([ADR Roadmap §5](roadmap.md#5-requirement-coverage)) |
| Settles | — |
| Decide by | 2026-09-07, Increment 0 ([ADR Roadmap §3](roadmap.md#3-decision-schedule)) |
| Supersedes | — |

<!-- The English file is the authoritative text; its Turkish translation is the sibling NNNN-title.tr.md, updated in the same pull request. Cite requirements as the SRS numbers them: DSM-MDG req 4, DSM-MDG req 2.1. -->

## Context and Problem Statement

The DSM CSCI is six components ([SRS Table 1](../../requirements/SRS.md)), delivered as one offline offering.
The SRS states each hand between them as a requirement — MDG produces data that can be
transferred to model construction (DSM-MDG req 1), SCG prepares synthetic data for transfer to
ADM (DSM-SCG req 7), ADM obtains its inputs from FDM and from SCG (DSM-ADM req 2–3), SMM makes
the Core System Model and the Analytical Evaluation Data bound to it available to DVE
(DSM-SMM req 16–17), and DVE interacts with four of the six components (DSM-DVE req 1–2) —
without saying how a component is structured inside or how a boundary is crossed. Every
increment from Increment 1 onwards builds on that answer.

**Question:** how is each component structured inside, and how do components hand data to one
another?

## Decision Drivers

* An offline target host: no package index, message broker, service registry or service mesh is
  reachable at run time ([SDP §5](../../plan/SDP.md#5-technology-stack)).
* One demonstrable system per increment, demonstrated on a clean installed system
  ([SDP §2](../../plan/SDP.md#2-incremental-development-plan)).
* Every artefact traceable to its project, platform and system version, and readable long after
  the run that produced it (DSM-MDG req 15, 20; DSM-SMM req 15; DSM-SCG req 5).
* Analytical Evaluation Data kept separable from the Core System Model (DSM-SMM req 13) and the
  model left unaltered by verification and analysis (DSM-DVE req 15).
* Six requirement sets that must each be testable without the other five components installed
  and without an external source reachable ([SDP §5](../../plan/SDP.md#5-technology-stack)).
* A boundary a build tool or the command line must be able to drive as well as the user
  interface, with runs independent of one another (DSM-DVE req 50, 54).
* One distribution and one offline wheelhouse per component
  ([SDP §4](../../plan/SDP.md#4-project-structure)), so a dependency added to every component is a
  delivery burden added to every component.

## Considered Options

* Layered components, one distribution each, integrated through façades and versioned artefacts.
* One monolithic build whose components are internal module boundaries.
* One service per component, every boundary a network API call.
* A shared kernel distribution plus a message broker carrying events between components.

## Decision Outcome

Chosen option: "Layered components, one distribution each, integrated through façades and
versioned artefacts", because it is the only option that keeps the per-component delivery of
SDP §4 and the six independent test suites on an offline single host, keeps every hand an
artefact an operator can read, keep and replay — which is what the traceability requirements ask
of them — and leaves process placement open while still naming exactly one contract per
boundary.

### Rules

The rules are obligations on the components of the CSCI, not on any one of them, and they hold
wherever a component runs.

* **R1 Layering.** Each component has four layers whose dependencies point inward: `adapters`
  implement `ports`, `services` depend on `ports` only, and `domain` depends on nothing outside
  itself. A composition root wires adapters to services, and no layer reaches outward
  ([SDP §4](../../plan/SDP.md#4-project-structure)).
* **R2 Public surface.** A component exposes one façade: its published operations, the contract
  types of what it publishes, and its configuration. Nothing outside a component imports its
  internals or constructs its objects; the composition root does.
* **R3 Contract ownership.** The producer of an artefact or of a read surface owns its contract —
  schema, types and declared failures — and every consumer takes it from the producer's façade.
  There is no shared contract package: a type two components need belongs to the one that
  produces it. Dependencies point downstream along the data flow, DVE may reach any component,
  and no dependency cycle is permitted.
* **R4 Artefact handoff.** Each downstream boundary hands off an artefact that is written once,
  never edited in place, and superseded by a new run rather than amended. The artefact is
  self-describing: it names its producer, the producing run, the project, platform and system
  version it belongs to, its production time, and the version of the contract it follows
  (DSM-MDG req 20; DSM-SMM req 15; DSM-SCG req 5; DSM-FDM req 3). It is stored under a workspace
  addressed by that context and that run, and a consumer reaches it only through the producer's
  store port, checking it against the contract — the context match included — before use
  (DSM-SMM req 3; DSM-FDM req 5; DSM-ADM req 5–6).
* **R5 Read surfaces.** What a consumer must read without a handoff is a read-only port on the
  producer, and that port is the only path to it: DVE reaches the Core System Model and the
  Analytical Evaluation Data bound to it through SMM's port (DSM-SMM req 16–17), never through
  SMM's storage. Verification and analysis write nothing to the model (DSM-DVE req 15),
  analytical data stays separable from it (DSM-SMM req 13), and a user's structural changes land
  on a working model derived from it (DSM-DVE req 17).
* **R6 Failure contract.** A failure crosses a boundary either as one of the producer's declared
  failure types or as an error record inside the artefact, carrying the reason, the source and
  the time the producer observed it (DSM-MDG req 13, 17, 19). The consumer translates what it
  receives into its own recorded or user-visible answer (DSM-DVE req 8, 47); it does not inspect
  the producer's internals to diagnose a failure.
* **R7 Placement.** The contract of a boundary is its façade and its artefact store, not a
  process. A published operation is stated as one call that takes serializable input and returns
  a result and progress, so the same boundary is satisfied in one process, in a process its
  caller spawns, or across a host-local boundary. Where and how an operation runs is ADR-0002's
  and ADR-0006's decision.
* **R8 Test boundary.** Each component's suite runs its own services against fakes of its own
  ports, with no other component installed and no external source reachable, so a failing suite
  names its own component.
* **R9 Naming.** "Component" means one of the six build components of SRS Table 1. The Computer
  Software Component of DSM-SMM req 6.4 is a *CSC node* in the model: a build component is never
  a node in the model it verifies.

**Table 1. Component boundaries**

| Boundary | Published by | Reached as | Contract owner | Content decided by |
|---|---|---|---|---|
| four external sources → MDG | external system | MDG adapter behind its port (DSM-MDG req 2) | MDG | ADR-0005 |
| MDG → SMM | Model Setup Data | artefact through MDG's store port (DSM-MDG req 20; DSM-SMM req 2) | MDG | ADR-0005 |
| SCG → ADM | synthetic data | artefact through SCG's store port (DSM-SCG req 7; DSM-ADM req 3) | SCG | ADR-0009 |
| FDM → ADM | System Field Records | artefact through FDM's store port (DSM-ADM req 2) | FDM | ADR-0010 |
| ADM → SMM | Analytical Evaluation Data | artefact through ADM's store port (DSM-ADM req 4; DSM-SMM req 10) | ADM | ADR-0010 |
| SMM → DVE | Core System Model with the data bound to it | read-only port on SMM (DSM-SMM req 16–17) | SMM | ADR-0007 |
| every component → DVE | published operations and configuration | the component's façade (DSM-DVE req 1–2) | that component | ADR-0003 |

### Consequences

* Good, because a component's internals are not a compatibility surface: with R1 and R2 kept, a
  component is replaceable behind its façade.
* Good, because every hand is a file an operator can read, keep and replay, which is how the
  traceability requirements are satisfied after the producing run has ended.
* Good, because the six suites stay independent, so an increment's failure names its own
  component.
* Good, because R7 leaves process placement, host layout and worker count free to change: the
  decisions of ADR-0002 and ADR-0006 never touch a boundary.
* Bad, because the components share one workspace, so the host must resolve one root for all six
  — a configuration row that belongs to ADR-0002.
* Bad, because a file is read long after it was written, so each artefact contract carries a
  version of its own, inside the artefact (R4).
* Bad, because producer-owns-contract makes a contract change a coordinated release of the
  producer and of every consumer that imports it (R3).
* Bad, because an artefact carries no notification: completion and status are another
  mechanism's job, which ADR-0006 owes to DSM-DVE req 6, 13–14 and 50.
* Bad, because R5 keeps SMM on DVE's critical path: with no model port, DVE has nothing to
  verify against.

**Follow-up work.** Each component complies from its first commit, and the Design paragraph of
its increment ([SDP §2](../../plan/SDP.md#2-incremental-development-plan)) is where compliance is
checked. If SDP §4's layout paragraph diverges from R1 and R2, SDP is corrected in the same pull
request as this ADR's acceptance. This ADR settles no clause deferred to the critical design
phase, so nothing is marked settled in [ADR Roadmap §4](roadmap.md#4-critical-design-phase-register).

### Confirmation

A review checklist item on every pull request that adds a cross-component import or a new
boundary:

* the import reaches only the other component's façade (R2);
* the dependency points downstream and creates no cycle (R3);
* each contract type sits with its producer (R3);
* a new artefact boundary is written and read through a store port, and the artefact names its
  context, producer, producing run and contract version (R4);
* a read surface is a port, never storage access (R5).

Increment 0's acceptance criteria close the same shape from the other side: each distribution named
in SDP §4 is created by the increment that first needs it, and from the moment it exists it installs
offline and runs its suite.

## Pros and Cons of the Options

### Layered components, one distribution each, integrated through façades and versioned artefacts

One distribution per component in the four layers of SDP §4, one façade as its only import
surface, artefact files downstream and a read-only port for whatever must be read live.

* Good, because each boundary has exactly one named contract and its producer owns it.
* Good, because offline delivery stays what SDP §5 describes: one wheelhouse per component and
  no broker, registry or supervisor to run on the target host.
* Good, because an artefact is retained evidence, readable by an operator and by a reviewer who
  was not present at the run.
* Neutral, because artefacts still need a version, and a version is a rule about content rather
  than a thing the filesystem gives you.
* Bad, because no boundary notifies: a consumer learns that a hand is complete by being told or
  by asking again (ADR-0006).

### One monolithic build whose components are internal module boundaries

The six components as six packages of one distribution, with every hand a function call.

* Good, because there is one build, one wheelhouse, and no serialization at a boundary.
* Neutral, because the six SRS components stay distinguishable as packages, so the requirement
  structure survives.
* Bad, because it forfeits the per-component distribution and wheelhouse of SDP §4 and the six
  independent suites R8 asks for.
* Bad, because an internal import is not a contract: nothing stops one component reading
  another's internals, so R3 has no surface to bind to.

### One service per component, every boundary a network API call

Six processes on six local endpoints, every hand a request and every read surface a route.

* Good, because each component can be placed, restarted and scaled on its own.
* Good, because a boundary is explicit and observable on the wire.
* Bad, because the offline host gains a supervisor, six ports and an availability dependency per
  edge, on top of the accessibility display DSM-DVE req 7 already owes the user.
* Bad, because the retained artefacts the traceability requirements depend on become responses:
  the file an operator can read is replaced by a call that has to succeed.
* Bad, because authentication and authorization then apply to six service boundaries as well as
  to the user interface, widening DSM-DVE req 3 for no requirement.

### A shared kernel plus a message broker

One common distribution holding the shared types and schemas, with events between components on
a broker.

* Good, because components need not know one another's façades, and a producer can reach several
  consumers with one publication.
* Neutral, because the workspace artefacts can still be written, by whichever component consumes
  the event.
* Bad, because a broker is a component no requirement asked for, and one more thing to deliver,
  configure and run on an offline host.
* Bad, because a shared kernel makes every component depend on a version no component owns,
  which is exactly the coupling R3 removes.
* Bad, because an event carries no retained record: the context and the evidence the requirements
  ask for still have to be written down somewhere.

## More Information

* [ADR Roadmap](roadmap.md): §2 for this entry, §3 for the increment it is decided by, §4 for
  the deferred clauses it does not settle, §5 for the requirements it traces.
* [SRS](../../requirements/SRS.md) §1–§6 for the traced requirements;
  [SDP](../../plan/SDP.md) §4 for the project structure and §5 for the technology stack these
  rules are written against.
* Related ADRs, cited by identifier until their files exist: ADR-0002, which owns the one
  workspace root R4 assumes; ADR-0003, the DVE side of the last row of Table 1; ADR-0005, the
  content of the Model Setup Data file; ADR-0006, execution, concurrency and records, which owes
  completion and status; ADR-0007, the graph schema, store and the model port of R5; ADR-0009,
  the content of synthetic data; ADR-0010, Analytical Evaluation Data and System Field Records.
* Revisit when a component must run on its own host or scale independently of the others, which
  moves R5's port across a boundary R7 already permits; when artefact volume or size at the
  capacity settled by DSM-FDM req 6 makes file handoff the bottleneck; when a seventh component
  appears, which reopens R3's no-shared-kernel rule; or when an external system must consume an
  artefact directly, which makes its producer publish the schema outside the DSM.
