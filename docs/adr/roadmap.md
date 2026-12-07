# Architecture Decision Record Roadmap (ADR Roadmap)

**Definition:** An Architecture Decision Record (ADR) is a short, versioned Markdown
document that captures one architecturally significant decision of the Digital System
Model (DSM): the problem it answers, the options weighed, the option chosen and its
consequences.

**Scope:** This roadmap plans the architecture decisions of the DSM Computer Software
Configuration Item (CSCI) against its requirement agreement, [SRS.md](../SRS.md), and its
development plan, [SDP.md](../SDP.md):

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

* **Location and format:** each ADR is one file `docs/adr/NNNN-kebab-case-title.md`
  written from the [template](template.md) in the MADR format, in English.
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
closes (§4). **Decide by** is the SDP increment before whose start the ADR is
accepted (§3).

**Table 1. ADR Catalog**

| ID | Title | Settles | Decide by | Status |
|---|---|---|---|---|
| [ADR-0001](0001-component-architecture-and-integration.md) | Component architecture and integration | — | Increment 0 | Proposed |
| [ADR-0002](0002-deployment-configuration-and-offline-delivery.md) | Deployment, configuration and offline delivery | — | Increment 0 | Proposed |
| ADR-0003 | Web API and user interface | DSM-DVE req 7 | Increment 1 | Planned |
| ADR-0004 | Security: authentication, authorization and credentials | DSM-DVE req 3 | Increment 1 | Planned |
| ADR-0005 | Model data acquisition and the Model Setup Data file | DSM-MDG req 3.1, 15 | Increment 1 | Planned |
| ADR-0006 | Operations: execution, concurrency and records | DSM-SMM req 19 | Increment 1 | Planned |
| ADR-0007 | System model: graph schema, graph store and working models | — | Increment 2 | Planned |
| ADR-0008 | Verification rules and findings | DSM-DVE req 20, 22–27, 30, 42 | Increment 3 | Planned |
| ADR-0009 | Analytical Evaluation Data and field records | DSM-ADM req 4; DSM-FDM req 6 | Increment 4 | Planned |
| ADR-0010 | Simulation and behavioral analysis | DSM-SCG req 2 | Increment 4 | Planned |
| ADR-0011 | Installation suitability evaluation, reports and automation | DSM-DVE req 49, 52, 54 | Increment 7 | Planned |

### ADR-0001: Component architecture and integration

| Component | Requirements |
|---|---|
| All | DSM-MDG req 1; DSM-SCG req 7; DSM-ADM req 2–3; DSM-SMM req 16–17; DSM-DVE req 1–2 |

**Question:** How is each component structured inside, and how do components hand data
to one another?

**Settles:** —

**Decide by:** Increment 0

### ADR-0002: Deployment, configuration and offline delivery

| Component | Requirements |
|---|---|
| All | DSM-MDG req 4; SDP §4, §5 runtime and packaging |

**Question:** How is DSM installed, configured, run and logged on an offline target
host?

**Settles:** —

**Decide by:** Increment 0

### ADR-0003: Web API and user interface

| Component | Requirements |
|---|---|
| DSM-DVE | req 1–2, 4–5, 7, 9, 43, 55 |

**Question:** Which web framework, API shape and front-end technology serve the DSM
user interface, including the node-relationship view, and at what interval is the
accessibility status of the data sources refreshed?

**Settles:** DSM-DVE req 7

**Decide by:** Increment 1

### ADR-0004: Security: authentication, authorization and credentials

| Component | Requirements |
|---|---|
| DSM-DVE | req 3 |
| DSM-MDG | req 4 |

**Question:** How are users authenticated against LDAP, what authorizations does each
role hold, how are sessions protected, and how are data source credentials kept out of
every file and record DSM writes?

**Settles:** DSM-DVE req 3

**Decide by:** Increment 1

### ADR-0005: Model data acquisition and the Model Setup Data file

| Component | Requirements |
|---|---|
| DSM-MDG | req 1–22 |
| DSM-SMM | req 2–3 |
| DSM-DVE | req 4–8, 55 |

**Question:** How does MDG reach its four external sources, obtain the network topology,
decide which files are mandatory, extract the content the model needs, and what is the
content of the Model Setup Data file?

**Settles:** DSM-MDG req 3.1, DSM-MDG req 15

**Decide by:** Increment 1

### ADR-0006: Operations: execution, concurrency and records

| Component | Requirements |
|---|---|
| DSM-SMM | req 18–20 |
| DSM-DVE | req 6, 8, 13–14, 47–48, 50, 54 |

**Question:** How do long-running operations run, how many run at once, how are they
isolated from one another, and where are operation, finding and provenance records
kept?

**Settles:** DSM-SMM req 19

**Decide by:** Increment 1

### ADR-0007: System model: graph schema, graph store and working models

| Component | Requirements |
|---|---|
| DSM-SMM | req 1, 4–9, 15–20 |
| DSM-DVE | req 9, 15, 17, 43 |

**Question:** What node and relationship schema represents the Core System Model, which
store holds it, and how are process-specific models and user-edited working models
derived from it without altering it?

**Settles:** —

**Decide by:** Increment 2

### ADR-0008: Verification rules and findings

| Component | Requirements |
|---|---|
| DSM-DVE | req 18–30, 42, 44–47 |

**Question:** How are verification rules expressed, versioned, approved and run against
the Core System Model, and how are findings classified and recorded? The rule content
the SRS defers is domain data, not architecture: this ADR decides how rules are held
and approved, and each deferred clause is settled by its own rule family — QoS (req 20),
communication (req 22), load balancing (req 23), CPU allocation (req 24), OS settings
(req 25), memory (req 26), resource contention (req 27), architecture (req 30) and
classification (req 42).

**Settles:** DSM-DVE req 20, 22–27, 30, 42, each through its approved rule family (§4)

**Decide by:** Increment 3

### ADR-0009: Analytical Evaluation Data and field records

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

**Settles:** DSM-ADM req 4, DSM-FDM req 6

**Decide by:** Increment 4

### ADR-0010: Simulation and behavioral analysis

| Component | Requirements |
|---|---|
| DSM-SCG | req 1–6 |
| DSM-DVE | req 10–14, 31–41, 48 |

**Question:** Which simulation processes does the synthetic data feed, how is synthetic
data generated, and how are propagation, traffic and architectural drift computed on
the model?

**Settles:** DSM-SCG req 2

**Decide by:** Increment 4

### ADR-0011: Installation suitability evaluation, reports and automation

| Component | Requirements |
|---|---|
| DSM-DVE | req 49–54 |

**Question:** How are control rules scored and classified, how does a critical or
blocking finding override the score, in which format are reports exported, and what
contract and machine-processable result format do the command line and automation
clients use?

**Settles:** DSM-DVE req 49, DSM-DVE req 52, DSM-DVE req 54

**Decide by:** Increment 7

---

## 3. Decision Schedule

Each ADR is accepted before the SDP increment that first consumes it starts, so that
the increment's Design paragraph finds its decisions taken. Start dates are those of
SDP Table 3.

**Table 2. Decision Schedule**

| Increment | Start | ADRs accepted before it |
|---|---|---|
| 0 — Project Scaffolding | 2026-07-06 | ADR-0001, ADR-0002 |
| 1 — Model Setup Data Generation | 2026-07-20 | ADR-0003, ADR-0004, ADR-0005, ADR-0006 |
| 2 — Core System Model Construction | 2026-09-07 | ADR-0007 |
| 3 — Structural Design Verification | 2026-11-09 | ADR-0008 |
| 4 — Synthetic Data Pipeline | 2027-01-25 | ADR-0009, ADR-0010 |
| 5 — Field Data Pipeline | 2027-03-15 | — |
| 6 — Behavioral Design Analysis | 2027-05-17 | — |
| 7 — Installation Suitability Evaluation | 2027-08-16 | ADR-0011 |
| 8–10 — Hardening, Pilot, Acceptance | 2027-10-11 | — (a decision raised here takes the next number, §6) |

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
    ADR-0001, 0002                        :milestone, 2026-07-06, 0d
    ADR-0003 to 0006                      :milestone, 2026-07-20, 0d
    ADR-0007                              :milestone, 2026-09-07, 0d
    ADR-0008                              :milestone, 2026-11-09, 0d
    ADR-0009, 0010                        :milestone, 2027-01-25, 0d
    ADR-0011                              :milestone, 2027-08-16, 0d
```

---

## 4. Critical Design Phase Register

The SRS defers twenty clauses "to the critical design phase". The table lists each one,
the SDP increment in which it is settled (the increment's Design paragraph) and the ADR
that settles it. It is the same list SDP Increment 10 closes at acceptance.

**Table 3. Critical Design Phase Register**

| Clause | What the SRS defers | Settled in | Settled by |
|---|---|---|---|
| DSM-MDG req 3.1 | External source and method of automatic network topology acquisition | Increment 1 | ADR-0005 |
| DSM-MDG req 15 | Files mandatory to obtain from the source code repository | Increment 1 | ADR-0005 |
| DSM-DVE req 3 | Role authorizations of authenticated users | Increment 1 | ADR-0004 |
| DSM-DVE req 7 | Refresh interval of the data source accessibility status | Increment 1 | ADR-0003 |
| DSM-SMM req 19 | Number of users whose operations run concurrently and independently | Increment 2 | ADR-0006 |
| DSM-DVE req 20 | Topic QoS conformance rules (Durability, Reliability, Lifespan, Transport Priority) | Increment 3 | ADR-0008, QoS rule family |
| DSM-DVE req 22 | Communication services subject to external-to-middleware consistency verification | Increment 3 | ADR-0008, communication rule family |
| DSM-DVE req 23 | Load balancing rules for software units across Operator Console and Processor Units | Increment 3 | ADR-0008, load balancing rule family |
| DSM-DVE req 24 | Processor core allocation rules | Increment 3 | ADR-0008, CPU allocation rule family |
| DSM-DVE req 25 | Operating system settings rules | Increment 3 | ADR-0008, OS settings rule family |
| DSM-DVE req 26 | Runtime environment memory allocation rules | Increment 3 | ADR-0008, memory rule family |
| DSM-DVE req 27 | Criteria for resource contention and bottlenecks | Increment 3 | ADR-0008, resource contention rule family |
| DSM-DVE req 30 | Architectural rules for design-pattern violation detection | Increment 3 | ADR-0008, architecture rule family |
| DSM-DVE req 42 | Rules and metrics of the conforming / non-conforming classification | Increment 3 | ADR-0008, classification rule family |
| DSM-SCG req 2 | System-wide simulation processes fed by the synthetic data | Increment 4 | ADR-0010 |
| DSM-ADM req 4 | Format and content of the Analytical Evaluation Data | Increment 4 (synthetic path), closed in Increment 5 | ADR-0009 |
| DSM-FDM req 6 | Disk capacity of the Field Data Manager storage hardware | Increment 5 | ADR-0009 |
| DSM-DVE req 49 | Exportable report file format | Increment 7 | ADR-0011 |
| DSM-DVE req 52 | Conformance categories, classification and scoring method of the control rules | Increment 7 | ADR-0011 |
| DSM-DVE req 54 | Machine-processable result format for automation clients | Increment 7 | ADR-0011 |

**Resolution rule:**
- A clause is settled when the ADR in *Settled by* is `Accepted`.
- DSM-DVE req 20, 22–27, 30 and 42 are settled only when ADR-0008 is `Accepted` **and**
  the named rule family in its catalog is approved, with rules covering the whole
  clause.
- A clause not settled by its increment is carried with a recorded reason, as the SDP
  acceptance criteria allow, and stays in this table until settled.

---

## 5. Requirement Coverage

Each of the 116 SRS requirements appears in exactly one row, mapped to its primary
governing ADRs. Cross-cutting traces, such as ADR-0001 over every component boundary
or ADR-0006 over every long-running operation, are stated in each ADR's own header.

**Table 4. SRS Requirements → ADR**

| Component | Requirements | ADRs |
|---|---|---|
| DSM-MDG | req 1 | 0001, 0005 |
| DSM-MDG | req 2–3, 5–22 | 0005 |
| DSM-MDG | req 4 | 0004, 0005 |
| DSM-SCG | req 1–3, 5–6 | 0010 |
| DSM-SCG | req 4 | 0009, 0010 |
| DSM-SCG | req 7 | 0001, 0009 |
| DSM-FDM | req 1–6 | 0009 |
| DSM-ADM | req 1, 4–6 | 0009 |
| DSM-ADM | req 2–3 | 0001, 0009 |
| DSM-SMM | req 1, 4–9, 15 | 0007 |
| DSM-SMM | req 2–3 | 0005, 0007 |
| DSM-SMM | req 10–14 | 0009 |
| DSM-SMM | req 16–17 | 0001, 0007 |
| DSM-SMM | req 18–20 | 0006, 0007 |
| DSM-DVE | req 1–2 | 0001, 0003 |
| DSM-DVE | req 3 | 0004 |
| DSM-DVE | req 4–5, 7, 55 | 0003, 0005 |
| DSM-DVE | req 6, 8 | 0005, 0006 |
| DSM-DVE | req 9, 43 | 0003, 0007 |
| DSM-DVE | req 10–12 | 0009, 0010 |
| DSM-DVE | req 13–14 | 0006, 0009, 0010 |
| DSM-DVE | req 15, 17 | 0007 |
| DSM-DVE | req 16 | 0009 |
| DSM-DVE | req 18–30, 42, 44–46 | 0008 |
| DSM-DVE | req 31–41 | 0010 |
| DSM-DVE | req 47 | 0006, 0008 |
| DSM-DVE | req 48 | 0006, 0010 |
| DSM-DVE | req 49, 51–53 | 0011 |
| DSM-DVE | req 50, 54 | 0006, 0011 |

The SRS states no separate non-functional chapter; non-functional decisions trace to the
requirements that carry the need: security to DSM-DVE req 3 and DSM-MDG req 4,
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
   date, this roadmap and the [backlog](../BACKLOG.md) are updated in the same pull
   request.
