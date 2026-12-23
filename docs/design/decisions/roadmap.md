🇹🇷 [Türkçe](roadmap.tr.md)

# Architecture Decision Record Roadmap

**Definition:** An Architecture Decision Record (ADR) is a short, versioned Markdown
document that captures one architecturally significant decision of the Digital System
Model (DSM): the problem it answers, the options weighed, the option chosen and its
consequences.

**Scope:** This roadmap plans the architecture decisions of the DSM Computer Software
Configuration Item (CSCI) against its requirement agreement,
[SRS.md](../../requirements/SRS.md), and its development plan, [SDP.md](../../plan/SDP.md):

* **§1, Conventions.** How ADRs are written, numbered and tracked.
* **§2, ADR Catalog.** Every planned ADR, the question it answers, the requirements it covers and when it is decided.
* **§3, Decision Schedule.** The SDP increment before which each ADR is accepted.
* **§4, Critical Design Phase Register.** Every SRS clause deferred "to the critical design phase" and the ADR that settles it.
* **§5, Requirement Coverage.** Every SRS requirement mapped to the ADRs that govern it.
* **§6, Maintaining This Roadmap.** How this document is kept current.

**Citation:** Requirements are cited as the SRS numbers them: `DSM-MDG req 4`, an item
of a requirement as `DSM-MDG req 2.1`, numbering restarting at 1 in each SRS section.

---

## 1. Conventions

* **Location and format:** each ADR is one file
  `docs/design/decisions/NNNN-kebab-case-title.md` written from the [template](template.md)
  in the MADR format. The English file is the authoritative text. Its Turkish translation,
  `NNNN-kebab-case-title.tr.md`, is written from the [Turkish template](template.tr.md) and
  added or updated in the same pull request as any change to the English file.
* **Numbering:** numbers are gapless and assigned in order. The eleven decisions of §2
  hold 0001–0011; a new decision takes the next free number (0012 onwards) and is added
  to this roadmap in the same pull request.
* **Identifiers:** ADRs use the component abbreviations of SRS Table 1 (`DSM-MDG`,
  `DSM-SCG`, `DSM-FDM`, `DSM-ADM`, `DSM-SMM`, `DSM-DVE`) and the citation rule above.
* **Options:** the choices listed in SDP §5 and any implementation already in a
  component package are weighed as candidate options in the ADR itself, not as settled
  decisions; a choice becomes normative only when its ADR is `Accepted`.
* **Status lifecycle:**

  | Status | Meaning |
  |---|---|
  | `Planned` | Listed in this roadmap; no file yet |
  | `Proposed` | ADR file open for review in a pull request |
  | `Accepted` | Approved; changed afterwards only by a superseding ADR |
  | `Rejected` | Reviewed and not adopted; the file is kept |
  | `Superseded by ADR-NNNN` | Replaced by a later ADR |

---

## 2. ADR Catalog

**Settles** names the SRS clauses deferred to the critical design phase that the ADR
closes (§4). **Decide by** is the date by which the ADR is accepted,
with the SDP increment that consumes it (§3). **Scope of work**, under each Question, lists the work the ADR covers.

**Table 1. ADR Catalog**

| ID | Title | Settles | Decide by | Status |
|---|---|---|---|---|
| [ADR-0001](0001-component-architecture-and-integration.md) | Component architecture and integration | — | 2026-09-07 (Increment 0) | Accepted |
| [ADR-0002](0002-deployment-configuration-and-offline-delivery.md) | Deployment, configuration and offline delivery | — | 2026-09-07 (Increment 0) | Accepted |
| ADR-0003 | Web API and user interface | — | 2026-12-31 (Increment 1) | Planned |
| ADR-0004 | Security: authentication, authorization and credentials | — | 2026-12-31 (Increment 8) | Planned |
| ADR-0005 | Model data acquisition and the Model Setup Data file | DSM-MDG req 3.1, 16 | 2026-12-31 (Increment 1) | Planned |
| ADR-0006 | Operations: execution, concurrency and records | DSM-SMM req 19 | 2026-12-31 (Increment 8) | Planned |
| ADR-0007 | System model: graph schema, graph store and working models | — | 2027-03-01 (Increment 2) | Planned |
| ADR-0008 | Verification rules and findings | DSM-DVE req 20, 22–26, 30, 42 | 2027-06-01 (Increment 3) | Planned |
| ADR-0009 | Simulation and behavioral analysis | DSM-SCG req 2 | 2027-09-01 (Increment 4) | Planned |
| ADR-0010 | Analytical Evaluation Data and field records | DSM-ADM req 4; DSM-FDM req 6 | 2027-09-01 (Increment 4) | Planned |
| ADR-0011 | Installation suitability evaluation, reports and automation | DSM-DVE req 49, 52 | 2027-12-01 (Increment 7) | Planned |

### ADR-0001: Component architecture and integration

| Component | Requirements |
|---|---|
| All | DSM-MDG req 1; DSM-SCG req 7; DSM-ADM req 2–3; DSM-SMM req 16–17; DSM-DVE req 1–2 |

**Question:** How is each component structured inside, and how do components hand data
to one another?

> **Scope of work**
>
> - Split the CSCI into six distributions, each with four inward-pointing layers (domain,
>   ports, services, adapters) wired by a composition root
> - Give each component one façade as its only import surface
> - Make the producer of each artefact or read surface own its contract, with dependencies
>   pointing downstream and no cycles
> - Hand data downstream as write-once, self-describing artefacts read through the
>   producer's store port
> - Expose the Core System Model to DVE only through a read-only SMM port
>   (DSM-SMM req 16–17)
> - Carry failures across boundaries as declared failure types or error records, and keep
>   each component's suite runnable against fakes of its own ports

**Settles:** —

**Decide by:** 2026-09-07 (Increment 0)

### ADR-0002: Deployment, configuration and offline delivery

| Component | Requirements |
|---|---|
| All | DSM-MDG req 4–5; SDP §4, §5 runtime and packaging |

**Question:** How is DSM installed, configured, run and logged on an offline target
host?

> **Scope of work**
>
> - Install the six distributions offline into one Python environment with one command
> - Freeze each wheelhouse with a hash-pinned lock written by `dev/bundle.sh`
> - Keep host settings under `$DSM_HOME`, layered over each component's packaged `.ini`
> - Resolve one shared workspace root that every component reads
> - Start the whole system with the single `dsm` command, with console and per-run logging
> - Treat data source settings as user-set configuration data (DSM-MDG req 4–5)

**Settles:** —

**Decide by:** 2026-09-07 (Increment 0)

### ADR-0003: Web API and user interface

| Component | Requirements |
|---|---|
| DSM-DVE | req 1–2, 4–5, 7, 9, 43 |

**Question:** Which web framework, API shape and front-end technology serve the DSM
user interface, including the node-relationship view?

> **Scope of work**
>
> - Record the selected web framework (Flask, SDP §5) and fix the API style, routes and
>   error responses
> - Define how DVE reaches each component's façade (DSM-DVE req 1–2)
> - Record the selected front-end technologies and the node-relationship view (AntV G6): search,
>   filter, zoom, pan, selection and attributes (DSM-DVE req 43)
> - Specify the context selection, Model Setup Data file list and source accessibility
>   screens (DSM-DVE req 4–5, 7)
> - Specify how the user starts and follows model creation (DSM-DVE req 9)
> - Fix the API bind, session and upload settings of `dve.ini [api]`

**Settles:** —

**Decide by:** 2026-12-31 (Increment 1)

**Current state (2026-12-24):** The technologies are selected and the development is built on
them: Flask with a JSON API under `/api`, Flask-WTF, AntV G6 for the node-relationship view and
Three.js for the 3D ship view ([SDP §5](../../plan/SDP.md#5-technology-stack)). The ADR records
these selections.

### ADR-0004: Security: authentication, authorization and credentials

| Component | Requirements |
|---|---|
| DSM-DVE | req 3 |
| DSM-MDG | req 4–5 |

**Question:** How are users authenticated against LDAP, what authorizations do they
hold, how are sessions protected, and how are data source credentials kept?

> **Scope of work**
>
> - Replace the fixed development user set with authentication against the defined LDAP
>   directory service (DSM-DVE req 3)
> - Define the roles and authorizations and enforce them at every UI, API and
>   command-line entry point
> - Decide session protection: cookie settings, timeout and request forgery protection
> - Decide how automation clients (command line, Jenkins) authenticate
> - Decide where data source credentials are kept, never in an `.ini` file
>   (DSM-MDG req 4–5; ADR-0002 R5)

**Settles:** —

**Decide by:** 2026-12-31 (Increment 8)

**Implementation:** Increment 8, the last increment with development work. Until then the
fixed development user set stays in use.

### ADR-0005: Model data acquisition and the Model Setup Data file

| Component | Requirements |
|---|---|
| DSM-MDG | req 1–20 |
| DSM-SMM | req 2–3 |
| DSM-DVE | req 4–8 |

**Question:** How does MDG reach its four external sources, obtain the network topology,
decide which files are mandatory, and what is the content of the Model Setup Data
file?

> **Scope of work**
>
> - Settle which files of the Ansible repository the network topology is read from and how,
>   replacing the stand-in parser, and the format of the topology file the user uploads
>   (DSM-MDG req 3)
> - Settle the mandatory file set of the source code repository (DSM-MDG req 16); the
>   code provisionally requires a `Makefile` and a topic manifest per unit. The pull request
>   that accepts this ADR lists the decided files in DSM-MDG req 16
> - Define access to all four external sources, the package repository included
>   (DSM-MDG req 2)
> - Define how source configuration is saved (DSM-MDG req 5)
> - Fix the content, schema and contract version of the Model Setup Data file and the
>   mandatory-field check over every record type (DSM-MDG req 18, 20; DSM-SMM req 2–3)
> - Define the error, missing-data and file records (DSM-MDG req 13, 15, 17, 19)

**Settles:** DSM-MDG req 3.1, DSM-MDG req 16

**Decide by:** 2026-12-31 (Increment 1)

**Current state (2026-12-24):** Development was carried out to meet the requirements of this
ADR, and MDG produces the Model Setup Data file. The ADR records that implementation and decides
the points [STATUS.md](../../requirements/STATUS.md) still lists as open: DSM-MDG req 2–5, 13,
15, 17–18, 20 and DSM-DVE req 7.

### ADR-0006: Operations: execution, concurrency and records

| Component | Requirements |
|---|---|
| DSM-SMM | req 18–20 |
| DSM-DVE | req 6, 8, 13–14, 47–48, 50, 54 |

**Question:** How do long-running operations run, how many run at once, how are they
isolated from one another, and where are operation, finding and provenance records
kept?

> **Scope of work**
>
> - Decide how long-running operations execute under the `dsm` process tree
> - Settle the number of concurrent users and how their operations are isolated
>   (DSM-SMM req 19)
> - Define operation identifiers, the status lifecycle and how the UI and automation
>   clients read status (DSM-DVE req 6, 13–14, 50, 54)
> - Define where operation, error, finding and provenance records are kept and for how
>   long (DSM-DVE req 47–48), with the log retention ADR-0002 R8 leaves open

**Settles:** DSM-SMM req 19

**Decide by:** 2026-12-31 (Increment 8)

**Implementation:** Increment 8, the last increment with development work. Until then
operations run on the provisional design of the increment that delivers them.

### ADR-0007: System model: graph schema, graph store and working models

| Component | Requirements |
|---|---|
| DSM-SMM | req 1, 4–9, 15–20 |
| DSM-DVE | req 9, 15, 17, 43 |

**Question:** What node and relationship schema represents the Core System Model, which
store holds it, and how are process-specific models and user-edited working models
derived from it without altering it?

> **Scope of work**
>
> - Define the node schema for the twelve entity types and the relationship schema for
>   the six relationship types (DSM-SMM req 6–7)
> - Define CPU allocation, operating system settings and runtime configurations as
>   queryable attributes (DSM-SMM req 8)
> - Choose the graph store and the read-only model port, with integrity under concurrent
>   read/write (DSM-SMM req 18)
> - Define the model record: source file, creation time, context and status
>   (DSM-SMM req 15)
> - Define how process-specific models and user working models derive from the Core
>   System Model without altering it (DSM-SMM req 20; DSM-DVE req 15, 17)
> - Define the query surface behind search and filter (DSM-DVE req 43)

**Settles:** —

**Decide by:** 2027-03-01 (Increment 2)

### ADR-0008: Verification rules and findings

| Component | Requirements |
|---|---|
| DSM-DVE | req 18–30, 42, 44–47 |

**Question:** How are verification rules expressed, versioned, approved and run against
the Core System Model, and how are findings classified and recorded?

> **Scope of work**
>
> - Choose how rules are expressed and run against the Core System Model or a working
>   model
> - Define rule versioning and the approval workflow
> - Bring each rule family to approval: QoS, communication, load balancing, CPU
>   allocation, OS settings, memory, architecture and classification
>   (DSM-DVE req 20, 22–26, 30, 42)
> - Cover the fixed checks: publisher/consumer matches, contention, circular dependencies
>   and broken relationships (DSM-DVE req 21, 27–29)
> - Define the finding record, severity scale, cause-and-effect links, sorting and
>   filtering (DSM-DVE req 44–46)
> - Define the conforming/non-conforming result and the interrupted-operation record
>   (DSM-DVE req 42, 47)

**Settles:** DSM-DVE req 20, 22–26, 30, 42, each through its approved rule family (§4)

**Decide by:** 2027-06-01 (Increment 3)

### ADR-0009: Simulation and behavioral analysis

| Component | Requirements |
|---|---|
| DSM-SCG | req 1–6 |
| DSM-DVE | req 10–14, 31–41, 48 |

**Question:** Which simulation processes does the synthetic data feed, how is synthetic
data generated, and how are propagation, traffic and architectural drift computed on
the model?

> **Scope of work**
>
> - Settle the system-wide simulation processes the synthetic data feeds (DSM-SCG req 2)
> - Define the scenario inputs and how schema-conforming synthetic data is generated and
>   recorded (DSM-SCG req 3–6; DSM-DVE req 12, 48)
> - Define the propagation analysis for inactive entities, faults, load, interruption and
>   bandwidth, with its propagation path (DSM-DVE req 33, 35)
> - Define the traffic and message flow analyses and the summary indicators
>   (DSM-DVE req 32, 34, 36, 41)
> - Define the field-data analyses and architectural drift detection
>   (DSM-DVE req 37–40)

**Settles:** DSM-SCG req 2

**Decide by:** 2027-09-01 (Increment 4)

### ADR-0010: Analytical Evaluation Data and field records

| Component | Requirements |
|---|---|
| DSM-FDM | req 1–6 |
| DSM-ADM | req 1–6 |
| DSM-SMM | req 10–14 |
| DSM-SCG | req 4, 7 |
| DSM-DVE | req 10–14, 16 |

**Question:** What are the format and content of the Analytical Evaluation Data, how is
it bound to the Core System Model while kept separable from it, and how are System
Field Records uploaded, stored and sized?

> **Scope of work**
>
> - Settle the format and content of the Analytical Evaluation Data for the synthetic and
>   field paths (DSM-ADM req 4)
> - Define how ADM takes in System Field Records and synthetic data and reports malformed
>   input (DSM-ADM req 2–3, 5–6)
> - Define how SMM binds the data to nodes and relationships, keeps it separable,
>   preserves its source and reports unmatched records (DSM-SMM req 10–14)
> - Define the upload, recording, listing and search of System Field Records
>   (DSM-FDM req 1–5)
> - Settle the disk capacity of the FDM storage hardware (DSM-FDM req 6)

**Settles:** DSM-ADM req 4, DSM-FDM req 6

**Decide by:** 2027-09-01 (Increment 4)

### ADR-0011: Installation suitability evaluation, reports and automation

| Component | Requirements |
|---|---|
| DSM-DVE | req 49–54 |

**Question:** How are control rules scored and classified, how does a critical or
blocking finding override the score, in which format are reports exported, and what
contract do the command line and automation clients use?

> **Scope of work**
>
> - Define the evaluation profile under the four evaluation headings (DSM-DVE req 51)
> - Settle the conformance categories, weights and scoring method of the control rules
>   (DSM-DVE req 52)
> - Define the blocking override: a critical or blocking finding makes the result
>   non-conforming at any score (DSM-DVE req 53)
> - Settle the exportable report format and its summary and detailed content
>   (DSM-DVE req 49)
> - Define the command-line and build-tool contract: submission, status, per-unit
>   machine-readable result and the pipeline-blocking decision (DSM-DVE req 50, 54)

**Settles:** DSM-DVE req 49, DSM-DVE req 52

**Decide by:** 2027-12-01 (Increment 7)

---

## 3. Decision Schedule

The ADRs are decided between September 2026 and December 2027, each by its own date.
The SDP increment that consumes an ADR works on provisional design, weighed as an
option in the ADR (§1), until the ADR is `Accepted`; that work is then brought into
line with the decision. Increment start dates are those of SDP Table 3.

**Table 2. Decision Schedule**

| ADR group | Decide by | Consuming increment | Increment start |
|---|---|---|---|
| ADR-0001, ADR-0002 | 2026-09-07 | 0 — Project Scaffolding | 2026-07-06 |
| ADR-0003, ADR-0005 | 2026-12-31 | 1 — Model Setup Data Generation | 2026-07-20 |
| ADR-0004, ADR-0006 | 2026-12-31 | 8 — Integration Hardening & Capacity Verification | 2027-10-11 |
| ADR-0007 | 2027-03-01 | 2 — Core System Model Construction | 2026-09-07 |
| ADR-0008 | 2027-06-01 | 3 — Structural Design Verification | 2026-11-09 |
| ADR-0009, ADR-0010 | 2027-09-01 | 4 — Synthetic Data Pipeline | 2027-01-25 |
| ADR-0011 | 2027-12-01 | 7 — Installation Suitability Evaluation | 2027-08-16 |

Increments 5 and 6 consume no new ADR. A decision raised during Increments 8–10
(from 2027-10-11) takes the next free number (§6).

ADR-0004 and ADR-0006 are decided with ADR-0003 and ADR-0005 but implemented in Increment 8.
The earlier increments that touch their requirements keep their provisional design, and
Increment 8 brings that work into line with the two decisions.

**Rescheduled (2026-12-24):** the decision date of ADR-0003, ADR-0004, ADR-0005 and ADR-0006
moved from 2026-12-07 to 2026-12-31.

**Figure 1. ADR Decisions on the DSM Development Schedule**

```mermaid
%%{init: { 'themeVariables': { 'excludeBkgColor': 'rgba(128,128,128,0.08)' } } }%%
gantt
    title ADR Decisions on the DSM Development Schedule
    dateFormat YYYY-MM-DD
    axisFormat %b %Y
    excludes weekends

    section Increments
    0 Project Scaffolding                 :inc0, 2026-07-06, 2026-07-17
    1 Model Setup Data Generation         :inc1, 2026-07-20, 2026-09-04
    2 Core System Model Construction      :inc2, 2026-09-07, 2026-11-06
    3 Structural Design Verification      :inc3, 2026-11-09, 2027-01-22
    4 Synthetic Data Pipeline             :inc4, 2027-01-25, 2027-03-12
    5 Field Data Pipeline                 :inc5, 2027-03-15, 2027-05-14
    6 Behavioral Design Analysis          :inc6, 2027-05-17, 2027-08-13
    7 Installation Suitability Evaluation :inc7, 2027-08-16, 2027-10-08
    8–10 Hardening, Pilot, Acceptance     :inc8, 2027-10-11, 2028-06-30

    section ADR decisions
    ADR-0001, 0002                        :milestone, 2026-09-07, 0d
    ADR-0003 to 0006                      :milestone, 2026-12-31, 0d
    ADR-0007                              :milestone, 2027-03-01, 0d
    ADR-0008                              :milestone, 2027-06-01, 0d
    ADR-0009, 0010                        :milestone, 2027-09-01, 0d
    ADR-0011                              :milestone, 2027-12-01, 0d
```

---

## 4. Critical Design Phase Register

The SRS defers fourteen clauses "to the critical design phase". DSM-MDG req 3.1 and 16 no
longer carry that wording, but their details still await ADR-0005, so the table keeps all sixteen.
For each clause it gives the SDP increment in which it is settled (the increment's Design
paragraph) and the ADR that settles it. It is the same list SDP Increment 10 closes at acceptance.

**Table 3. Critical Design Phase Register**

| Clause | What the SRS defers | Settled in | Settled by |
|---|---|---|---|
| DSM-MDG req 3.1 | Files and method of the automatic network topology acquisition from the Ansible repository | Increment 1 | ADR-0005 |
| DSM-MDG req 16 | Files mandatory to obtain from the source code repository | Increment 1 | ADR-0005 |
| DSM-SMM req 19 | Number of users whose operations run concurrently and independently | Increment 2 | ADR-0006 |
| DSM-DVE req 20 | Topic QoS conformance rules (Durability, Reliability, Lifespan, Transport Priority) | Increment 3 | ADR-0008, QoS rule family |
| DSM-DVE req 22 | Communication services subject to external-to-middleware consistency verification | Increment 3 | ADR-0008, communication rule family |
| DSM-DVE req 23 | Load balancing rules for software units across Operator Console and Processor Units | Increment 3 | ADR-0008, load balancing rule family |
| DSM-DVE req 24 | Processor core allocation rules | Increment 3 | ADR-0008, CPU allocation rule family |
| DSM-DVE req 25 | Operating system settings rules | Increment 3 | ADR-0008, OS settings rule family |
| DSM-DVE req 26 | Runtime environment memory allocation rules | Increment 3 | ADR-0008, memory rule family |
| DSM-DVE req 30 | Architectural rules for design-pattern violation detection | Increment 3 | ADR-0008, architecture rule family |
| DSM-DVE req 42 | Rules and metrics of the conforming / non-conforming classification | Increment 3 | ADR-0008, classification rule family |
| DSM-SCG req 2 | System-wide simulation processes fed by the synthetic data | Increment 4 | ADR-0009 |
| DSM-ADM req 4 | Format and content of the Analytical Evaluation Data | Increment 4 (synthetic path), closed in Increment 5 | ADR-0010 |
| DSM-FDM req 6 | Disk capacity of the Field Data Manager storage hardware | Increment 5 | ADR-0010 |
| DSM-DVE req 49 | Exportable report file format | Increment 7 | ADR-0011 |
| DSM-DVE req 52 | Conformance categories, classification and scoring method of the control rules | Increment 7 | ADR-0011 |

**Resolution rule:**
- A clause is settled when the ADR in *Settled by* is `Accepted`.
- DSM-DVE req 20, 22–26, 30 and 42 are settled only when ADR-0008 is `Accepted` **and**
  the named rule family in its catalog is approved, with rules covering the whole
  clause.
- A clause not settled by its increment is carried with a recorded reason, as the SDP
  acceptance criteria allow, and stays in this table until settled.
- A clause whose ADR is decided (§3) after its *Settled in* increment ends is carried by
  that increment, with the ADR's decision date as the recorded reason.

---

## 5. Requirement Coverage

Each of the 113 SRS requirements appears in exactly one row, mapped to its primary
governing ADRs. Cross-cutting traces, such as ADR-0001 over every component boundary
or ADR-0006 over every long-running operation, are stated in each ADR's own header.

**Table 4. SRS Requirements → ADR**

| Component | Requirements | ADRs |
|---|---|---|
| DSM-MDG | req 1 | 0001, 0005 |
| DSM-MDG | req 2–3, 6–20 | 0005 |
| DSM-MDG | req 4–5 | 0004, 0005 |
| DSM-SCG | req 1–3, 5–6 | 0009 |
| DSM-SCG | req 4 | 0009, 0010 |
| DSM-SCG | req 7 | 0001, 0010 |
| DSM-FDM | req 1–6 | 0010 |
| DSM-ADM | req 1, 4–6 | 0010 |
| DSM-ADM | req 2–3 | 0001, 0010 |
| DSM-SMM | req 1, 4–9, 15 | 0007 |
| DSM-SMM | req 2–3 | 0005, 0007 |
| DSM-SMM | req 10–14 | 0010 |
| DSM-SMM | req 16–17 | 0001, 0007 |
| DSM-SMM | req 18–20 | 0006, 0007 |
| DSM-DVE | req 1–2 | 0001, 0003 |
| DSM-DVE | req 3 | 0004 |
| DSM-DVE | req 4–5, 7 | 0003, 0005 |
| DSM-DVE | req 6, 8 | 0005, 0006 |
| DSM-DVE | req 9, 43 | 0003, 0007 |
| DSM-DVE | req 10–12 | 0009, 0010 |
| DSM-DVE | req 13–14 | 0006, 0009, 0010 |
| DSM-DVE | req 15, 17 | 0007 |
| DSM-DVE | req 16 | 0010 |
| DSM-DVE | req 18–30, 42, 44–46 | 0008 |
| DSM-DVE | req 31–41 | 0009 |
| DSM-DVE | req 47 | 0006, 0008 |
| DSM-DVE | req 48 | 0006, 0009 |
| DSM-DVE | req 49, 51–53 | 0011 |
| DSM-DVE | req 50, 54 | 0006, 0011 |

The SRS states no separate non-functional chapter; non-functional decisions trace to the
requirements that carry the need: security to DSM-DVE req 3 and DSM-MDG req 4–5,
concurrency to DSM-SMM req 18–19 and DSM-DVE req 50, 54, capacity to DSM-FDM req 6.

---

## 6. Maintaining This Roadmap

1. The pull request that opens, accepts, rejects or supersedes an ADR updates its
   **Status** in Table 1, which is where the progress of every decision is recorded,
   and links the ADR ID to its file.
2. The pull request that accepts an ADR (or approves an ADR-0008 rule family) marks the
   clauses it settles in Table 3; the SDP increment's acceptance criterion "settled or
   carried with a recorded reason" is checked against that table.
3. A decision that emerges during implementation takes the next free number and is added
   to §2, §3 and §5, and to §4 if it settles a deferred clause, in the same pull request.
4. When the SRS or SDP changes a requirement number, a deferred clause or an increment
   date, this roadmap is updated in the same pull request.
