🇹🇷 [Türkçe](SDP.tr.md)

# Software Development Plan (SDP)

**Scope:** This plan covers the development of the Digital System Model (DSM) Computer
Software Configuration Item (CSCI) against its requirement agreement,
[SRS.md](../requirements/SRS.md):

* **§1, Work Breakdown Structure.** Splits the SRS into deliverables, one or more per component.
* **§2, Incremental Development Plan.** Sequences the deliverables into strictly serial increments in dependency-safe order. Each increment pairs a component's scope with the matching slice of the DSM user interface, so that every increment ends in an end-to-end demonstration.
* **§3, Development Schedule.** Dates the increments.
* **§4, Project Structure.** Shows the repository layout.
* **§5, Technology Stack.** Lists the technology choices.
* **§6, Progress Status.** Shows how many requirements of each component the current code satisfies.

**Citation:** Requirements are cited as the SRS numbers them: `DSM-MDG req 4`, an item
of a requirement as `DSM-MDG req 2.1`, numbering restarting at 1 in each SRS section.

---

## 1. Work Breakdown Structure

**Table 1. WBS Deliverable Distribution**

| No | Component | Abbreviation | Number of Requirements | Deliverables |
|---|---|---|---|---|
| 1 | Model Data Generator | DSM-MDG | 19 | 1 |
| 2 | Scenario Generator | DSM-SCG | 7 | 1 |
| 3 | Field Data Manager | DSM-FDM | 6 | 1 |
| 4 | Analytical Data Manager | DSM-ADM | 6 | 2 |
| 5 | System Model Manager | DSM-SMM | 20 | 2 |
| 6 | Design Verification Engine | DSM-DVE | 54 | 10 |
| **TOTAL** | | | **113** | **17** |

Each leaf below cites the SRS requirement numbers it realizes.

- **DSM**
  - **DSM-MDG**
    - **MDG: Model Data Generator** (req 1–20)
  - **DSM-SCG**
    - **SCG: Scenario Generator** (req 1–7)
  - **DSM-FDM**
    - **FDM: Field Data Manager** (req 1–6)
  - **DSM-ADM**
    - **ADM: Analytical Data Manager**
      - Synthetic-Path Data Preparation (req 1, 3–4, 6)
      - Field-Path Data Preparation (req 2, 5)
  - **DSM-SMM**
    - **SMM: System Model Manager**
      - Structural Model Construction (req 1–9, 15–20)
      - Analytical Data Binding (req 10–14)
  - **DSM-DVE**
    - **DVE: Design Verification Engine**
      - User Interaction and Operations (req 1–14, 16–17, 42–50)
        - Access and Model Setup Data operations (req 1–8)
        - Building and Viewing the Model (req 9, 43)
        - Working-Model Editing and Findings (req 17, 42, 44–47)
        - Synthetic Data Setup and Tracking (req 10.2, 12–14)
        - Field Data Selection and Binding Status (req 10.1, 11, 16)
        - Simulation Scenario Recording (req 48)
        - Reporting and Automation (req 49–50)
      - Structural Design Verification (req 15, 18–30)
      - Behavioral Simulation and Analysis (req 31–41)
      - Installation Suitability Evaluation (req 51–54)

---

## 2. Incremental Development Plan

Increment 0 establishes the repository scaffolding and the development data
sources. The seven functional increments that follow, then the three closing ones,
are taken up one at a time in dependency-safe order. Each functional increment
delivers the requirements of one or more components with the matching slice of the
DSM user interface. Every increment ships as part of the single DSM offering of §5
and is demonstrated on a clean installed system.

**Closes** names the component whose remaining requirements fall in that increment;
it states coverage, not a result. **Acceptance criteria** apply to every increment:
the listed requirements are satisfied, the SRS clauses its Design paragraph defers
are settled or carried with a recorded reason, its Test items are demonstrated, and
its Demo runs end to end. A box is checked when its criterion holds in full on the
current code; an open criterion that is met in part carries a dated status line.

**Table 2. Increment Overview**

| # | Increment | Requirements delivered | Closes | Status |
|---|---|---|---|---|
| 0 | Project Scaffolding | — | — | Complete |
| 1 | Model Setup Data Generation | DSM-MDG req 1–20; DSM-DVE req 1–8 | DSM-MDG | In progress |
| 2 | Core System Model Construction | DSM-SMM req 1–9, 15–20; DSM-DVE req 9, 43 | — | Planned |
| 3 | Structural Design Verification | DSM-DVE req 15, 17–30, 42, 44–47 | — | Planned |
| 4 | Synthetic Data Pipeline | DSM-SCG req 1–7; DSM-ADM req 1, 3–4, 6; DSM-DVE req 10.2, 12–14 | DSM-SCG | Planned |
| 5 | Field Data Pipeline | DSM-SMM req 10–14; DSM-FDM req 1–6; DSM-ADM req 2, 5; DSM-DVE req 10.1, 11, 16 | DSM-FDM, DSM-ADM, DSM-SMM | Planned |
| 6 | Behavioral Design Analysis | DSM-DVE req 31–41, 48 | — | Planned |
| 7 | Installation Suitability Evaluation | DSM-DVE req 49–54 | DSM-DVE | Planned |
| 8 | Integration Hardening & Capacity Verification | — | — | Planned |
| 9 | Pilot Operations, Training & Documentation | — | — | Planned |
| 10 | Acceptance & Production Handover | — | — | Planned |

Increments 0 and 8–10 deliver no requirement. Increment 0 sets up the repository and
the development data sources; Increments 8–10 re-demonstrate the whole set under load,
in pilot operation and at acceptance.

Two requirements are delivered across two increments, and both increments say so in
place: `DSM-ADM req 4` is realized on the synthetic path in Increment 4 and closed
on the field path in Increment 5, and `DSM-DVE req 10` is split as req 10.2 in
Increment 4 and req 10.1 in Increment 5.

### Increment 0: Project Scaffolding

| Component | Deliverable |
|---|---|
| — | Repository scaffolding and the development data sources |

**Design:** No SRS requirement is realized. It determines the repository layout of §4
and the setup of the development data sources that stand in for the external sources
of `DSM-MDG req 2`. Both are settled as a structure rather than as a finished set: the
layout is followed and each distribution is created when a component first calls for
it, and a stand-in source is set up when a component first reaches that source type.

**Development:** The package skeletons of the §4 layout, the offline packaging
mechanism, and the development data sources, each added when first needed, with the
document set of §4.

**Test:** Every package installs, every test suite runs, and the development data
sources serve a selected project, platform and system version.

**Demo:** A clean checkout installs offline, its tests run, and the development data
sources serve a selected context.

**Acceptance criteria:**
- [x] The repository layout of §4 is determined and followed; a distribution is created by the increment that first needs it and installs offline from the moment it exists
- [x] The setup of the development data sources is determined; a stand-in for an external source of DSM-MDG req 2 is added by the increment that first needs it
- [x] The document set of §4 is in place and the schedule of §3 is baselined
- [x] Demo run end to end

### Increment 1: Model Setup Data Generation

| Component | Deliverable |
|---|---|
| DSM-MDG | Model Setup Data Generation (req 1–20) |
| DSM-DVE | Access and Model Setup Data operations (req 1–8) |

**Closes:** DSM-MDG

**Design:** Settles the two points ADR-0005 decides: how the network topology is read
from the Ansible repository (`DSM-MDG req 3.1`) and the mandatory file set of
`DSM-MDG req 16`.

**Development:** MDG acquires the context and inventory (req 4–12), the network
topology automatically or from a file the user uploads (req 3), and the source files with their
file records (req 14–15), runs the mandatory-field check (req 18) and saves the
Model Setup Data file (req 20). DVE adds sign-in and authorization, context
selection, source configuration, production start and status, and error display.

**Test:** The failure paths as well as the working ones: the error status of req 13,
the "missing data" status of req 16, the file errors of req 17, and the record
content of req 19. A production carried end to end yields a file Increment 2 takes
as its input.

**Demo:** An operator signs in, selects a project, platform and system version and
sees the effective version marked, connects all four external sources, starts and
follows Model Setup Data production, sees each source's accessibility and every
error, and obtains a Model Setup Data file of the selected context.

**Acceptance criteria:**
- [ ] DSM-MDG req 1–20 and DSM-DVE req 1–8 are satisfied
  - **Partial (2026-12-24), satisfied:** DSM-MDG req 1, 2.4, 6–12, 14, 16, 19; DSM-DVE req 4–6, 8
  - **Open, DSM-MDG:**
    - req 2.3: no package repository access
    - req 3: a topology file cannot be uploaded; the automatic path reads the Ansible repository
      through the intentional stand-in parser (ADR-0005)
    - req 4: the source name and access method come from `dve.ini`, not from the user
    - req 5: source configuration is kept per session, not saved
    - req 13: a unit without system hierarchy data is not marked with an error status
    - req 15: only mandatory files get a file record, stamped with the acquisition time rather than the file's update time
    - req 17: a malformed topic manifest, or an error that stops the run, is displayed but not recorded in a file
    - req 18: the mandatory-field check covers five record types only
    - req 20: source data that fails the mandatory-field check is recorded as an error but still saved in the file
  - **Open, DSM-DVE:**
    - req 1–2: only DSM-MDG exists to interact with
    - req 3: the directory service is a fixed set of users, and roles are not enforced; carried to Increment 8 with ADR-0004
    - req 7: accessibility is checked only when a source is connected
- [ ] The deferred points DSM-MDG req 3.1 and DSM-MDG req 16 are settled or carried with a recorded reason
  - **Open (2026-12-24):** both await ADR-0005; the code provisionally reads the topology from the Ansible repository and requires a `Makefile` and a topic manifest per unit
- [ ] Test items demonstrated and Demo run end to end on a clean installed system
  - **Partial (2026-12-15):** on the development data sources, a production runs from sign-in to a saved file, and access, authorization and missing-file errors are reported; the Demo is open because only two of the four external sources can be connected, and the hand-over to Increment 2 is open because DSM-SMM does not exist

### Increment 2: Core System Model Construction

| Component | Deliverable |
|---|---|
| DSM-SMM | Structural Model Construction (req 1–9, 15–20) |
| DSM-DVE | Building and Viewing the Model (req 9, 43) |

**Design:** Settles the concurrent-user count deferred by `DSM-SMM req 19`.
`DSM-SMM req 20` belongs here because this is the construction path that produces the
process-specific model; the evaluation that uses it comes in Increment 7.

**Development:** SMM checks the Model Setup Data file and converts it into the Core
System Model with the entity, relationship and attribute representation of req 6–8,
reports construction errors (req 9), records and serves the model (req 15–17) and
holds under concurrent use (req 18–19), including the process-specific model of
req 20. DVE adds the monitoring of model creation (req 9) and the browsing
operations of req 43.

**Test:** A model constructed from Increment 1's file with a failed check reported
rather than worked around (req 3, 9), full node, relationship and attribute coverage
(req 6–8), the model record of req 15, two concurrent sessions with consistent
results (req 18), a process-specific model differing from its base only by the
candidate version (req 20), and browsing on a model large enough to need filtering
(req 43).

**Demo:** An operator builds a Core System Model from the selected Model Setup Data
file, sees it succeed, then searches, filters, zooms, pans and reads attributes —
while a second session works on the same model and neither is disturbed.

**Acceptance criteria:**
- [ ] DSM-SMM req 1–9, 15–20 and DSM-DVE req 9, 43 are satisfied
  - **Partial (2026-12-15):** the browsing operations of DSM-DVE req 43 exist, but on the Model Setup Data file and without its project, platform, system version and software unit filters; DSM-SMM and DSM-DVE req 9 are not implemented
- [ ] The deferred point DSM-SMM req 19 is settled or carried with a recorded reason
- [ ] Test items demonstrated and Demo run end to end on a clean installed system

### Increment 3: Structural Design Verification

| Component | Deliverable |
|---|---|
| DSM-DVE | Structural Design Verification (req 15, 18–30) |
| DSM-DVE | Working-Model Editing and Findings (req 17, 42, 44–47) |

**Design:** The largest open design area of the plan: the SRS defers the rule and
metric content of req 20, 22–26, 30 and 42, and this increment settles each one or
carries it explicitly.

**Development:** DVE runs the structural checks of req 20–30 against the Core System
Model, or against a working model the user has changed without breaking its
structural integrity (req 17), never altering the model itself (req 15), and reports
findings per req 42 and 44–47.

**Test:** Each check against a model that violates it and one that does not, with the
affected entity, its evidence and its severity named; the model left untouched while
a working model is edited. Where a deferred rule is still open, the mechanics of the
check are demonstrated and the threshold recorded as carried.

**Demo:** An operator edits a working model — adding and removing nodes and
relationships, updating attributes — runs design verification against it, and
reviews the findings classified and sorted by severity, each naming the affected
entity and its evidence.

**Acceptance criteria:**
- [ ] DSM-DVE req 15, 17–30, 42, 44–47 are satisfied
- [ ] The deferred rule content of DSM-DVE req 20, 22–26, 30 and 42 is settled or carried with a recorded reason
- [ ] Test items demonstrated and Demo run end to end on a clean installed system

### Increment 4: Synthetic Data Pipeline

| Component | Deliverable |
|---|---|
| DSM-SCG | Scenario Generator (req 1–7) |
| DSM-ADM | Synthetic-Path Data Preparation (req 1, 3–4, 6) |
| DSM-DVE | Synthetic Data Setup and Tracking (req 10.2, 12–14) |

**Closes:** DSM-SCG

**Design:** The first half of the Analytical Evaluation Data chain: `DSM-ADM req 4`
closes on the field path in Increment 5. Settles the simulation processes of
`DSM-SCG req 2` and the content of the Analytical Evaluation Data in `DSM-ADM req 4`.

**Development:** SCG produces synthetic data from the scenario inputs and records it
and its inputs traceably (req 3–7). ADM prepares the Analytical Evaluation Data from
it (req 1, 3–4) and reports malformed input (req 6). DVE offers the synthetic source,
the scenario inputs and the tracking of both productions (req 10.2, 12–14).

**Test:** Conformance to the schema, field naming and value ranges of SCG req 4 and
to the density and interval the user set; outputs traceable to scenario, time,
context and inputs (req 5–6); malformed input reported by ADM (req 6); both
productions started, tracked and reported (req 13–14).

**Demo:** An operator chooses synthetic data as the Analytical Evaluation Data
source, sets scope, type, time interval, density and data types, starts and follows
synthetic data production and then Analytical Evaluation Data production, and sees
the data recorded against its scenario and inputs with any format or missing-field
error.

**Acceptance criteria:**
- [ ] DSM-SCG req 1–7, DSM-ADM req 1, 3, 6 and the synthetic path of DSM-ADM req 4, and DSM-DVE req 10.2, 12–14 are satisfied
- [ ] The deferred points DSM-SCG req 2 and DSM-ADM req 4 are settled or carried with a recorded reason
- [ ] Test items demonstrated and Demo run end to end on a clean installed system

### Increment 5: Field Data Pipeline

| Component | Deliverable |
|---|---|
| DSM-SMM | Analytical Data Binding (req 10–14) |
| DSM-FDM | Field Data Manager (req 1–6) |
| DSM-ADM | Field-Path Data Preparation (req 2, 5; closes req 4) |
| DSM-DVE | Field Data Selection and Binding Status (req 10.1, 11, 16) |

**Closes:** DSM-FDM, DSM-ADM, DSM-SMM

**Design:** Settles the storage capacity deferred by `DSM-FDM req 6`. The binder is
source-agnostic: both paths reach the Core System Model the same way.

**Development:** FDM stores, uploads, records and serves System Field Records and
reports bad uploads (req 1–5) at the settled capacity (req 6). ADM obtains those
records and produces Analytical Evaluation Data from them, reporting unreadable ones
(req 2, 4, 5). SMM binds that data to the model, keeps it separable from the model and
reports unmatched records (req 10–14). DVE offers the source choice, the record
selection and the binding status (req 10.1, 11, 16).

**Test:** Upload, recording and selection by every criterion of req 4, with upload
errors reported (req 5); field and synthetic data kept separable; binding that reports
unmatched records (req 14), preserves the source type (req 12) and leaves the Core
System Model exactly as Increment 2 produced it (req 13).

**Demo:** The synthetic-sourced data of Increment 4 is bound without altering the
model, its source shown. The operator then chooses System Field Records, uploads and
selects records by project, platform, system version, source and upload time, and
sees the field-sourced data bound through the same binder with its provenance and
matching status.

**Acceptance criteria:**
- [ ] DSM-SMM req 10–14, DSM-FDM req 1–6, DSM-ADM req 2 and 5 with DSM-ADM req 4 closed, and DSM-DVE req 10.1, 11, 16 are satisfied
- [ ] The deferred point DSM-FDM req 6 is settled or carried with a recorded reason
- [ ] Test items demonstrated and Demo run end to end on a clean installed system

### Increment 6: Behavioral Design Analysis

| Component | Deliverable |
|---|---|
| DSM-DVE | Behavioral Simulation and Analysis (req 31–41) |
| DSM-DVE | Simulation Scenario Recording (req 48) |

**Design:** Defers nothing of its own; it classifies with the rules of req 42 from
Increment 3 and feeds the report of req 49 settled in Increment 7.

**Development:** DVE analyses with synthetic-sourced Analytical Evaluation Data
(req 31–36: flow, inactive-entity effects, traffic, propagation, summary indicators)
and with field-sourced data (req 37–41: health and usage, errors and timeouts,
latency and loss, drift, event records, summary indicators), recording each scenario
per req 48.

**Test:** Each analysis on data that exercises it, the propagation path of req 35
traced through at least one intermediate node, drift detected in all three forms of
req 39, the scenario recorded per req 48, and the model untouched per req 15.

**Demo:** An operator runs analysis on synthetic-sourced data — flow, an inactive
node, rising density, fault and bandwidth propagation — and on field-sourced data —
health, usage, errors, latency and drift — with propagation paths and highest-usage
entities as summary indicators and the scenario recorded against the results.

**Acceptance criteria:**
- [ ] DSM-DVE req 31–41 and 48 are satisfied
- [ ] The classification rules of DSM-DVE req 42 are used as settled in Increment 3, and the report format of DSM-DVE req 49 is recorded as carried to Increment 7
- [ ] Test items demonstrated and Demo run end to end on a clean installed system

### Increment 7: Installation Suitability Evaluation

| Component | Deliverable |
|---|---|
| DSM-DVE | Reporting and Automation (req 49–50) |
| DSM-DVE | Installation Suitability Evaluation (req 51–54) |

**Closes:** DSM-DVE

**Design:** Two clauses the SRS defers land here: the report format of req 49 and the
scoring method of req 52. Each should be settled before the increment is taken up,
because the automation clients of req 50 and 54 consume them directly.

**Development:** DVE reports per req 49, accepts the requests of its user interface
from build automation tools and from the command line with status for both and
independent concurrent runs (req 50), and evaluates a candidate unit under the
headings of req 51 with the control rules and scoring of req 52, the blocking
decision of req 53 and the per-unit machine-readable results of req 54 — each
evaluation on the process-specific model `DSM-SMM req 20` puts around the candidate.

**Test:** Report content against the item list of req 49; submission, status and
result by an automation client; a critical or blocking finding deciding
non-conforming at any score (req 53); several units evaluated at once with one unit's
blocking finding leaving the others' scores unchanged (req 54, `DSM-SMM req 19`).

**Demo:** An automation client submits an installation suitability evaluation for one
or more candidate units; the system returns per unit the conformance score, score
class, blocking findings and installation decision with the aggregate result in
machine-readable form, blocks on a critical or blocking finding, and issues the
detailed report behind it.

**Acceptance criteria:**
- [ ] DSM-DVE req 49–54 are satisfied
  - **Partial (2026-12-22):** of req 50 the web API and the operations that run
    concurrently and independently with status reporting already exist, over Model Setup
    Data production; the `dsm` command only starts the server, and command line requests,
    the build-tool entry point, the analysis requests and req 49, 51–54 are not implemented
- [ ] The deferred points DSM-DVE req 49 and 52 are settled or carried with a recorded reason
- [ ] Test items demonstrated and Demo run end to end on a clean installed system

### Increment 8: Integration Hardening & Capacity Verification

| Component | Deliverable |
|---|---|
| — | Whole-system verification of the concurrent, capacity and automation requirements |

**Design:** No new requirement; every increment's demonstration is repeated on one
system against the settled values of `DSM-SMM req 19`, `DSM-FDM req 6` and the
automation behaviour of `DSM-DVE req 50, 54`.

**Development:** Implement ADR-0004 (LDAP authentication, authorizations, session protection
and credentials) and ADR-0006 (execution, concurrency and records), bringing the provisional
design of the earlier increments into line with them. Re-run every demonstration under concurrent sessions, harden the
behaviour of interrupted and resumed operations per `DSM-DVE req 47`, and verify the
accessibility display (`req 7`) and the authentication and authorization boundary
(`req 3`) at every entry point, including the automation one.

**Test:** Model integrity and query consistency under concurrent sessions
(`DSM-SMM req 18`), independent operations (`DSM-SMM req 19`, `DSM-DVE req 54`),
record volume at the settled capacity (`DSM-FDM req 6`), and a sustained run that
reaches its planned length without unplanned deviation.

**Demo:** All capabilities of the seven functional increments run on one system under
concurrent multi-session load for a sustained period, still producing verification,
analysis and evaluation results.

**Acceptance criteria:**
- [ ] Every increment demonstration passes against the whole system, with DSM-DVE req 3 holding at every entry point
- [ ] DSM-SMM req 18–19 at the settled user count and DSM-FDM req 6 at the settled capacity hold under load
- [ ] The sustained run reaches its planned length, with any residual item recorded for Increment 9

### Increment 9: Pilot Operations, Training & Documentation

| Component | Deliverable |
|---|---|
| — | Institutional pilot operation, operator training, and documentation |

**Design:** No new design. Pilot scenarios re-run the increment demonstrations on
institutional data, and the operator documentation covers the user-facing
requirements.

**Development:** Correct the usability items pilot use raises, each stated against
the requirement it touches, and validate the report of `DSM-DVE req 49` on
institutional data.

**Test:** Pilot operators carry out every flow unaided, and every feedback-driven
change re-demonstrates the requirements it touches.

**Demo:** Pilot operators go from Model Setup Data production to a command-line
installation suitability evaluation without support from the team.

**Acceptance criteria:**
- [ ] Every pilot scenario is carried out unaided
- [ ] The usability list is closed or each open item is carried with a recorded reason
- [ ] Operator documentation and training material are issued
- [ ] The offline installation is validated in the pilot environment

### Increment 10: Acceptance & Production Handover

| Component | Deliverable |
|---|---|
| — | CSCI acceptance, deferred-clause closure, and production handover |

**Design:** No new design. Every clause the SRS defers is settled or carried beyond
acceptance with a recorded reason, and the SRS is baselined as the agreement of record.
Each clause is due by the decision date of the ADR that settles it
([ADR Roadmap §3](../design/decisions/roadmap.md#3-decision-schedule)):
- 2026-12-31, ADR-0005 and ADR-0006: `DSM-MDG req 3.1 and 16`, `DSM-SMM req 19`
- 2027-06-01, ADR-0008 and its rule families: `DSM-DVE req 20, 22–26, 30 and 42`
- 2027-09-01, ADR-0009 and ADR-0010: `DSM-SCG req 2`, `DSM-ADM req 4`, `DSM-FDM req 6`
- 2027-12-01, ADR-0011: `DSM-DVE req 49 and 52`

**Development:** Burn down the residual defects of Increment 9, and prepare the
pilot-to-production migration with its rollback and the support handover.

**Test:** The acceptance run re-performs all 113 requirements through the increment
demonstrations, followed by an acceptance-criteria review of every increment.

**Demo:** Model Setup Data production, model construction, structural verification,
synthetic and field Analytical Evaluation Data, behavioral analysis, and a
command-line evaluation, end to end.

**Acceptance criteria:**
- [ ] All six components and the CSCI are accepted
- [ ] Every deferred clause is settled or explicitly carried with a recorded reason
- [ ] The SRS and this plan are baselined
- [ ] The production handover and the rollback exercise are carried out
- [ ] The closeout report is issued

---

## 3. Development Schedule

**Estimated completion: 2028-06-30.** Per §2, Increment 0, the seven functional
increments and the three closing increments are taken up strictly serially in
dependency-safe order, starting **2026-07-06** and finishing on **2028-06-30** —
**104 business weeks** in total. Sized to scope and weight, the functional increments
are 7–13 week demoable, end-to-end slices with component work and user interface work
running concurrently; the closing increments run 8–16 weeks. One week = 5 business
days (weekends excluded).

**Table 3. Increment Schedule Summary**

| Increment | Start | End | Duration |
|---|---|---|---|
| 0 — Project Scaffolding | 2026-07-06 | 2026-07-17 | 2w |
| 1 — Model Setup Data Generation | 2026-07-20 | 2026-09-04 | 7w |
| 2 — Core System Model Construction | 2026-09-07 | 2026-11-06 | 9w |
| 3 — Structural Design Verification | 2026-11-09 | 2027-01-22 | 11w |
| 4 — Synthetic Data Pipeline | 2027-01-25 | 2027-03-12 | 7w |
| 5 — Field Data Pipeline | 2027-03-15 | 2027-05-14 | 9w |
| 6 — Behavioral Design Analysis | 2027-05-17 | 2027-08-13 | 13w |
| 7 — Installation Suitability Evaluation | 2027-08-16 | 2027-10-08 | 8w |
| 8 — Integration Hardening & Capacity Verification | 2027-10-11 | 2028-01-28 | 16w |
| 9 — Pilot Operations, Training & Documentation | 2028-01-31 | 2028-05-05 | 14w |
| 10 — Acceptance & Production Handover | 2028-05-08 | 2028-06-30 | 8w |

**Status against the schedule (2026-12-22):** the dates above are the baseline and are
unchanged. Increment 1 is past its end date and still in progress. The dates of Increment 2
have passed and those of Increment 3 are running, and neither has begun.

**Figure 1. DSM Development Schedule**

```mermaid
%%{init: { 'themeVariables': { 'excludeBkgColor': 'rgba(128,128,128,0.08)' } } }%%
gantt
    title DSM Development Schedule (Estimated Completion: Jun 2028)
    dateFormat YYYY-MM-DD
    axisFormat %b %Y
    excludes weekends

    section Project Scaffolding
    Project Scaffolding (2w)      :scaffold1, 2026-07-06, 2026-07-17
    Inc 0 Demo (0d)               :milestone, demo0, after scaffold1, 0d

    section DSM-MDG — Model Data Generator
    Model Setup Data Generation MDG (7w)          :mdg, 2026-07-20, 2026-09-04
    Inc 1 Demo (0d)                               :milestone, demo1, after mdg, 0d

    section DSM-SCG — Scenario Generator
    Scenario Generator SCG (3w)                   :scg, 2027-01-25, 2027-02-12

    section DSM-FDM — Field Data Manager
    Field Data Manager FDM (3w)                   :fdm, 2027-04-12, 2027-04-30

    section DSM-ADM — Analytical Data Manager
    Synthetic-Path Data Preparation ADM (4w)      :adpa, 2027-02-15, 2027-03-12
    Inc 4 Demo (0d)                               :milestone, demo4, after adpa, 0d
    Field-Path Data Preparation ADM (2w)          :adpb, 2027-05-03, 2027-05-14
    Inc 5 Demo (0d)                               :milestone, demo5, after adpb, 0d

    section DSM-SMM — System Model Manager
    Structural Model Construction SMM (9w)        :smm01, 2026-09-07, 2026-11-06
    Inc 2 Demo (0d)                               :milestone, demo2, after smm01, 0d
    Analytical Data Binding SMM (4w)              :smm02, 2027-03-15, 2027-04-09

    section DSM-DVE — Verification, Analysis, Evaluation
    Access and Model Setup Data DVE (7w)          :2026-07-20, 2026-09-04
    Building & Viewing the Model DVE (9w)         :2026-09-07, 2026-11-06
    Working-Model Editing & Findings DVE (11w)    :2026-11-09, 2027-01-22
    Synthetic Data Setup & Tracking DVE (7w)      :2027-01-25, 2027-03-12
    Field Data Selection & Binding Status DVE (9w) :2027-03-15, 2027-05-14
    Simulation Scenario Recording DVE (13w)       :2027-05-17, 2027-08-13
    Reporting & Automation DVE (8w)               :2027-08-16, 2027-10-08
    Structural Design Verification DVE (11w)      :dve01, 2026-11-09, 2027-01-22
    Inc 3 Demo (0d)                               :milestone, demo3, after dve01, 0d
    Behavioral Simulation & Analysis DVE (13w)    :dve02, 2027-05-17, 2027-08-13
    Inc 6 Demo (0d)                               :milestone, demo6, after dve02, 0d
    Installation Suitability Evaluation DVE (8w)  :dve03, 2027-08-16, 2027-10-08
    Inc 7 Demo (0d)                               :milestone, demo7, after dve03, 0d

    section Hardening & Acceptance
    Integration Hardening & Capacity (16w)        :hard, 2027-10-11, 2028-01-28
    Inc 8 Demo (0d)                               :milestone, demo8, after hard, 0d
    Pilot Operations, Training & Docs (14w)       :pilot, 2028-01-31, 2028-05-05
    Inc 9 Demo (0d)                               :milestone, demo9, after pilot, 0d
    Acceptance & Production Handover (8w)         :accept, 2028-05-08, 2028-06-30
    Inc 10 Demo (0d)                              :milestone, demo10, after accept, 0d
```

---

## 4. Project Structure

Each component of the SRS is one Python distribution named by its component
abbreviation, with its own offline wheelhouse. All six follow the same layout, and the
DSM user interface lives inside `dve/`.

```text
dsm/
├── README.md
├── docs/                  project documentation, by area
│   ├── requirements/      the requirement agreement
│   ├── plan/              development plan, backlog
│   ├── design/decisions/  architecture decision records
│   ├── research/          studies feeding decisions
│   └── test/              test plans and evidence
├── mdg/                   DSM-MDG: Model Data Generator
├── scg/                   DSM-SCG: Scenario Generator
├── fdm/                   DSM-FDM: Field Data Manager
├── adm/                   DSM-ADM: Analytical Data Manager
├── smm/                   DSM-SMM: System Model Manager
├── dve/                   DSM-DVE: the API, the production runs and the DSM user interface
└── dev/                   development data sources and the offline packaging script
```

This is the target layout of the CSCI: the structure is determined here, and each
distribution is created by the increment that first needs it, taking the shape below.

Every component distribution has the same shape:

```text
<component>/
├── setup.py
├── wheelhouse/            generated offline wheels, not in version control
├── src/<component>/
│   ├── domain/  ports/  services/  adapters/
│   ├── __init__.py        public façade and runtime wiring
│   ├── config.py          packaged defaults; host overrides per ADR-0002 R5
│   └── <component>.ini    packaged defaults, e.g. dve.ini
└── tests/                 mirrors src/, with tests/fakes/ for stand-in adapters
```

Inside a component, `domain/` holds the entities and value objects, `ports/` the
abstract interfaces each external interaction is reached through, `services/` the use
cases that depend on those interfaces only, and `adapters/` the implementations;
`config.py` loads `<component>.ini`. Today it reads the packaged file only; layering the
host's override files over it is the target of ADR-0002 R5. `dve/` adds
`api.py` and `__main__.py` for the API and the `dsm` command, and `templates/` and
`static/` for the user interface.

**Table 4. Project Directory Mapping**

| Directory | Component | Requirements covered |
|---|---|---|
| `mdg/` | DSM-MDG Model Data Generator | req 1–20 |
| `scg/` | DSM-SCG Scenario Generator | req 1–7 |
| `fdm/` | DSM-FDM Field Data Manager | req 1–6 |
| `adm/` | DSM-ADM Analytical Data Manager | req 1–6 |
| `smm/` | DSM-SMM System Model Manager | req 1–20 |
| `dve/` | DSM-DVE Design Verification Engine, including the interface the user and the automation client work through | req 1–54 |
| `dev/` | Development data sources and offline packaging | — |
| `docs/` | Project documentation, one directory per area | — |

Offline delivery is produced by `dev/bundle.sh`: it fills each component's
`wheelhouse/` with the wheels of the target platform and writes a tarball of the
repository. A distribution joins the bundle when it is created.

---

## 5. Technology Stack

One row per technology choice; **Serves** gives the requirements the choice answers. This table
records the choice, not its mechanics: how a choice is delivered, configured and run belongs to its
ADR.

**Table 5. Technology Stack**

| Area | Choice | Serves |
|---|---|---|
| **Runtime and packaging** | | |
| Language and runtime | CPython | — |
| Offline delivery | `dev/bundle.sh`: per-component wheelhouse and a repository tarball, installed with pip without a package index | — |
| Configuration | packaged `.ini` defaults per component | DSM-MDG req 4–5, 16 |
| Development data sources | Docker Compose MySQL and Gitea, developer machines only | DSM-MDG req 2.1, 2.2 |
| **Interface** | | |
| Web framework | Flask | DSM-DVE req 1–17, 42–50 |
| Request forgery protection | Flask-WTF | DSM-DVE req 3 |
| Command line | `dsm` console script; today it only starts the server | DSM-DVE req 50, 54 |
| Visualization | AntV G6 | DSM-DVE req 43–47 |
| 3D ship view | Three.js | — |
| **External sources** | | |
| Configuration management database | PyMySQL | DSM-MDG req 7–10, 13 |
| Source code repository | `git` over HTTPS, with an optional fallback address tried when the first lacks a repository or cannot be reached | DSM-MDG req 14–17 |
| Source regeneration | `gmake regenerate_code` in each unit before parsing; optional, off by default | DSM-MDG req 14, 20 |
| Network topology data | PyYAML; declared, not used yet (stand-in parser) | DSM-MDG req 3 |
| Directory service | LDAP; not connected yet (a fixed set of users) | DSM-DVE req 3 |
| **Files and storage** | | |
| Model Setup Data | JSON files under the component workspace | DSM-MDG req 20; DSM-DVE req 5 |
| **Testing** | | |
| Tests | pytest per component | — |

Versions are not tracked here: each component's `setup.py` pins its direct dependencies and
`dev/bundle.sh` collects the wheels in that component's `wheelhouse/`. Transitive versions are
resolved at pack time; the hash-pinned lock of ADR-0002 R3 is not written yet.

The clauses settled in the critical design phase are listed in Increment 10's
Design paragraph; §2 gives the increment in which each is settled.

---

## 6. Progress Status

Every SRS requirement counted once by what the current code does: **Satisfied** in full,
**Partial** when part of it is implemented, **Not implemented** otherwise. What each partial
requirement still lacks is stated in the acceptance criteria of its increment (§2).
Content that comes from an intentional stand-in adapter ([BACKLOG §1](BACKLOG.md)) counts as
satisfied; the LDAP directory service of `DSM-DVE req 3` is the one requirement held open on
such an adapter. A component is `Planned` until work on it begins, `In progress` until all its
requirements are satisfied, then `Complete`.

**Table 6. Component Progress Status (2026-12-24)**

| Component | Increments | Requirements | Satisfied | Partial | Not implemented | Status |
|---|---|---|---|---|---|---|
| DSM-MDG Model Data Generator | 1 | 20 | 11 (req 1, 6–12, 14, 16, 19) | 8 (req 2–4, 13, 15, 17–18, 20) | 1 (req 5) | In progress |
| DSM-SCG Scenario Generator | 4 | 7 | 0 | 0 | 7 (req 1–7) | Planned |
| DSM-FDM Field Data Manager | 5 | 6 | 0 | 0 | 6 (req 1–6) | Planned |
| DSM-ADM Analytical Data Manager | 4, 5 | 6 | 0 | 0 | 6 (req 1–6) | Planned |
| DSM-SMM System Model Manager | 2, 5 | 20 | 0 | 0 | 20 (req 1–20) | Planned |
| DSM-DVE Design Verification Engine | 1–7 | 54 | 4 (req 4–6, 8) | 6 (req 1–3, 7, 43, 50) | 44 (req 9–42, 44–49, 51–54) | In progress |
| **TOTAL** | | **113** | **15 (13%)** | **14 (12%)** | **84 (74%)** | |

The change that satisfies a requirement, in full or in part, updates this table together
with the status line of its acceptance criterion.
