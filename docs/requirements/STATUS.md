🇹🇷 [Türkçe](STATUS.tr.md)

# SRS Requirement Status

**Definition:** This document is a dated snapshot of the implementation status of every
requirement of [SRS.md](SRS.md), each marked 🟢 **Done**, 🟡 **Partial** (with a note) or
⚪ **Not implemented**. The *Requirement* column quotes the SRS text in full. The items of an
enumerated requirement are inlined below it, except where the items carry their own status
(DSM-MDG req 2): there the parent row keeps only its lead-in and each item is a sub-row. The
*Note* column says what a **Partial** requirement still lacks, or annotates a **Done** row.

**Snapshot date:** 2026-12-24 · **Source of truth:** [BACKLOG.md](../plan/BACKLOG.md)
story statuses and requirement traces (§4–§6), cross-checked against the `mdg/` and `dve/`
code for every requirement marked Done; content that comes from an intentional stand-in
adapter (below) is not a gap and does not demote a requirement. The backlog states `Planned`
and `Not started` for work whose release has not begun; both are one **Not implemented** here.

**Derivation:** a story marked Done marks every requirement it owns Done; a story marked
Partial attributes its note to the requirement(s) the note concerns, and the requirements
the note does not concern are Done. A parent requirement whose sub-requirements differ in
status (DSM-MDG req 2) is Done only if all are Done, Not implemented only if none has begun,
and Partial otherwise. Every row names the story that owns the requirement, so each status
is auditable.

**Stand-in adapters:** four Increment 1 MDG adapters answer from the development seed rather
than from a live external source — `ansible_repo_parser.py`, `system_repo_parser.py`,
`message_file_parser.py` and `type_support_parser.py` under `mdg/src/mdg/adapters/source_data/`
— and the model graph adds four generated attributes: `priority` and `hotstandby` on each
application (`mdg/src/mdg/domain/model_setup_data_graph.py`), and `frequency` and
`criticality` on each topic, derived from its QoS by a provisional formula
(`mdg/src/mdg/domain/source_data.py`). This is the intended
implementation while the clauses they stand in for await ADR-0005, so no requirement is held
open because its content comes from a stand-in; such a **Done** row carries the short
stand-in annotation in its *Note* column. The LDAP directory service
(`dve/src/dve/adapters/ldap_directory_service.py`) is the one exception: DSM-DVE req 3 asks
for a defined LDAP directory service with scoped authorizations, so its fixed set of users
and its unenforced roles are an open gap, not a stand-in.

**Table 1. Status Summary**

| Component | 🟢 Done | 🟡 Partial | ⚪ Not implemented | Total |
|---|---:|---:|---:|---:|
| DSM-MDG | 11 | 8 | 1 | 20 |
| DSM-SCG | 0 | 0 | 7 | 7 |
| DSM-FDM | 0 | 0 | 6 | 6 |
| DSM-ADM | 0 | 0 | 6 | 6 |
| DSM-SMM | 0 | 0 | 20 | 20 |
| DSM-DVE | 4 | 6 | 44 | 54 |
| **TOTAL** | **15** | **14** | **84** | **113** |

---

## 1. Model Data Generator (DSM-MDG)

| Req | Requirement | Status | Note | Story |
|---|---|---|---|---|
| 1 | DSM shall have a Model Data Generator (DSM-MDG) component that ensures the data underlying the creation of the Digital System Model is produced in a controlled, traceable, verifiable manner and can be transferred to model construction processes. | 🟢 Done | Stand-in parser content and the generated attributes are intentional. | S1.1-07 |
| 2 | DSM-MDG shall be able to access at least the following external data sources for the purpose of Model Setup Data generation, and shall manage the data obtained from these sources in a controlled, traceable manner: *items 2.1–2.4 below*. | 🟡 Partial | 2.3 not implemented; 2.1, 2.2 and 2.4 done. | S1.1-02 – S1.1-05 |
| 2.1 | System configuration management database. | 🟢 Done | — | S1.1-02 |
| 2.2 | System software units and installation scripts source code repository. | 🟢 Done | — | S1.1-03 |
| 2.3 | System Software Units Package Repository. | ⚪ Not implemented | — | S1.1-04 |
| 2.4 | System Network Topology Data Source. | 🟢 Done | Ansible repository parser is the intentional stand-in; which files it reads and how awaits ADR-0005. | S1.1-05 |
| 3 | DSM-MDG shall be able to obtain the system network topology data by one of the following methods:<br>1. Automatically from the Ansible repository held in the source code repository,<br>2. Through the user uploading a file that defines the network topology. | 🟡 Partial | Topology file upload absent; the automatic path is the intentional stand-in (ADR-0005). | S1.1-05 |
| 4 | DSM-MDG shall enable the user to define or select, for each data source, the source type, source name, access method, connection address, and the user information required for connection. | 🟡 Partial | The user defines only the addresses and credentials; the source name and access method come from `dve.ini`. | S1.1-01 |
| 5 | DSM-MDG shall save the data source connection configurations that the user has defined or selected. | ⚪ Not implemented | Source configuration is kept per session, not saved. | S1.1-01 |
| 6 | DSM-MDG shall carry out data acquisition operations in association with project information, platform information, and system version number. | 🟢 Done | — | S1.1-02 |
| 7 | DSM-MDG shall be able to obtain current project information from the configuration management database. | 🟢 Done | — | S1.1-02 |
| 8 | DSM-MDG shall be able to obtain platform information belonging to the selected project from the configuration management database. | 🟢 Done | — | S1.1-02 |
| 9 | DSM-MDG shall be able to obtain system version information belonging to the selected project and platform from the configuration management database. | 🟢 Done | — | S1.1-02 |
| 10 | DSM-MDG shall mark the currently effective version information within the system version information obtained from the configuration management database. | 🟢 Done | — | S1.1-02 |
| 11 | DSM-MDG shall record, as the "Software Unit Version Inventory," the name and version information of the software units that will run in the system environment, according to the selected project, platform, and version information. | 🟢 Done | — | S1.1-06 |
| 12 | DSM-MDG shall update and record the Software Unit Version Inventory using the candidate version of the software unit being evaluated for installation into the target environment together with the other software unit versions defined in the selected system version. | 🟢 Done | — | S1.1-06 |
| 13 | DSM-MDG shall mark the data acquisition process with an error status upon detecting deficiency, access error, or format incompatibility in the data obtained from the configuration management database. | 🟡 Partial | A unit without system hierarchy data is not marked with an error status. | S1.1-02 |
| 14 | DSM-MDG shall access and transfer into the system the source code, installation scripts, and configuration files of the software units within the scope of the Software Unit Version Inventory, via the source code repository. | 🟢 Done | The units to acquire are those the system repository assigns to nodes; a library enters the model through the applications that use it. | S1.1-03 |
| 15 | DSM-MDG shall record the file name, file path, package/version information, and update timestamp for each file obtained from the source code repository. | 🟡 Partial | A file record is kept for mandatory files only, and its timestamp is the acquisition time, not the file's update time. | S1.1-03 |
| 16 | DSM-MDG shall report the data acquisition process with a "missing data" status if any of the files that are mandatory to obtain from the source code repository are missing. | 🟢 Done | The mandatory file set (a `Makefile` and a topic manifest per unit) is provisional until ADR-0005. | S1.1-03 |
| 17 | DSM-MDG shall display and record the relevant error in the event of an access, authorization, or integrity error occurring in files obtained from the source code repository. | 🟡 Partial | A malformed manifest or a run-stopping error is not recorded in a file. | S1.1-03 |
| 18 | DSM-MDG shall perform a mandatory-field-presence check, within the scope of model construction, for all source data received or uploaded by the user. | 🟡 Partial | The check covers five record types only. | S1.1-08 |
| 19 | DSM-MDG shall record, for each piece of data that fails the check, the error reason, source name, source type, associated project/platform information, and error time. | 🟢 Done | — | S1.1-07 |
| 20 | DSM-MDG shall prepare the source data that passes the verification checks for transfer to the model construction process, and shall save it as a Model Setup Data file. | 🟡 Partial | Source data that fails the mandatory-field check is recorded as an error but still saved in the file; stand-in parser content and the generated attributes are intentional. | S1.1-07 |

## 2. Scenario Generator (DSM-SCG)

| Req | Requirement | Status | Note | Story |
|---|---|---|---|---|
| 1 | DSM shall have a Scenario Generator (DSM-SCG) component capable of producing synthetic data based on scenario inputs determined by the user, without requiring field records. | ⚪ Not implemented | — | S4.1-02 |
| 2 | DSM-SCG shall serve as the data source for all system-wide simulation processes — whose details will be determined during the critical design phase — and shall produce the synthetic data to be used in simulation processes. | ⚪ Not implemented | — | S4.1-04 |
| 3 | DSM-SCG shall enable the user to determine the scenario scope, scenario type, time interval, data density, and the data types to be produced, as required for scenario generation. | ⚪ Not implemented | — | S4.1-01 |
| 4 | DSM-SCG shall be able to produce synthetic data in an equivalent structure conforming to the topic/message data schema, field naming, and value range constraints used by the software units, based on user inputs. | ⚪ Not implemented | — | S4.1-02 |
| 5 | DSM-SCG shall record the produced synthetic data together with the scenario name, production time, associated project information, platform information, and system version number. | ⚪ Not implemented | — | S4.1-03 |
| 6 | DSM-SCG shall record, in a traceable manner, the user inputs used in the production of the synthetic data. | ⚪ Not implemented | — | S4.1-03 |
| 7 | DSM-SCG shall prepare the produced synthetic data for transfer to the Analytical Data Manager component. | ⚪ Not implemented | — | S4.1-05 |

## 3. Field Data Manager (DSM-FDM)

| Req | Requirement | Status | Note | Story |
|---|---|---|---|---|
| 1 | DSM shall have a Field Data Manager (DSM-FDM) for the purpose of storing and managing, in a centralized manner, the system data records and telemetry data obtained via the system data recording mechanism from the platforms on which the system is installed, as "System Field Records." | ⚪ Not implemented | — | S5.1-01 |
| 2 | DSM-FDM shall enable the user to upload the telemetry and system data records obtained from the system field environment into the Field Data Manager in a controlled, traceable manner; it shall record the uploaded records in association with the relevant project information, platform information, and system version number. | ⚪ Not implemented | — | S5.1-02 |
| 3 | DSM-FDM shall record the uploaded System Field Records, in a traceable manner, together with the record source, upload time, and the associated project, platform, and system version information. | ⚪ Not implemented | — | S5.1-03 |
| 4 | DSM-FDM shall enable the user to list, search, and select the existing System Field Records according to criteria such as project, platform, system version, record source, or upload time. | ⚪ Not implemented | — | S5.1-04 |
| 5 | DSM-FDM shall report and record any format incompatibility, integrity error, or missing field conditions detected during upload. | ⚪ Not implemented | — | S5.1-05 |
| 6 | DSM-FDM shall operate on storage hardware with a disk capacity whose details will be determined during the critical design phase. | ⚪ Not implemented | — | S5.1-06 |

## 4. Analytical Data Manager (DSM-ADM)

| Req | Requirement | Status | Note | Story |
|---|---|---|---|---|
| 1 | DSM shall have an Analytical Data Manager (DSM-ADM) component that ensures the Analytical Evaluation Data — to be used in analysis, verification, and simulation processes — is prepared in a controlled, traceable, verifiable manner and can be transferred to the Core System Model. | ⚪ Not implemented | — | S4.2-02 |
| 2 | DSM-ADM shall be able to obtain the System Field Records to be used in preparing the Analytical Evaluation Data from the Field Data Manager. | ⚪ Not implemented | — | S5.2-01 |
| 3 | DSM-ADM shall be able to obtain the synthetic data produced by the Scenario Generator as data required to create the Analytical Evaluation Data. | ⚪ Not implemented | — | S4.2-01 |
| 4 | DSM-ADM shall process the System Field Records or the synthetic data supplied by the Scenario Generator, associate them appropriately, and produce the Analytical Evaluation Data — whose details will be determined during the critical design phase — which shall then be transmitted to the Core System Model. | ⚪ Not implemented | Synthetic path in R4, field path in R5. | S4.2-02, S5.2-01 |
| 5 | DSM-ADM shall report and record the detection of format incompatibility or unreadable data in the System Field Records. | ⚪ Not implemented | — | S5.2-02 |
| 6 | DSM-ADM shall report and record the detection of format incompatibility, unreadable data, or missing fields in the synthetic data supplied by the Scenario Generator. | ⚪ Not implemented | — | S4.2-03 |

## 5. System Model Manager (DSM-SMM)

| Req | Requirement | Status | Note | Story |
|---|---|---|---|---|
| 1 | DSM shall have a System Model Manager (DSM-SMM) component that uses the Model Setup Data to construct the structural and relational representation of the system in a node-relationship structure; and that matches the Analytical Evaluation Data with the relevant system entities and the connections between them in the model, making it usable in static analysis, verification, and simulation processes. | ⚪ Not implemented | — | S2.1-01 |
| 2 | DSM-SMM shall be able to accept, as input, the Model Setup Data produced by the Model Data Generator component. | ⚪ Not implemented | — | S2.1-01 |
| 3 | DSM-SMM shall perform format, schema, integrity, and mandatory field checks on the Model Setup Data before the construction of the Core System Model. | ⚪ Not implemented | — | S2.1-01 |
| 4 | DSM-SMM shall convert the Model Setup Data that passes the checks into a node-relationship based Core System Model. | ⚪ Not implemented | — | S2.1-02 |
| 5 | DSM-SMM shall create the Core System Model in association with the relevant project, platform, and system version information. | ⚪ Not implemented | — | S2.1-02 |
| 6 | DSM-SMM shall represent, as nodes in the node-relationship structure, at least the following structural system entities found in the Model Setup Data:<br>1. System,<br>2. Software Segment,<br>3. Computer Software Configuration Item (CSCI),<br>4. Computer Software Component (CSC),<br>5. Computer Software Unit (CSU),<br>6. Role,<br>7. Topic,<br>8. Message,<br>9. Operator Console and Processor Units,<br>10. Network components,<br>11. Middleware Services,<br>12. Services belonging to Communication Technologies. | ⚪ Not implemented | — | S2.1-03, S2.1-04 |
| 7 | DSM-SMM shall represent, as relationships in the node-relationship structure, at least the following relationship types between structural system entities:<br>1. Running on Operator Console and Processor Units,<br>2. Using Middleware and Communication Services,<br>3. Publishing data,<br>4. Consuming data,<br>5. Being dependent on a library or software unit,<br>6. Assignment of a software unit to a role. | ⚪ Not implemented | — | S2.1-05 |
| 8 | DSM-SMM shall represent the processor core allocation (CPU allocation), operating system settings, and runtime environment configurations (JVM, etc.) belonging to the system's software units as queryable attributes on the node-relationship structure. | ⚪ Not implemented | — | S2.1-06 |
| 9 | DSM-SMM shall report and record missing entity and invalid relationship errors detected during the construction of the Core System Model. | ⚪ Not implemented | — | S2.1-07 |
| 10 | DSM-SMM shall be able to accept, as input, the Analytical Evaluation Data produced by the Analytical Data Manager component. | ⚪ Not implemented | — | S5.3-01 |
| 11 | DSM-SMM shall associate the Analytical Evaluation Data with the relevant project, platform, system version, and Core System Model; it shall match the record, telemetry, and synthetic data found in the data with the relevant nodes and relationships, and bind it to the node-relationship structure. | ⚪ Not implemented | — | S5.3-01 |
| 12 | DSM-SMM shall preserve information on whether the Analytical Evaluation Data was produced using System Field Records or synthetic data supplied by the Scenario Generator. | ⚪ Not implemented | — | S5.3-02 |
| 13 | DSM-SMM shall bind the Analytical Evaluation Data to the model without altering the nodes and relationships in the Core System Model, and shall ensure that the Core System Model data and the Analytical Evaluation Data are managed in a manner that keeps them separable from one another. | ⚪ Not implemented | — | S5.3-03 |
| 14 | DSM-SMM shall report and record any node or relationship records for which no counterpart can be found in the Analytical Evaluation Data. | ⚪ Not implemented | — | S5.3-04 |
| 15 | DSM-SMM shall record the Model Setup Data file used for the created Core System Model, the model creation time, project information, platform information, system version number, and model status. | ⚪ Not implemented | — | S2.1-07 |
| 16 | DSM-SMM shall make the Core System Model available for use by the Design Verification Engine component. | ⚪ Not implemented | — | S2.1-08 |
| 17 | DSM-SMM shall enable the Design Verification Engine component to access the nodes, relationships, and the Analytical Evaluation Data associated with them. | ⚪ Not implemented | — | S2.1-08 |
| 18 | DSM-SMM shall handle read/write operations performed concurrently by multiple user sessions on the same Core System Model without compromising model integrity or the consistency of query results. | ⚪ Not implemented | — | S2.1-09 |
| 19 | DSM-SMM shall execute the operations in the production deployment pipeline and the analysis and simulation operations of a number of users — to be determined during the critical design phase — concurrently and independently of one another, preventing the operations from affecting each other. | ⚪ Not implemented | — | S2.1-10 |
| 20 | DSM-SMM shall create a new, process-specific Core System Model using the candidate version of the software unit being evaluated for installation into the target environment together with the other software units in the target system version. | ⚪ Not implemented | — | S2.1-10 |

## 6. Design Verification Engine (DSM-DVE)

| Req | Requirement | Status | Note | Story |
|---|---|---|---|---|
| 1 | DSM shall have a Design Verification Engine (DSM-DVE) component that enables the user to interact directly with the system components and to perform design verification, static analysis, and evaluation operations on the model. | 🟡 Partial | The component is a UI and API over Model Setup Data operations; verification and analysis arrive with R2–R7. | S1.2-01 |
| 2 | DSM-DVE shall be able to interact with the Model Data Generator, Scenario Generator, Analytical Data Manager, and System Model Manager components. | 🟡 Partial | Only MDG exists to interact with; SMM arrives in R2, SCG and ADM in R4–R5. | S1.2-01 |
| 3 | DSM-DVE shall authenticate the username and password information of users wishing to access the system via a defined LDAP directory service, and shall allow only users who successfully authenticate to access the system within the scope of their authorizations. | 🟡 Partial | The directory service is a fixed set of users, not a defined LDAP; roles are not enforced. | S1.2-01 |
| 4 | DSM-DVE shall enable the user to select the project, platform, and system version on which operations will be performed, and shall distinctly display the currently effective system version for the project and platform. | 🟢 Done | — | S1.2-02 |
| 5 | DSM-DVE shall list, for the user, the Model Setup Data files belonging to the selected project, platform, and system version, and shall enable the user to select the file to be used. | 🟢 Done | — | S1.2-03 |
| 6 | DSM-DVE shall enable the user to start the Model Setup Data production process and to monitor the status of the process as one of in progress, successful, or failed. | 🟢 Done | — | S1.2-04 |
| 7 | DSM-DVE shall continuously and traceably display to the user the accessibility status of all data sources used. | 🟡 Partial | Accessibility is checked only when a source is connected, not continuously. | S1.2-05 |
| 8 | DSM-DVE shall display to the user the missing data, access, authorization, format, or integrity errors detected during Model Setup Data production. | 🟢 Done | — | S1.2-06 |
| 9 | DSM-DVE shall enable the user to start the process of creating the Core System Model using the selected Model Setup Data, and to monitor the result of the operation as one of successful or failed. | ⚪ Not implemented | — | S2.2-01 |
| 10 | DSM-DVE shall enable the user to determine the data source to be used for creating the Analytical Evaluation Data as one of the following options:<br>1. System Field Records,<br>2. Synthetic data supplied by the Scenario Generator. | ⚪ Not implemented | Split into req 10.2 in R4 and req 10.1 in R5. | S4.3-01, S5.4-01 |
| 11 | DSM-DVE shall enable the user to select the records to be used, in the case where System Field Records are to be used. | ⚪ Not implemented | — | S5.4-02 |
| 12 | DSM-DVE shall enable the user to determine the inputs relating to scenario scope, scenario type, time interval, data density, and the data types to be produced, in the case where synthetic data are to be used. | ⚪ Not implemented | — | S4.3-02 |
| 13 | DSM-DVE shall enable the user to start and track the synthetic data production process, and to view errors occurring during production. | ⚪ Not implemented | — | S4.3-03 |
| 14 | DSM-DVE shall enable the user to start and track the Analytical Evaluation Data production process, and to view errors occurring during production. | ⚪ Not implemented | — | S4.3-03 |
| 15 | DSM-DVE shall perform design verification and analysis operations without altering the nodes and relationships in the Core System Model. | ⚪ Not implemented | — | S3.1-01 |
| 16 | DSM-DVE shall display to the user the project, platform, and system version information associated with the Analytical Evaluation Data bound to the Core System Model, and shall report the matching status of the record, telemetry, and synthetic data found in the data with the nodes and relationships. | ⚪ Not implemented | — | S5.4-03 |
| 17 | DSM-DVE shall enable the user to perform structural changes — such as adding/removing nodes, adding/removing relationships, and updating node/relationship attributes — on a working model derived from the Core System Model without breaking its structural integrity; and shall enable design verification and analysis operations to be carried out on the updated working model. | ⚪ Not implemented | — | S3.2-01 |
| 18 | DSM-DVE shall be able to perform analyses solely on the Core System Model without using Analytical Evaluation Data. | ⚪ Not implemented | — | S3.1-02 |
| 19 | DSM-DVE shall be able to perform, on the Core System Model, the analysis of structural dependencies, communication connections, and runtime environment relationships between system entities. | ⚪ Not implemented | — | S3.1-02 |
| 20 | DSM-DVE shall verify, on the Core System Model, the conformance of topic data transmission quality-of-service parameters to rules to be determined during the critical design phase, and shall detect incompatibilities in relation to at least the following parameters:<br>1. Durability,<br>2. Reliability,<br>3. Lifespan,<br>4. Transport Priority. | ⚪ Not implemented | — | S3.1-03 |
| 21 | DSM-DVE shall verify topic data publisher and data consumer matches on the Core System Model, and shall detect at least the following incompatibilities:<br>1. A topic with no data publisher,<br>2. A topic with no data consumer,<br>3. Topics defined with the same name having content definitions that differ from one another. | ⚪ Not implemented | — | S3.1-04 |
| 22 | DSM-DVE shall verify, on the Core System Model, the mutual consistency of source, destination, message, and communication direction information in external-to-middleware communications carried out via communication services to be determined during the critical design phase. | ⚪ Not implemented | — | S3.1-05 |
| 23 | DSM-DVE shall analyze, on the Core System Model, the conformance of the distribution of the system's software units across Operator Console and Processor Units to load balancing rules to be determined during the critical design phase. | ⚪ Not implemented | — | S3.1-06 |
| 24 | DSM-DVE shall verify, on the Core System Model, the conformance of the processor core allocation made to the system's software units to rules to be determined during the critical design phase, and shall detect at least the following incompatibilities:<br>1. The total number of cores allocated on a Processor Unit exceeding the available core capacity,<br>2. The same cores being allocated to multiple applications in a conflicting manner,<br>3. Applications required to run with high performance not having dedicated cores allocated to them. | ⚪ Not implemented | — | S3.1-06 |
| 25 | DSM-DVE shall audit, on the Core System Model, the conformance of the operating system settings running on processor/console units to rules to be determined during the critical design phase and to the processor core allocation made. | ⚪ Not implemented | — | S3.1-06 |
| 26 | DSM-DVE shall verify, on the Core System Model, the conformance of the memory allocation parameters in the runtime environment configurations of the system's software units to rules to be determined during the critical design phase. | ⚪ Not implemented | — | S3.1-06 |
| 27 | DSM-DVE shall detect, on the Core System Model, situations that could cause resource contention and bottlenecks arising from inconsistencies among processor core allocation, operating system settings, and runtime environment configurations. | ⚪ Not implemented | — | S3.1-06 |
| 28 | DSM-DVE shall detect circular dependencies between the system's software units on the Core System Model. | ⚪ Not implemented | — | S3.1-07 |
| 29 | DSM-DVE shall detect, on the Core System Model, disconnected, missing, invalid, or unmatched structural relationships between the nodes within the Core System Model. | ⚪ Not implemented | — | S3.1-07 |
| 30 | DSM-DVE shall detect, on the Core System Model, design patterns that violate architectural rules to be determined during the critical design phase. | ⚪ Not implemented | — | S3.1-07 |
| 31 | DSM-DVE shall be able to perform analyses using Analytical Evaluation Data produced from synthetic data supplied by the Scenario Generator. | ⚪ Not implemented | — | S6.1-01 |
| 32 | DSM-DVE shall analyze the message flow direction, message count, data volume, and messaging frequency between nodes using Analytical Evaluation Data produced from synthetic data supplied by the Scenario Generator. | ⚪ Not implemented | — | S6.1-02 |
| 33 | DSM-DVE shall be able to evaluate the effects on the Core System Model of a node or relationship becoming inactive, using Analytical Evaluation Data produced from synthetic data supplied by the Scenario Generator. | ⚪ Not implemented | — | S6.1-02 |
| 34 | DSM-DVE shall be able to perform design-time traffic analysis using Analytical Evaluation Data produced from synthetic data supplied by the Scenario Generator, and shall be able to evaluate, within the scope of the effects of load conditions created within the simulation on system entities and relationships, at least the following situations:<br>1. An increase in Topic/Message density,<br>2. A change in Topic/Message publishing or consumption behavior. | ⚪ Not implemented | — | S6.1-03 |
| 35 | DSM-DVE shall, using Analytical Evaluation Data produced from synthetic data supplied by the Scenario Generator, determine the propagation of fault, load, communication interruption, or bandwidth-narrowing conditions created within the simulation onto dependent nodes; and shall detect the directly or indirectly affected nodes/relationships and the propagation path followed by the effect. | ⚪ Not implemented | — | S6.1-04 |
| 36 | DSM-DVE shall, using Analytical Evaluation Data produced from synthetic data supplied by the Scenario Generator, determine the system entities with the highest resource usage or the most intensive messaging as a result of the simulation to be performed, and shall present these to the user as summary evaluation indicators. | ⚪ Not implemented | — | S6.1-05 |
| 37 | DSM-DVE shall be able to perform analyses using Analytical Evaluation Data produced from System Field Records. | ⚪ Not implemented | — | S6.2-01 |
| 38 | DSM-DVE shall be able to perform analyses on the Core System Model, using Analytical Evaluation Data produced from System Field Records, specifically on at least the following topics:<br>1. Operational and health status,<br>2. Processor, memory, storage, and network usage values,<br>3. Error, warning, restart, and timeout information,<br>4. Message flow direction, message count, data volume, and messaging frequency,<br>5. Communication latency, message loss, and successful transmission rates,<br>6. Topic publishing and consumption activities. | ⚪ Not implemented | — | S6.2-01 – S6.2-03 |
| 39 | DSM-DVE shall compare the nodes and relationships in the Model Setup Data with the runtime system entities and relationships observed in the Analytical Evaluation Data produced from System Field Records, and shall detect at least the following situations:<br>1. System entities and relationships present in the Model Setup Data but not observed in the runtime data,<br>2. System entities and relationships not present in the Model Setup Data but observed in the runtime data,<br>3. System entities and relationships showing incompatibility between the Model Setup Data and the runtime data. | ⚪ Not implemented | — | S6.3-01 |
| 40 | DSM-DVE shall analyze the event records associated with the nodes and relationships found in the Analytical Evaluation Data produced from System Field Records. | ⚪ Not implemented | — | S6.2-04 |
| 41 | DSM-DVE shall, using Analytical Evaluation Data produced from System Field Records, determine the system entities with the highest resource usage or the most intensive messaging as a result of the analysis, and shall present these to the user as summary evaluation indicators. | ⚪ Not implemented | — | S6.2-04 |
| 42 | DSM-DVE shall classify design verification and analysis results as one of "conforming" or "non-conforming," according to rules/metrics to be determined during the critical design phase. | ⚪ Not implemented | — | S3.2-02 |
| 43 | DSM-DVE shall enable the user to search for a system entity or relationship on the node-relationship structure; to filter the results by type, project, platform, system version, or software unit information; and to perform visual zoom in, zoom out, pan, and node/relationship selection and attribute display operations. | 🟡 Partial | The browsing operations exist over the Model Setup Data file; the Core System Model and its filters are missing. | S2.2-02 |
| 44 | DSM-DVE shall present to the user each finding detected in the analysis results together with at least the following information:<br>1. Finding identifier,<br>2. Finding type,<br>3. Finding description,<br>4. Affected system entity or relationship,<br>5. Related verification rule or acceptance criterion,<br>6. Data or evidence supporting the finding,<br>7. The severity level of the finding, expressed as one of informational, low, medium, high, or critical. | ⚪ Not implemented | — | S3.2-03 |
| 45 | DSM-DVE shall record and display to the user the cause-and-effect relationship between related findings detected within the scope of the same operation. | ⚪ Not implemented | — | S3.2-04 |
| 46 | DSM-DVE shall enable the user to sort and filter findings by operation type, evaluation result, finding type, severity level, project, platform, system version, or affected nodes. | ⚪ Not implemented | — | S3.2-05 |
| 47 | DSM-DVE shall record the error cause, the stage at which the operation was interrupted, and the error time occurring during a design verification, analysis, or simulation operation. | ⚪ Not implemented | — | S3.2-06 |
| 48 | DSM-DVE shall be able to record the scenario name, scenario inputs, data production time, and the associated project, platform, and system version information used in simulation operations. | ⚪ Not implemented | — | S6.4-01 |
| 49 | DSM-DVE shall generate a summary or detailed system report of design verification, analysis, and simulation results in an exportable file format whose details will be determined during the critical design phase, and shall ensure that the reports contain at least the following information:<br>1. Project information,<br>2. Platform information,<br>3. System version information,<br>4. The Core System Model used,<br>5. The Analytical Evaluation Data used and its data source,<br>6. Operation identifier and operation type,<br>7. Operation start and end time,<br>8. Evaluation result,<br>9. Findings detected,<br>10. Affected nodes and relationships,<br>11. Severity levels,<br>12. Additional information relating to the findings. | ⚪ Not implemented | — | S7.2-02 |
| 50 | DSM-DVE shall also accept analysis requests — made via user interfaces — through Build Automation Tools and a Command Line Interface (CLI); shall present status information on ongoing operations to users accessing the system and to automation clients (e.g., Jenkins); and shall ensure that analysis operations are carried out concurrently and independently of one another. | 🟡 Partial | The web API and concurrently running, independently tracked operations with status exist over Model Setup Data production; the `dsm` command only starts the server, and command line requests, the build-tool entry point and analysis requests are missing. | S7.2-01 |
| 51 | DSM-DVE shall analyze the suitability of a software unit for installation into the target environment under at least the following evaluation headings:<br>1. Structural and architectural conformance,<br>2. Interface, topic, and communication conformance,<br>3. Dependency and integration conformance,<br>4. Resource and performance sufficiency. | ⚪ Not implemented | — | S7.1-02 – S7.1-05 |
| 52 | DSM-DVE shall define each control rule used in the installation suitability evaluation with a rule identifier, evaluation heading, severity level, weight value, acceptance criterion, and blocking status; and shall classify and score the conformance categories and scoring method belonging to the rule results in a manner whose details will be determined during the critical design phase. | ⚪ Not implemented | — | S7.1-01 |
| 53 | DSM-DVE shall, upon detecting a finding with a critical severity level or a violation of a control rule defined as blocking in the evaluation profile, determine the installation result for the target environment as "non-conforming" independently of the overall conformance score, and shall transmit the decision information preventing the continuation of the production deployment pipeline to the automation client. | ⚪ Not implemented | — | S7.1-06 |
| 54 | DSM-DVE shall execute installation suitability evaluations initiated for one or more software units within the scope of the production deployment pipeline using independent operation identifiers from one another; and shall present, for each software unit, a separate conformance score, score class, blocking findings, and installation decision, as well as the aggregate operation result, in a machine-processable format to the automation client. | ⚪ Not implemented | — | S7.1-07 |

---

## Maintaining This Snapshot

The pull request that updates a story's **Status** in
[BACKLOG.md §4](../plan/BACKLOG.md) updates the requirement rows it owns and the summary
table here, per [BACKLOG.md §7](../plan/BACKLOG.md). The snapshot date and the code
cross-check note are refreshed at each release-status change
([BACKLOG.md §6](../plan/BACKLOG.md)).
