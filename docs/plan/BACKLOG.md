🇹🇷 [Türkçe](BACKLOG.tr.md)

# Development Backlog

**Definition:** The backlog breaks the development of the Digital System Model (DSM)
Computer Software Configuration Item (CSCI) into releases, epics and user stories, and
records the delivery status of each story.

**Scope:** This backlog derives its work items from the requirement agreement,
[SRS.md](../requirements/SRS.md), the development plan, [SDP.md](SDP.md), and the decision
plan, [ADR Roadmap](../design/decisions/roadmap.md):

* **§1, Conventions.** Tiers, identifiers, roles, sizes, status values and the definition of done.
* **§2, Deliverable Register.** The SDP work breakdown leaves the epics are built from.
* **§3, Decision Lane.** The ADRs each release must see accepted, and the date each is decided by.
* **§4, Releases, Epics, Stories.** One release per SDP increment, with its epics and stories.
* **§5, Requirement Coverage.** Every SRS requirement mapped to the release that delivers it.
* **§6, Status.** Where each release stands and what is open.
* **§7, Maintaining This Backlog.** How this document is kept current.

**Citation:** Requirements are cited as the SRS numbers them: `DSM-MDG req 4`, an item
of a requirement as `DSM-MDG req 2.1`, numbering restarting at 1 in each SRS section.

---

## 1. Conventions

**Table 1. Backlog Tiers**

| Tier | Maps to | ID scheme |
|---|---|---|
| Release | One SDP increment ([SDP §2](SDP.md#2-incremental-development-plan)), same name and dates ([SDP §3](SDP.md#3-development-schedule)) | `R0…R10` = Increment 0…10 |
| Epic | One deliverable of §2, a decision gate of §3, or a no-trace foundation or closing scope | `E<release>.<n>` |
| User Story | One to five requirements of the same component and interface | `S<epic>-<nn>` |

* **Roles:** `Operator` (user of the DSM user interface), `Automation Client` (a build
  automation tool or the command line, e.g. Jenkins), `Platform Team`, `CDR Board` (the
  deciders who accept ADRs), `QA`.
* **Size:** S ≤ 2 days, M ≤ 4 days, L ≤ 8 days.
* **Status:** `Planned` (its release has not started), `Not started` (its release is
  under way and the story has no work yet), `Partial` (implemented in part; the note says
  what is missing), `Done` (the story's requirements are satisfied on the current code),
  `In progress` (decision stories: the ADR is `Proposed`).
* **Stand-in adapter:** an Increment 1 adapter that answers from the development seed rather
  than from a live external source, together with the attributes the model graph
  generates: `priority` and `hotstandby` of an application, `frequency` and `criticality` of a topic. It is the intended implementation while the clauses it stands in for await
  ADR-0005, so it never holds a story or a requirement open; the story note names it as a
  stand-in instead of a shortfall. The LDAP directory service of `DSM-DVE req 3` is the one
  exception: the SRS asks for a defined directory service with scoped authorizations, so its
  fixed set of users is an open gap, not a stand-in.
* **Acquisition scope:** the units DSM-MDG acquires from the source code repository are those
  the system repository assigns to nodes; a library enters the Model Setup Data through the
  applications that use it, so a library with no repository of its own is not a shortfall of
  `DSM-MDG req 13`.
* **Ownership:** every SRS requirement is owned by exactly one story. The two
  requirements the SDP delivers across two increments are split by part, and both
  parts are named in place: `DSM-DVE req 10` (req 10.2 in R4, req 10.1 in R5) and
  `DSM-ADM req 4` (synthetic path in R4, field path in R5).
* **Definition of done:** a release is done when the SDP acceptance criteria of its
  increment hold: the listed requirements are satisfied, the SRS clauses its Design
  paragraph defers are settled or carried with a recorded reason, its Test items are
  demonstrated, and its Demo runs end to end on a clean installed system.

---

## 2. Deliverable Register

The seventeen deliverables are the leaves of the work breakdown of
[SDP §1](SDP.md#1-work-breakdown-structure), numbered here for citation.

**Table 2. Deliverable Register**

| ID | Component | Deliverable | Requirements | Release |
|---|---|---|---|---|
| D-01 | DSM-MDG | Model Data Generator | req 1–19 | R1 |
| D-02 | DSM-SCG | Scenario Generator | req 1–7 | R4 |
| D-03 | DSM-FDM | Field Data Manager | req 1–6 | R5 |
| D-04 | DSM-ADM | Synthetic-Path Data Preparation | req 1, 3–4, 6 | R4 |
| D-05 | DSM-ADM | Field-Path Data Preparation | req 2, 5; closes req 4 | R5 |
| D-06 | DSM-SMM | Structural Model Construction | req 1–9, 15–20 | R2 |
| D-07 | DSM-SMM | Analytical Data Binding | req 10–14 | R5 |
| D-08 | DSM-DVE | Access and Model Setup Data operations | req 1–8 | R1 |
| D-09 | DSM-DVE | Building and Viewing the Model | req 9, 43 | R2 |
| D-10 | DSM-DVE | Working-Model Editing and Findings | req 17, 42, 44–47 | R3 |
| D-11 | DSM-DVE | Synthetic Data Setup and Tracking | req 10.2, 12–14 | R4 |
| D-12 | DSM-DVE | Field Data Selection and Binding Status | req 10.1, 11, 16 | R5 |
| D-13 | DSM-DVE | Simulation Scenario Recording | req 48 | R6 |
| D-14 | DSM-DVE | Reporting and Automation | req 49–50 | R7 |
| D-15 | DSM-DVE | Structural Design Verification | req 15, 18–30 | R3 |
| D-16 | DSM-DVE | Behavioral Simulation and Analysis | req 31–41 | R6 |
| D-17 | DSM-DVE | Installation Suitability Evaluation | req 51–54 | R7 |

---

## 3. Decision Lane

Each ADR is accepted by its own decision date, between September 2026 and December 2027
([ADR Roadmap §3](../design/decisions/roadmap.md#3-decision-schedule)); the increment that
consumes it works on provisional design until then. The backlog puts the work of
accepting it in a decision-gate epic of the release before that increment;
ADR-0001 and ADR-0002, consumed by Increment 0 itself, sit in R0. The live status of
every ADR is kept in [ADR Roadmap Table 1](../design/decisions/roadmap.md#2-adr-catalog), and the
deferred clauses each one settles in
[ADR Roadmap §4](../design/decisions/roadmap.md#4-critical-design-phase-register).

**Table 3. Decision Gates**

| Gate epic | ADRs to accept | Decide by | Settles |
|---|---|---|---|
| E0.2 | ADR-0001, ADR-0002 | 2026-09-07 (Increment 0) | — |
| E0.2 | ADR-0003, ADR-0004, ADR-0005, ADR-0006 | 2026-12-07 (Increment 1) | DSM-MDG req 3.1, 15; DSM-SMM req 19 |
| E1.3 | ADR-0007 | 2027-03-01 (Increment 2) | — |
| E2.3 | ADR-0008 and its eight rule families | 2027-06-01 (Increment 3) | DSM-DVE req 20, 22–26, 30, 42 |
| E3.3 | ADR-0009, ADR-0010 | 2027-09-01 (Increment 4) | DSM-ADM req 4; DSM-FDM req 6; DSM-SCG req 2 |
| E6.5 | ADR-0011 | 2027-12-01 (Increment 7) | DSM-DVE req 49, 52 |
| E10.1 | every clause of the register settled or carried | Increment 10 | the whole register |

R4 and R5 hold no gate: no ADR is consumed by Increment 5 or 6.

---

## 4. Releases, Epics, Stories

### R0: Project Scaffolding (2026-07-06 → 2026-07-17, 2w)

**Demo:** a clean checkout installs offline, its tests run, and the development data
sources serve a selected project, platform and system version.

| Epic | Scope | Traces |
|---|---|---|
| E0.1 Foundation | Repository scaffolding and development data sources | — |
| E0.2 Decision gate | ADR-0001, 0002 (for R0); ADR-0003–0006 (for R1) | — |

| Story | Title | Traces | Size | Status |
|---|---|---|---|---|
| S0.1-01 | As a developer, I get the repository layout of SDP §4 determined and the four-layer structure of ADR-0001 R1 in the distributions that exist, so every later story lands in a fixed place and each remaining distribution is created by the increment that first needs it | — | M | Done |
| S0.1-02 | As the platform team, I get development data sources for the external source types the components reach, each further source of DSM-MDG req 2 added by the story that first needs it | — | M | Done |
| S0.1-03 | As QA, I get a pytest suite per component and the offline bundle of `dev/bundle.sh` (ADR-0002) | — | S | Done |
| S0.1-04 | As a maintainer, I get the document set (SRS, SDP, ADR roadmap, backlog) in place with the SDP schedule baselined | — | S | Done |
| S0.2-01 | As the CDR board, I accept ADR-0001 and ADR-0002 | — | M | Done |
| S0.2-02 | As the CDR board, I accept ADR-0003, ADR-0004, ADR-0005 and ADR-0006 | — | L | Not started |

### R1: Model Setup Data Generation (2026-07-20 → 2026-09-04, 7w), closes DSM-MDG

**Demo:** an operator signs in, selects a project, platform and system version with the
effective version marked, connects all four external sources, starts and follows
Model Setup Data production, sees each source's accessibility and every error, and
obtains a Model Setup Data file of the selected project, platform and system version.

| Epic | Deliverable | Traces |
|---|---|---|
| E1.1 Model Data Generator | D-01 | DSM-MDG req 1–19 |
| E1.2 Access and Model Setup Data operations | D-08 | DSM-DVE req 1–8 |
| E1.3 Decision gate: ADR-0007 (for R2) | — | — |
| E1.4 ADR compliance | Rules of ADR-0001 and ADR-0002 the code does not follow yet | — |

| Story | Title | Traces | Size | Status |
|---|---|---|---|---|
| S1.1-01 | As an operator, I define and save each data source's type, name, access method, connection address and the user information required to connect | DSM-MDG req 4 | M | Partial: source configuration is kept per session, not saved, and the source name and access method come from `dve.ini` |
| S1.1-02 | As an operator, I obtain projects, platforms and system versions from the configuration management database with the effective version marked, and a deficient, inaccessible or malformed answer marks the acquisition with an error status | DSM-MDG req 2.1, 5–9, 12 | L | Partial: a unit without system hierarchy data is not marked with an error status |
| S1.1-03 | As an operator, I obtain source code, installation scripts and configuration files from the source code repository with each file's name, path, package/version and update time, a "missing data" status for a missing mandatory file, and access, authorization or integrity errors shown and recorded | DSM-MDG req 2.2, 13–16 | L | Partial: only mandatory files get a file record, stamped with the acquisition time, and a malformed manifest or a run-stopping error is not recorded in a file |
| S1.1-04 | As an operator, I reach the System Software Units Package Repository and the data obtained from it is managed in a controlled, traceable manner | DSM-MDG req 2.3 | M | Not started |
| S1.1-05 | As an operator, I obtain the network topology automatically from the System Network Topology Data Source or by entering its parameters manually | DSM-MDG req 2.4, 3 | M | Partial: no manual entry; the automatic path reads the Ansible repository through the intentional stand-in parser (ADR-0005) |
| S1.1-06 | As an operator, I record the Software Unit Version Inventory of the selected project, platform and system version and update it with the candidate version under evaluation | DSM-MDG req 10–11 | M | Done |
| S1.1-07 | As the system, I record each failure with its error reason, source name, source type, associated project and platform, and error time, and save the source data that passes the checks as a Model Setup Data file | DSM-MDG req 1, 18–19 | L | Partial: source data that fails the mandatory-field check is recorded as an error but still saved in the file (req 19) |
| S1.1-08 | As the system, I check that the mandatory fields are present in all source data, acquired or entered manually | DSM-MDG req 17 | L | Partial: the check covers five record types only |
| S1.2-01 | As an operator, I sign in through the LDAP directory service and reach only what my authorizations allow, through a user interface that interacts with MDG, SCG, ADM and SMM | DSM-DVE req 1–3 | M | Partial: the directory service is a fixed set of users, roles are not enforced, and only MDG exists to interact with |
| S1.2-02 | As an operator, I select project, platform and system version and see the effective version distinctly | DSM-DVE req 4 | S | Done |
| S1.2-03 | As an operator, I list the Model Setup Data files of the selected project, platform and system version and select the one to use | DSM-DVE req 5 | S | Done |
| S1.2-04 | As an operator, I start Model Setup Data production and follow it as in progress, successful or failed | DSM-DVE req 6 | M | Done |
| S1.2-05 | As an operator, I continuously and traceably see the accessibility status of every data source in use | DSM-DVE req 7 | M | Partial: accessibility is checked only when a source is connected |
| S1.2-06 | As an operator, I see the missing data, access, authorization, format and integrity errors of production | DSM-DVE req 8 | S | Done |
| S1.3-01 | As the CDR board, I accept ADR-0007 (system model: graph schema, graph store and working models) | — | M | Not started |
| S1.4-01 | As a maintainer, I bring the existing components into line with the accepted ADRs: the hash-pinned lock (ADR-0002 R3), `$DSM_HOME` with layered configuration (R4–R5), one shared workspace root with its start-up check (R6; today it defaults to the `mdg` package directory), the per-run log (R8), the producer, producing run and contract version inside the Model Setup Data file (ADR-0001 R4), DVE services reaching MDG through a port (ADR-0001 R1), and a DVE suite that neither imports MDG internals nor needs MDG installed (ADR-0001 R2, R8) | — | L | Not started |

*DSM-DVE req 2 is owned by S1.2-01 but fully exercised only once SMM (R2) and SCG and ADM
(R4) exist.*

### R2: Core System Model Construction (2026-09-07 → 2026-11-06, 9w)

**Demo:** an operator builds a Core System Model from the selected Model Setup Data
file, sees it succeed, then searches, filters, zooms, pans and reads attributes while
a second session works on the same model undisturbed.

| Epic | Deliverable | Traces |
|---|---|---|
| E2.1 Structural Model Construction | D-06 | DSM-SMM req 1–9, 15–20 |
| E2.2 Building and Viewing the Model | D-09 | DSM-DVE req 9, 43 |
| E2.3 Decision gate: ADR-0008 and its rule families (for R3) | — | — |

| Story | Title | Traces | Size | Status |
|---|---|---|---|---|
| S2.1-01 | As the system, I accept the Model Setup Data and check its format, schema, integrity and mandatory fields before construction | DSM-SMM req 1–3 | M | Planned |
| S2.1-02 | As the system, I convert checked data into a node-relationship Core System Model bound to its project, platform and system version | DSM-SMM req 4–5 | L | Planned |
| S2.1-03 | As the system, I represent System, Software Segment, CSCI, CSC, CSU and Role nodes | DSM-SMM req 6.1–6.6 | M | Planned |
| S2.1-04 | As the system, I represent Topic, Message, Operator Console and Processor Unit, Network, Middleware Service and Communication Technology Service nodes | DSM-SMM req 6.7–6.12 | M | Planned |
| S2.1-05 | As the system, I represent running-on, using-services, publishing, consuming, dependency and role-assignment relationships | DSM-SMM req 7.1–7.6 | M | Planned |
| S2.1-06 | As the system, I expose processor core allocation, operating system settings and runtime environment configuration as queryable attributes | DSM-SMM req 8 | M | Planned |
| S2.1-07 | As an operator, I get missing-entity and invalid-relationship errors reported, and the model's file, creation time, project, platform and system version and model status recorded | DSM-SMM req 9, 15 | S | Planned |
| S2.1-08 | As DVE, I reach the model's nodes, relationships and bound data through SMM's read-only port | DSM-SMM req 16–17 | L | Planned |
| S2.1-09 | As the system, I keep model integrity and query consistency under concurrent read/write by multiple sessions | DSM-SMM req 18 | L | Planned |
| S2.1-10 | As the pipeline, I run pipeline, analysis and simulation operations concurrently and independently, and get a separate model built with the candidate versions for each installation suitability evaluation | DSM-SMM req 19–20 | L | Planned |
| S2.2-01 | As an operator, I start model construction from the selected Model Setup Data and see it succeed or fail | DSM-DVE req 9 | S | Planned |
| S2.2-02 | As an operator, I search entities and relationships, filter by type, project, platform, system version or software unit, zoom, pan, select and read attributes | DSM-DVE req 43 | L | Partial: the browsing operations exist over the Model Setup Data file; the Core System Model and its project, platform, system version and software unit filters are missing |
| S2.3-01 | As the CDR board, I accept ADR-0008 (verification rules and findings) | — | M | Planned |
| S2.3-02 | As the CDR board, I approve the QoS, communication, load balancing, CPU allocation, OS settings, memory, architecture and classification rule families of ADR-0008 | — | L | Planned |

### R3: Structural Design Verification (2026-11-09 → 2027-01-22, 11w)

**Demo:** an operator edits a working model, runs design verification against it, and
reviews the findings classified and sorted by severity, each naming the affected entity
and its evidence.

| Epic | Deliverable | Traces |
|---|---|---|
| E3.1 Structural Design Verification | D-15 | DSM-DVE req 15, 18–30 |
| E3.2 Working-Model Editing and Findings | D-10 | DSM-DVE req 17, 42, 44–47 |
| E3.3 Decision gate: ADR-0009, ADR-0010 (for R4) | — | — |

| Story | Title | Traces | Size | Status |
|---|---|---|---|---|
| S3.1-01 | As the system, I run verification and analysis without altering the model's nodes and relationships | DSM-DVE req 15 | M | Planned |
| S3.1-02 | As an architect, I analyze structural dependencies, communication connections and runtime environment relationships on the model alone, without Analytical Evaluation Data | DSM-DVE req 18–19 | M | Planned |
| S3.1-03 | As an architect, I detect topic QoS non-conformances in Durability, Reliability, Lifespan and Transport Priority (ADR-0008, QoS rule family) | DSM-DVE req 20 | L | Planned |
| S3.1-04 | As an architect, I detect topics with no publisher, no consumer, or same-name differing content definitions | DSM-DVE req 21 | M | Planned |
| S3.1-05 | As an architect, I verify source, destination, message and direction consistency of external-to-middleware communications (ADR-0008, communication rule family) | DSM-DVE req 22 | M | Planned |
| S3.1-06 | As an architect, I detect load balancing, CPU allocation, OS settings and memory allocation non-conformances and the contention and bottlenecks that follow from them (ADR-0008 rule families) | DSM-DVE req 23–27 | L | Planned |
| S3.1-07 | As an architect, I detect circular dependencies, broken or unmatched relationships, and architectural-rule violations (ADR-0008, architecture rule family) | DSM-DVE req 28–30 | M | Planned |
| S3.2-01 | As an operator, I add and remove nodes and relationships and update attributes on a working model without breaking its structural integrity, and verify and analyze that model | DSM-DVE req 17 | L | Planned |
| S3.2-02 | As the system, I classify results as conforming or non-conforming (ADR-0008, classification rule family) | DSM-DVE req 42 | M | Planned |
| S3.2-03 | As an operator, I see each finding's identifier, type, description, affected entity, rule, evidence and severity | DSM-DVE req 44 | M | Planned |
| S3.2-04 | As an operator, I see the cause-and-effect links between related findings of one operation | DSM-DVE req 45 | M | Planned |
| S3.2-05 | As an operator, I sort and filter findings by operation type, result, finding type, severity, project, platform, system version or affected node | DSM-DVE req 46 | M | Planned |
| S3.2-06 | As the system, I record the cause, stage and time of any interrupted verification, analysis or simulation operation | DSM-DVE req 47 | S | Planned |
| S3.3-01 | As the CDR board, I accept ADR-0009 (Analytical Evaluation Data and field records) and ADR-0010 (simulation and behavioral analysis) | — | L | Planned |

### R4: Synthetic Data Pipeline (2027-01-25 → 2027-03-12, 7w), closes DSM-SCG

**Demo:** an operator chooses synthetic data as the source, sets scope, type, time
interval, density and data types, starts and follows synthetic and then Analytical
Evaluation Data production, and sees the data recorded against its scenario and inputs.

| Epic | Deliverable | Traces |
|---|---|---|
| E4.1 Scenario Generator | D-02 | DSM-SCG req 1–7 |
| E4.2 Synthetic-Path Data Preparation | D-04 | DSM-ADM req 1, 3, 4 (synthetic path), 6 |
| E4.3 Synthetic Data Setup and Tracking | D-11 | DSM-DVE req 10.2, 12–14 |

| Story | Title | Traces | Size | Status |
|---|---|---|---|---|
| S4.1-01 | As an operator, I set scenario scope, type, time interval, data density and data types | DSM-SCG req 3 | M | Planned |
| S4.1-02 | As the system, I produce synthetic data conforming to the topic/message schema, field naming and value ranges, without field records | DSM-SCG req 1, 4 | L | Planned |
| S4.1-03 | As the system, I record synthetic data with scenario name, production time, project, platform and system version, and its inputs traceably | DSM-SCG req 5–6 | M | Planned |
| S4.1-04 | As the system, I feed the simulation processes ADR-0010 defines | DSM-SCG req 2 | S | Planned |
| S4.1-05 | As ADM, I receive the synthetic data as an artefact through SCG's store port (ADR-0001) | DSM-SCG req 7 | M | Planned |
| S4.2-01 | As ADM, I obtain the synthetic data produced by SCG | DSM-ADM req 3 | M | Planned |
| S4.2-02 | As the system, I produce Analytical Evaluation Data from synthetic data in the ADR-0009 format and transmit it to the Core System Model | DSM-ADM req 1, 4 (synthetic path) | L | Planned |
| S4.2-03 | As an operator, I get format, unreadable-data and missing-field errors on synthetic input | DSM-ADM req 6 | S | Planned |
| S4.3-01 | As an operator, I choose synthetic data as the Analytical Evaluation Data source | DSM-DVE req 10.2 | S | Planned |
| S4.3-02 | As an operator, I enter the scenario inputs | DSM-DVE req 12 | S | Planned |
| S4.3-03 | As an operator, I start and track synthetic data and Analytical Evaluation Data production and see their errors | DSM-DVE req 13–14 | M | Planned |

### R5: Field Data Pipeline (2027-03-15 → 2027-05-14, 9w), closes DSM-FDM, DSM-ADM, DSM-SMM

**Demo:** the synthetic-sourced data of R4 is bound without altering the model; the
operator then uploads and selects System Field Records and sees field-sourced data bound
through the same binder with its provenance and matching status.

| Epic | Deliverable | Traces |
|---|---|---|
| E5.1 Field Data Manager | D-03 | DSM-FDM req 1–6 |
| E5.2 Field-Path Data Preparation | D-05 | DSM-ADM req 2, 4 (field path), 5 |
| E5.3 Analytical Data Binding | D-07 | DSM-SMM req 10–14 |
| E5.4 Field Data Selection and Binding Status | D-12 | DSM-DVE req 10.1, 11, 16 |

| Story | Title | Traces | Size | Status |
|---|---|---|---|---|
| S5.1-01 | As the system, I store and manage System Field Records centrally | DSM-FDM req 1 | M | Planned |
| S5.1-02 | As an operator, I upload telemetry and system data records bound to project, platform and system version | DSM-FDM req 2 | M | Planned |
| S5.1-03 | As the system, I record each record's source, upload time and project, platform and system version | DSM-FDM req 3 | S | Planned |
| S5.1-04 | As an operator, I list, search and select records by project, platform, system version, source or upload time | DSM-FDM req 4 | M | Planned |
| S5.1-05 | As an operator, I get format, integrity and missing-field errors on upload | DSM-FDM req 5 | S | Planned |
| S5.1-06 | As the platform team, I provision storage at the disk capacity ADR-0009 settles | DSM-FDM req 6 | S | Planned |
| S5.2-01 | As ADM, I obtain System Field Records from FDM and produce Analytical Evaluation Data from them | DSM-ADM req 2, 4 (field path) | M | Planned |
| S5.2-02 | As an operator, I get format and unreadable-data errors on System Field Records | DSM-ADM req 5 | S | Planned |
| S5.3-01 | As the system, I accept Analytical Evaluation Data and bind its record, telemetry and synthetic data to the matching nodes and relationships of the model of its project, platform and system version | DSM-SMM req 10–11 | L | Planned |
| S5.3-02 | As the system, I preserve whether bound data came from field records or synthetic data | DSM-SMM req 12 | S | Planned |
| S5.3-03 | As the system, I bind without altering nodes and relationships and keep the model and bound data separable | DSM-SMM req 13 | L | Planned |
| S5.3-04 | As an operator, I get the node and relationship records of the model for which no counterpart can be found in the Analytical Evaluation Data, reported and recorded | DSM-SMM req 14 | M | Planned |
| S5.4-01 | As an operator, I choose System Field Records as the Analytical Evaluation Data source | DSM-DVE req 10.1 | S | Planned |
| S5.4-02 | As an operator, I select the records to use | DSM-DVE req 11 | S | Planned |
| S5.4-03 | As an operator, I see the project, platform and system version of the bound data and its matching status per node and relationship | DSM-DVE req 16 | M | Planned |

### R6: Behavioral Design Analysis (2027-05-17 → 2027-08-13, 13w)

**Demo:** an operator runs analysis on synthetic-sourced data (flow, an inactive node,
rising density, fault and bandwidth propagation) and on field-sourced data (health,
usage, errors, latency and drift), with summary indicators and the scenario recorded.

| Epic | Deliverable | Traces |
|---|---|---|
| E6.1 Synthetic-sourced analysis | D-16 | DSM-DVE req 31–36 |
| E6.2 Field-sourced analysis | D-16 | DSM-DVE req 37–38, 40–41 |
| E6.3 Architectural drift | D-16 | DSM-DVE req 39 |
| E6.4 Simulation Scenario Recording | D-13 | DSM-DVE req 48 |
| E6.5 Decision gate: ADR-0011 (for R7) | — | — |

| Story | Title | Traces | Size | Status |
|---|---|---|---|---|
| S6.1-01 | As an analyst, I run analyses on synthetic-sourced Analytical Evaluation Data | DSM-DVE req 31 | M | Planned |
| S6.1-02 | As an analyst, I analyze message flow direction, count, volume and frequency, and the effect of a node or relationship becoming inactive | DSM-DVE req 32–33 | L | Planned |
| S6.1-03 | As an analyst, I run traffic analysis for rising topic/message density and changed publish/consume behavior | DSM-DVE req 34 | L | Planned |
| S6.1-04 | As an analyst, I trace fault, load, interruption and bandwidth propagation to affected nodes and relationships with the path followed | DSM-DVE req 35 | L | Planned |
| S6.1-05 | As an analyst, I see the highest-resource and most-messaging entities as summary indicators of a simulation | DSM-DVE req 36 | M | Planned |
| S6.2-01 | As an analyst, I analyze field-sourced operational and health status and processor, memory, storage and network usage | DSM-DVE req 37, 38.1–38.2 | L | Planned |
| S6.2-02 | As an analyst, I analyze error, warning, restart and timeout information | DSM-DVE req 38.3 | M | Planned |
| S6.2-03 | As an analyst, I analyze message flow, latency, loss, success rates and publish/consume activity | DSM-DVE req 38.4–38.6 | L | Planned |
| S6.2-04 | As an analyst, I analyze bound event records and see field-sourced top-usage summary indicators | DSM-DVE req 40–41 | M | Planned |
| S6.3-01 | As an analyst, I detect entities and relationships present in the Model Setup Data but not observed at runtime, observed at runtime but absent from the Model Setup Data, or incompatible between the two | DSM-DVE req 39 | L | Planned |
| S6.4-01 | As the system, I record scenario name, inputs, production time, project, platform and system version with simulation results | DSM-DVE req 48 | M | Planned |
| S6.5-01 | As the CDR board, I accept ADR-0011 (installation suitability evaluation, reports and automation) | — | M | Planned |

### R7: Installation Suitability Evaluation (2027-08-16 → 2027-10-08, 8w), closes DSM-DVE

**Demo:** an automation client submits an evaluation for one or more candidate units and
receives per unit the score, score class, blocking findings and installation decision
with the aggregate result in machine-readable form, plus the detailed report.

| Epic | Deliverable | Traces |
|---|---|---|
| E7.1 Installation Suitability Evaluation | D-17 | DSM-DVE req 51–54 |
| E7.2 Reporting and Automation | D-14 | DSM-DVE req 49–50 |
| E7.3 Release closure | — | regression of R1–R6 |

| Story | Title | Traces | Size | Status |
|---|---|---|---|---|
| S7.1-01 | As the system, I hold each control rule with identifier, heading, severity, weight, acceptance criterion and blocking status, and score and classify results per ADR-0011 | DSM-DVE req 52 | L | Planned |
| S7.1-02 | As the system, I evaluate a candidate unit's structural and architectural conformance | DSM-DVE req 51.1 | M | Planned |
| S7.1-03 | As the system, I evaluate interface, topic and communication conformance | DSM-DVE req 51.2 | M | Planned |
| S7.1-04 | As the system, I evaluate dependency and integration conformance | DSM-DVE req 51.3 | M | Planned |
| S7.1-05 | As the system, I evaluate resource and performance sufficiency | DSM-DVE req 51.4 | M | Planned |
| S7.1-06 | As the pipeline, I receive a "non-conforming" decision that stops deployment on a critical or blocking finding, whatever the score | DSM-DVE req 53 | M | Planned |
| S7.1-07 | As an automation client, I evaluate several units with independent operation identifiers and get per-unit and aggregate results in a machine-processable format | DSM-DVE req 54 | L | Planned |
| S7.2-01 | As an automation client, I submit analysis requests from a build tool or the command line, follow their status, and run them concurrently and independently | DSM-DVE req 50 | L | Partial: the web API and operations that run concurrently and independently with status reporting exist over Model Setup Data production; the `dsm` command only starts the server, and command line requests, the build-tool entry point and analysis requests are missing |
| S7.2-02 | As an operator, I export summary or detailed reports in the ADR-0011 format with every item of req 49 | DSM-DVE req 49 | L | Planned |
| S7.3-01 | As QA, I run the full-stack acceptance demo across all six components | — | L | Planned |

### R8: Integration Hardening & Capacity Verification (2027-10-11 → 2028-01-28, 16w)

**Demo:** every capability of R1–R7 runs on one system under concurrent multi-session
load for a sustained period. No new requirement.

| Epic | Scope | Traces |
|---|---|---|
| E8.1 Integration hardening | SDP Increment 8 | — |

| Story | Title | Traces | Size | Status |
|---|---|---|---|---|
| S8.1-01 | As QA, I re-run every increment demonstration on one system under concurrent sessions | — | L | Planned |
| S8.1-02 | As the platform team, I verify DSM-SMM req 18–19 at the settled user count and DSM-FDM req 6 at the settled capacity under load | — | L | Planned |
| S8.1-03 | As the security owner, I verify DSM-DVE req 3 and the accessibility display of req 7 at every entry point, the automation one included | — | M | Planned |
| S8.1-04 | As ops, I harden interrupted and resumed operations per DSM-DVE req 47 and complete a sustained run of its planned length, recording residual items for R9 | — | L | Planned |

### R9: Pilot Operations, Training & Documentation (2028-01-31 → 2028-05-05, 14w)

**Demo:** pilot operators go from Model Setup Data production to a command-line
installation suitability evaluation without support from the team. No new requirement.

| Epic | Scope | Traces |
|---|---|---|
| E9.1 Pilot and enablement | SDP Increment 9 | — |

| Story | Title | Traces | Size | Status |
|---|---|---|---|---|
| S9.1-01 | As a pilot operator, I carry out every pilot scenario unaided on institutional data | — | L | Planned |
| S9.1-02 | As the team, we close the pilot usability list, each change re-demonstrating the requirements it touches | — | L | Planned |
| S9.1-03 | As the team, we issue operator documentation and training material | — | M | Planned |
| S9.1-04 | As an operator, I validate the DSM-DVE req 49 report on institutional data and the offline installation in the pilot environment | — | M | Planned |

### R10: Acceptance & Production Handover (2028-05-08 → 2028-06-30, 8w)

**Demo:** Model Setup Data production, model construction, structural verification,
synthetic and field Analytical Evaluation Data, behavioral analysis, and a command-line
evaluation, end to end. No new requirement.

| Epic | Scope | Traces |
|---|---|---|
| E10.1 Acceptance and handover | SDP Increment 10 | — |

| Story | Title | Traces | Size | Status |
|---|---|---|---|---|
| S10.1-01 | As the acceptance board, I see the acceptance run re-perform all 112 requirements through the increment demonstrations | — | L | Planned |
| S10.1-02 | As the CDR board, I see every clause of the ADR Roadmap §4 register settled or carried with a recorded reason, and the SRS and SDP baselined | — | M | Planned |
| S10.1-03 | As ops, I receive the production handover with a rollback exercise and the closeout report | — | M | Planned |

---

## 5. Requirement Coverage

**Table 4. SRS Requirements → Release**

| Component | Range | R1 | R2 | R3 | R4 | R5 | R6 | R7 |
|---|---|---|---|---|---|---|---|---|
| DSM-MDG | req 1–19 | 1–19 | | | | | | |
| DSM-SCG | req 1–7 | | | | 1–7 | | | |
| DSM-FDM | req 1–6 | | | | | 1–6 | | |
| DSM-ADM | req 1–6 | | | | 1, 3, 4 (synthetic), 6 | 2, 4 (field), 5 | | |
| DSM-SMM | req 1–20 | | 1–9, 15–20 | | | 10–14 | | |
| DSM-DVE | req 1–54 | 1–8 | 9, 43 | 15, 17–30, 42, 44–47 | 10.2, 12–14 | 10.1, 11, 16 | 31–41, 48 | 49–54 |

**Totals:** all 112 SRS requirements, each owned by one story, with `DSM-DVE req 10`
and `DSM-ADM req 4` split as §1 states. 11 releases, 30 epics, 109 stories: 85 trace
requirements and land in R1–R7; 24 are foundation, decision-gate and closing stories.
This matches [SDP Table 2](SDP.md#2-incremental-development-plan) increment by increment.

---

## 6. Status

**Table 5. Release Status (2026-12-22)**

| Release | Status | Open |
|---|---|---|
| R0 | Complete | S0.2-02 (ADR-0003–0006, overdue since 2026-12-07) |
| R1 | In progress | S1.1-01 to S1.1-05, S1.1-07, S1.1-08, S1.2-01, S1.2-05, S1.3-01 (ADR-0007, due 2027-03-01), S1.4-01 |
| R2 | Planned | S2.2-02 (its browsing operations landed early, in R1) |
| R3 | Planned | — |
| R4 | Planned | — |
| R5 | Planned | — |
| R6 | Planned | — |
| R7 | Planned | S7.2-01 (its web API and concurrency landed early, in R1) |
| R8 | Planned | — |
| R9 | Planned | — |
| R10 | Planned | — |

The planned dates of §4 are unchanged. As of 2026-12-22, R1 is past its end date and still in
progress; the dates of R2 have passed and those of R3 are running, and neither has begun.

Release status is the increment's status in
[SDP Table 2](SDP.md#2-incremental-development-plan); a story's **Status** follows the
code. **Open** lists what the release still owes, by story or ADR, or `—` before it
starts. A story whose work falls due in a later increment stays listed under the
release that holds it.

---

## 7. Maintaining This Backlog

1. The pull request that delivers or partly delivers a story updates its **Status**,
   and, when the release's status changes, the release row of §6 and the increment's
   Status in [SDP Table 2](SDP.md#2-incremental-development-plan).
2. When the SRS renumbers a requirement, or the SDP changes an increment's scope, name
   or dates, this backlog is updated in the same pull request.
3. When an ADR is accepted or the roadmap's decision schedule changes, the decision-gate
   story of §3 and §4 is updated in the same pull request as the roadmap.
4. A new story takes the next free number in its epic; a story is never renumbered, and
   a dropped story is removed with its traces moved to another story in the same
   pull request.
5. The pull request that updates a story's **Status** also updates the requirement rows
   that story owns and the summary table of the requirement status snapshot,
   [STATUS.md](../requirements/STATUS.md).
