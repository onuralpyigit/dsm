# SRS Requirement Status

**Definition:** This document is a dated snapshot of the implementation status of every
requirement of [SRS.md](SRS.md), each marked **Done**, **Partial** (with a short why) or
**Not started**.

**Snapshot date:** 2026-12-16 · **Source of truth:** [BACKLOG.md](../plan/BACKLOG.md)
story statuses and requirement traces (§4–§6), cross-checked against the `mdg/` and `dve/`
code for every requirement marked Done. The backlog states `Planned` and `Not started` for
work whose release has not begun; both are one **Not started** here.

**Derivation:** a story marked Done marks every requirement it owns Done; a story marked
Partial attributes its note to the requirement(s) the note concerns, and the requirements
the note does not concern are Done. A parent requirement whose sub-requirements differ in
status (DSM-MDG req 2) is Done only if all are Done, Not started only if none has begun,
and Partial otherwise. Every row names the story that owns the requirement, so each status
is auditable.

**Table 1. Status Summary**

| Component | Done | Partial | Not started | Total |
|---|---:|---:|---:|---:|
| DSM-MDG | 8 | 11 | 0 | 19 |
| DSM-SCG | 0 | 0 | 7 | 7 |
| DSM-FDM | 0 | 0 | 6 | 6 |
| DSM-ADM | 0 | 0 | 6 | 6 |
| DSM-SMM | 0 | 0 | 20 | 20 |
| DSM-DVE | 4 | 4 | 46 | 54 |
| **TOTAL** | **12** | **15** | **85** | **112** |

---

## 1. Model Data Generator (DSM-MDG)

| Req | Short title | Status | Why (short) | Story |
|---|---|---|---|---|
| 1 | MDG component producing controlled, traceable Model Setup Data | Partial | part of the file's content comes from fixed-data parsers or is generated, not from source-verified data | S1.1-07 |
| 2 | Access to the four external data sources | Partial | 2.1, 2.2 done; 2.4 fixed-data; 2.3 not started | S1.1-02 – S1.1-05 |
| 2.1 | Configuration management database | Done | — | S1.1-02 |
| 2.2 | Source code and install-script repository | Done | — | S1.1-03 |
| 2.3 | Software units package repository | Not started | — | S1.1-04 |
| 2.4 | Network topology data source | Partial | read from the Ansible repository by a parser that returns fixed data | S1.1-05 |
| 3 | Topology from an external source or manual entry | Partial | auto path returns fixed data; manual entry absent | S1.1-05 |
| 4 | Savable data-source configuration | Partial | source configuration is kept per session, not saved | S1.1-01 |
| 5 | Acquisition tied to project, platform, version | Done | — | S1.1-02 |
| 6 | Project information from the config management DB | Done | — | S1.1-02 |
| 7 | Platform information from the config management DB | Done | — | S1.1-02 |
| 8 | System version information from the config management DB | Done | — | S1.1-02 |
| 9 | Effective version marked | Done | — | S1.1-02 |
| 10 | Software Unit Version Inventory | Done | — | S1.1-06 |
| 11 | Inventory updated with the candidate version | Done | — | S1.1-06 |
| 12 | Acquisition marked with an error status on failure | Partial | a unit without system hierarchy data is not marked with an error status | S1.1-02 |
| 13 | Source code, scripts and config files transferred | Partial | libraries of the inventory are not acquired | S1.1-03 |
| 14 | File name, path, package/version, update time recorded | Partial | a file record is kept for mandatory files only | S1.1-03 |
| 15 | "Missing data" status for missing mandatory files | Partial | the mandatory file set awaits ADR-0005 | S1.1-03 |
| 16 | Repository access, authorization, integrity errors shown and recorded | Partial | a malformed manifest or a run-stopping error is not recorded in a file | S1.1-03 |
| 17 | Mandatory-field check on all source data | Partial | the check covers five record types only | S1.1-08 |
| 18 | Failure records with reason, source, context and time | Done | — | S1.1-07 |
| 19 | Verified data saved as the Model Setup Data file | Partial | the saved file contains content not from verified source data | S1.1-07 |

## 2. Scenario Generator (DSM-SCG)

| Req | Short title | Status | Why (short) | Story |
|---|---|---|---|---|
| 1 | SCG component producing synthetic data | Not started | — | S4.1-02 |
| 2 | Data source for the simulation processes | Not started | — | S4.1-04 |
| 3 | Scenario inputs determined by the user | Not started | — | S4.1-01 |
| 4 | Schema-conforming synthetic data | Not started | — | S4.1-02 |
| 5 | Synthetic data recorded with scenario and context | Not started | — | S4.1-03 |
| 6 | User inputs recorded traceably | Not started | — | S4.1-03 |
| 7 | Data prepared for transfer to ADM | Not started | — | S4.1-05 |

## 3. Field Data Manager (DSM-FDM)

| Req | Short title | Status | Why (short) | Story |
|---|---|---|---|---|
| 1 | FDM component storing System Field Records | Not started | — | S5.1-01 |
| 2 | Controlled, traceable upload of records | Not started | — | S5.1-02 |
| 3 | Record provenance with context | Not started | — | S5.1-03 |
| 4 | List, search and select field records | Not started | — | S5.1-04 |
| 5 | Upload format, integrity and missing-field errors | Not started | — | S5.1-05 |
| 6 | Storage at the settled disk capacity | Not started | — | S5.1-06 |

## 4. Analytical Data Manager (DSM-ADM)

| Req | Short title | Status | Why (short) | Story |
|---|---|---|---|---|
| 1 | ADM component producing Analytical Evaluation Data | Not started | — | S4.2-02 |
| 2 | Field records obtained from FDM | Not started | — | S5.2-01 |
| 3 | Synthetic data obtained from SCG | Not started | — | S4.2-01 |
| 4 | Analytical Evaluation Data produced and transmitted | Not started | synthetic path in R4, field path in R5 | S4.2-02, S5.2-01 |
| 5 | Field-record format and readability errors | Not started | — | S5.2-02 |
| 6 | Synthetic-data format and missing-field errors | Not started | — | S4.2-03 |

## 5. System Model Manager (DSM-SMM)

| Req | Short title | Status | Why (short) | Story |
|---|---|---|---|---|
| 1 | SMM component building the model and binding data | Not started | — | S2.1-01 |
| 2 | Model Setup Data accepted as input | Not started | — | S2.1-01 |
| 3 | Pre-construction format, schema and field checks | Not started | — | S2.1-01 |
| 4 | Data converted to the Core System Model | Not started | — | S2.1-02 |
| 5 | Model bound to project, platform, version | Not started | — | S2.1-02 |
| 6 | The twelve node types represented | Not started | — | S2.1-03, S2.1-04 |
| 7 | The six relationship types represented | Not started | — | S2.1-05 |
| 8 | CPU, OS and runtime settings as queryable attributes | Not started | — | S2.1-06 |
| 9 | Missing-entity and invalid-relationship errors | Not started | — | S2.1-07 |
| 10 | Analytical Evaluation Data accepted as input | Not started | — | S5.3-01 |
| 11 | Evaluation data matched and bound to the model | Not started | — | S5.3-01 |
| 12 | Field- vs synthetic-data provenance preserved | Not started | — | S5.3-02 |
| 13 | Binding without altering the model, kept separable | Not started | — | S5.3-03 |
| 14 | Unmatched node and relationship records reported | Not started | — | S5.3-04 |
| 15 | Model metadata and status recorded | Not started | — | S2.1-07 |
| 16 | Model available to DVE | Not started | — | S2.1-08 |
| 17 | DVE access to nodes, relationships and data | Not started | — | S2.1-08 |
| 18 | Concurrent read/write integrity | Not started | — | S2.1-09 |
| 19 | Concurrent, independent pipeline and analysis operations | Not started | — | S2.1-10 |
| 20 | Candidate-version model per evaluation | Not started | — | S2.1-10 |

## 6. Design Verification Engine (DSM-DVE)

| Req | Short title | Status | Why (short) | Story |
|---|---|---|---|---|
| 1 | DVE component for verification, analysis and evaluation | Partial | the component is a UI and API over Model Setup Data operations; verification and analysis arrive with R2–R7 | S1.2-01 |
| 2 | Interaction with MDG, SCG, ADM and SMM | Partial | only MDG exists to interact with; SMM arrives in R2, SCG and ADM in R4–R5 | S1.2-01 |
| 3 | LDAP authentication and scoped authorization | Partial | the directory service is a fixed set of users, not a defined LDAP; roles are not enforced | S1.2-01 |
| 4 | Project, platform and version selection with the effective version marked | Done | — | S1.2-02 |
| 5 | List and select Model Setup Data files | Done | — | S1.2-03 |
| 6 | Start and monitor Model Setup Data production | Done | — | S1.2-04 |
| 7 | Continuous data-source accessibility display | Partial | accessibility is checked only when a source is connected, not continuously | S1.2-05 |
| 8 | Production errors displayed | Done | — | S1.2-06 |
| 9 | Start and monitor model construction | Not started | — | S2.2-01 |
| 10 | Analytical Evaluation Data source selection | Not started | req 10.2 in R4, req 10.1 in R5 | S4.3-01, S5.4-01 |
| 11 | Field record selection | Not started | — | S5.4-02 |
| 12 | Scenario inputs entered | Not started | — | S4.3-02 |
| 13 | Synthetic data production started and tracked | Not started | — | S4.3-03 |
| 14 | Analytical Evaluation Data production tracked | Not started | — | S4.3-03 |
| 15 | Verification without altering the model | Not started | — | S3.1-01 |
| 16 | Bound-data context and matching status displayed | Not started | — | S5.4-03 |
| 17 | Working-model editing and analysis | Not started | — | S3.2-01 |
| 18 | Analyses on the model alone | Not started | — | S3.1-02 |
| 19 | Structural, communication and runtime analyses | Not started | — | S3.1-02 |
| 20 | Topic QoS conformance verification | Not started | — | S3.1-03 |
| 21 | Publisher and consumer match verification | Not started | — | S3.1-04 |
| 22 | External-to-middleware communication consistency | Not started | — | S3.1-05 |
| 23 | Load balancing conformance | Not started | — | S3.1-06 |
| 24 | CPU core allocation conformance | Not started | — | S3.1-06 |
| 25 | Operating system settings conformance | Not started | — | S3.1-06 |
| 26 | Runtime memory allocation conformance | Not started | — | S3.1-06 |
| 27 | Resource contention and bottleneck detection | Not started | — | S3.1-06 |
| 28 | Circular dependency detection | Not started | — | S3.1-07 |
| 29 | Broken and unmatched relationship detection | Not started | — | S3.1-07 |
| 30 | Architectural-rule violation detection | Not started | — | S3.1-07 |
| 31 | Analyses on synthetic-sourced data | Not started | — | S6.1-01 |
| 32 | Messaging analysis on synthetic-sourced data | Not started | — | S6.1-02 |
| 33 | Inactive node or relationship evaluation | Not started | — | S6.1-02 |
| 34 | Design-time traffic analysis | Not started | — | S6.1-03 |
| 35 | Fault, load and bandwidth propagation analysis | Not started | — | S6.1-04 |
| 36 | Synthetic simulation summary indicators | Not started | — | S6.1-05 |
| 37 | Analyses on field-sourced data | Not started | — | S6.2-01 |
| 38 | Field-sourced analysis topics | Not started | — | S6.2-01 – S6.2-03 |
| 39 | Architectural drift detection | Not started | — | S6.3-01 |
| 40 | Field-sourced event record analysis | Not started | — | S6.2-04 |
| 41 | Field-sourced summary indicators | Not started | — | S6.2-04 |
| 42 | Conforming / non-conforming classification | Not started | — | S3.2-02 |
| 43 | Search, filter and graph view operations | Not started | — | S2.2-02 |
| 44 | Finding details presented | Not started | — | S3.2-03 |
| 45 | Finding cause-and-effect recorded | Not started | — | S3.2-04 |
| 46 | Findings sorted and filtered | Not started | — | S3.2-05 |
| 47 | Interrupted-operation error recorded | Not started | — | S3.2-06 |
| 48 | Simulation scenario recorded | Not started | — | S6.4-01 |
| 49 | Exportable result reports | Not started | — | S7.2-02 |
| 50 | Build-tool and CLI analysis requests | Not started | — | S7.2-01 |
| 51 | Installation suitability evaluation headings | Not started | — | S7.1-02 – S7.1-05 |
| 52 | Control rules defined and scored | Not started | — | S7.1-01 |
| 53 | Blocking-findings installation decision | Not started | — | S7.1-06 |
| 54 | Multi-unit evaluation for the automation client | Not started | — | S7.1-07 |

---

## Maintaining This Snapshot

The pull request that updates a story's **Status** in
[BACKLOG.md §4](../plan/BACKLOG.md) updates the requirement rows it owns and the summary
table here, per [BACKLOG.md §7](../plan/BACKLOG.md). The snapshot date and the code
cross-check note are refreshed at each release-status change
([BACKLOG.md §6](../plan/BACKLOG.md)).
