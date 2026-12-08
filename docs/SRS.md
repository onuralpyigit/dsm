# Software Requirements Specification (SRS)

**Definition:** The Digital System Model (DSM) is a static, architectural digital twin of a
software-intensive system. It models the system's structure and relationships as a
node-relationship graph, without running the system's applications:

* **Nodes** are system entities: software units, middleware and communication services,
  processor and console units, network components, topics and messages.
* **Relationships** are the dependency, deployment, publishing and consuming links between
  them.

Behavioral analysis does not run the components either. It overlays Analytical Evaluation
Data, derived from System Field Records or from the Scenario Generator, onto the model.

**Purpose:** The DSM's primary purpose is **architectural verification at design time**. It
statically audits:

* structural and circular dependencies;
* publisher/consumer matches;
* topic quality-of-service (QoS) conformance;
* hardware capacity conformance (CPU cores, RAM, network bandwidth);
* design patterns that violate architectural rules;
* architectural drift between the designed architecture and the runtime structure observed
  in field data.

The DSM also supports **hypothetical scenarios**. On a Working Model the user adds or removes
nodes and relationships, or changes attributes, without breaking structural integrity. The
DSM then evaluates analytically how an inactive entity, rising message density or narrowing
bandwidth propagates to dependent entities. Finally, the DSM **evaluates candidate software
units for installation** within a production deployment pipeline, before they reach the
target environment.

**Table 1. SRS Requirement Distribution**

| No | Component | Abbreviation | Role | Number of Requirements |
|---|---|---|---|---|
| 1 | Model Data Generator | DSM-MDG | Acquires source data and produces the Model Setup Data file | 22 |
| 2 | Scenario Generator | DSM-SCG | Produces synthetic data from user-defined scenarios | 7 |
| 3 | Field Data Manager | DSM-FDM | Stores and serves System Field Records | 6 |
| 4 | Analytical Data Manager | DSM-ADM | Produces Analytical Evaluation Data from field or synthetic data | 6 |
| 5 | System Model Manager | DSM-SMM | Builds the Core System Model and binds Analytical Evaluation Data to it | 20 |
| 6 | Design Verification Engine | DSM-DVE | User and automation interface; verification, analysis and evaluation | 55 |
| **TOTAL** | | | | **116** |

Data flows as follows:

```text
MDG ──Model Setup Data──▶ SMM ◀──Analytical Evaluation Data── ADM ◀── FDM (System Field Records)
                           │                                     ◀── SCG (synthetic data)
                           ▼
                          DVE  (drives MDG, SCG, FDM, ADM and SMM; reads the Core System Model)
```

**Scope:** This specification states what the DSM Computer Software Configuration Item (CSCI)
shall do:

* **§1, Conventions.** How requirements are identified, numbered, worded and traced.
* **§2, Definitions.** The terms the requirements use.
* **§3–§8, Requirements.** One section per component of Table 1.

**Citation:** Requirements are cited as the SRS numbers them: `DSM-MDG req 4`, an item
of a requirement as `DSM-MDG req 2.1`, numbering restarting at 1 in each SRS section.

---

## 1. Conventions

1. **Requirement identifiers.** A requirement is identified by its component abbreviation and
   its number within the component's section, `DSM-MDG req 4`. Item *m* of an enumerated
   requirement is cited `DSM-MDG req 2.1`, and a range `DSM-DVE req 20–30`. Code and documents
   cite requirements as `SRS DSM-MDG req 4`.
2. **Stable numbering.** Requirement numbers are never reused or shifted. A new requirement
   takes the next free number in its component, and a new item is appended to its list. A
   withdrawn requirement keeps its number and is marked *Deleted*. Wording may change; numbers
   do not.
3. **Normative words.** "Shall" marks a requirement. "At least" means that the listed items are
   mandatory and the design may add more.
4. **Deferred details.** A detail "to be determined during the critical design phase" is
   settled by an ADR and tracked in the
   [ADR Roadmap §4](adr/roadmap.md#4-critical-design-phase-register).
5. **Context.** "Context" means the selected project, platform and system version (§2).
6. **Traceability.** The [SDP §2](SDP.md#2-incremental-development-plan) assigns each
   requirement to the increment that delivers it, the
   [ADR Roadmap §5](adr/roadmap.md#5-requirement-coverage) to the ADRs that govern it, and the
   [Backlog](BACKLOG.md) to the user story that owns it, with its delivery status.

---

## 2. Definitions

**Table 2. Definitions**

| Term | Definition |
|---|---|
| Analytical Evaluation Data | Data produced by DSM-ADM from System Field Records or from synthetic data, matched to the nodes and relationships of a Core System Model, and used for behavioral analysis. |
| Automation client | A non-interactive client, such as a build automation tool (e.g. Jenkins) or the command-line interface (CLI), that submits operations and reads their status and results. |
| Candidate version | A version of a software unit that is being evaluated for installation into the target environment and is not yet part of the selected system version. |
| Context | The project, platform and system version that an operation, data set or model belongs to. |
| Core System Model | The node-relationship model of one context that DSM-SMM builds from a Model Setup Data file. DSM-DVE operations do not alter it. |
| Effective system version | The system version that the configuration management database marks as currently in effect for a project and platform. |
| Evaluation profile | The set of control rules (DSM-DVE req 52), with their weights and blocking statuses, applied in an installation suitability evaluation. |
| Finding | One detected result of a verification, analysis or evaluation operation, described by the fields of DSM-DVE req 44. |
| Model Setup Data (file) | The validated source data of one context that DSM-MDG produces and DSM-SMM consumes, saved as one file. |
| Operation | One execution of a production, model construction, verification, analysis, simulation or evaluation. It has its own operation identifier. |
| Production deployment pipeline | The automated process that builds and installs software units into the target environment and calls DSM-DVE through an automation client. |
| Software Unit Version Inventory | The list of software units, with their versions, that run in the system for one context, including any candidate versions. |
| Synthetic data | Data that DSM-SCG generates from scenario inputs in place of field records. |
| System Field Records | Telemetry and system data records collected from installed platforms and stored by DSM-FDM. |
| Traceable | Recorded together with its source, its production or upload time, the user or operation that produced it, and its context. |
| Working Model | A modifiable copy of a Core System Model, used for hypothetical structural changes (DSM-DVE req 17). |

---

## 3. Model Data Generator

DSM-MDG acquires the data the Digital System Model is built from, checks it, and saves it as a
Model Setup Data file for DSM-SMM.

1. DSM shall have a Model Data Generator (DSM-MDG) component that produces the Model Setup Data in a traceable and verifiable manner and makes it available to model construction (DSM-SMM).

2. DSM-MDG shall access at least the following external data sources for Model Setup Data production, and shall keep the data obtained from them traceable:
   1. System configuration management database,
   2. Source code repository of the system's software units and installation scripts,
   3. System Software Units Package Repository,
   4. System Network Topology Data Source.

3. DSM-MDG shall obtain the system network topology data by one of the following methods:
   1. Automatically from an external data source (file, database, etc.) whose details will be determined during the critical design phase,
   2. From network topology parameters that the user enters manually.

4. DSM-MDG shall manage the source type, source name, access method, connection address and connection credentials of each data source as configuration that the user can define and save. Credentials shall not be written into Model Setup Data files or error records.

5. DSM-MDG shall carry out every data acquisition for one context.

6. DSM-MDG shall obtain the current projects from the configuration management database.

7. DSM-MDG shall obtain the platforms of the selected project from the configuration management database.

8. DSM-MDG shall obtain the system versions of the selected project and platform from the configuration management database.

9. DSM-MDG shall mark the effective system version among the system versions obtained.

10. DSM-MDG shall record, as the Software Unit Version Inventory, the name and version of each software unit that runs in the selected context.

11. DSM-MDG shall update and record the Software Unit Version Inventory with the selected candidate versions (req 20). Every other software unit stays at the version defined in the selected system version.

12. DSM-MDG shall mark the acquisition with an error status when it detects missing data, an access error or a format incompatibility in the data obtained from the configuration management database.

13. DSM-MDG shall acquire, from the source code repository, the source code, installation scripts and configuration files of the software units in the Software Unit Version Inventory.

14. DSM-MDG shall record the file name, file path, package/version and update timestamp of each file acquired from the source code repository.

15. DSM-MDG shall mark the acquisition with the "missing data" status when a file that is mandatory to acquire from the source code repository, whose details will be determined during the critical design phase, is missing.

16. DSM-MDG shall report and record any access, authorization or integrity error in the files obtained from the source code repository.

17. DSM-MDG shall check that the mandatory fields are present in all source data, whether acquired or entered manually.

18. DSM-MDG shall record, for each failure detected by req 12 and 15–17, the status (missing data or error), the reason, the source name, the source type, the context and the time.

19. DSM-MDG shall save the result of each acquisition as a Model Setup Data file for transfer to model construction, containing at least:
    1. The context,
    2. The Software Unit Version Inventory, with candidate versions marked,
    3. The file records (req 14),
    4. The extracted content (req 21),
    5. The error records (req 18), through which data that failed a check can be identified.

20. DSM-MDG shall obtain from the System Software Units Package Repository the available versions of a software unit, from which the user selects candidate versions.

21. DSM-MDG shall extract from the acquired data at least:
    1. The system entities that DSM-SMM represents as nodes (DSM-SMM req 6),
    2. The relationships that DSM-SMM represents (DSM-SMM req 7),
    3. The processor core allocation, operating system settings and runtime environment configurations (DSM-SMM req 8),
    4. The Durability, Reliability, Lifespan and Transport Priority QoS parameters of each topic,
    5. The content definition (data schema, field names and value ranges) of each topic and message,
    6. The core count, memory size and network bandwidth of each Operator Console and Processor Unit.

22. DSM-MDG shall mark each item of req 21 that cannot be obtained from a data source as missing, and shall not substitute a generated value for it.

---

## 4. Scenario Generator

DSM-SCG produces synthetic data from user-defined scenarios, so that behavioral analysis can
run without field records.

1. DSM shall have a Scenario Generator (DSM-SCG) component that produces synthetic data from scenario inputs that the user determines, without requiring System Field Records.

2. DSM-SCG shall be the data source of all system-wide simulation processes, whose details will be determined during the critical design phase, and shall produce the synthetic data they use.

3. DSM-SCG shall let the user determine, for each scenario, at least the scope, the type, the time interval, the data density and the data types to be produced.

4. DSM-SCG shall produce synthetic data that conforms to the topic and message data schema, field naming and value ranges of the software units (DSM-MDG req 21.5).

5. DSM-SCG shall record the synthetic data it produces together with the scenario name, the production time and the context.

6. DSM-SCG shall record, traceably, the user inputs used to produce the synthetic data.

7. DSM-SCG shall make the synthetic data available to the Analytical Data Manager (DSM-ADM).

---

## 5. Field Data Manager

DSM-FDM stores, as System Field Records, the telemetry and system data records that the
system's data recording mechanism collects on installed platforms.

1. DSM shall have a Field Data Manager (DSM-FDM) component that stores and manages System Field Records centrally.

2. DSM-FDM shall let the user upload telemetry and system data records obtained from the field, and shall associate each upload with its context.

3. DSM-FDM shall record each uploaded System Field Record traceably, with its record source, upload time and context.

4. DSM-FDM shall let the user list, search and select System Field Records by at least project, platform, system version, record source and upload time.

5. DSM-FDM shall report and record any format incompatibility, integrity error or missing field detected during upload.

6. DSM-FDM shall run on storage hardware whose disk capacity will be determined during the critical design phase.

---

## 6. Analytical Data Manager

DSM-ADM turns System Field Records or synthetic data into Analytical Evaluation Data that
DSM-SMM can bind to a Core System Model.

1. DSM shall have an Analytical Data Manager (DSM-ADM) component that prepares Analytical Evaluation Data in a traceable and verifiable manner and makes it available to the System Model Manager (DSM-SMM).

2. DSM-ADM shall obtain System Field Records from DSM-FDM.

3. DSM-ADM shall obtain synthetic data from DSM-SCG.

4. DSM-ADM shall produce Analytical Evaluation Data, whose details will be determined during the critical design phase, from System Field Records or from synthetic data. It shall associate each record with the system entity or relationship it describes, and tag the data with its data source type and its context.

5. DSM-ADM shall report and record any format incompatibility or unreadable data detected in System Field Records.

6. DSM-ADM shall report and record any format incompatibility, unreadable data or missing field detected in synthetic data.

---

## 7. System Model Manager

DSM-SMM builds the Core System Model from a Model Setup Data file, binds Analytical Evaluation
Data to it, and gives DSM-DVE access to both.

1. DSM shall have a System Model Manager (DSM-SMM) component that builds, from the Model Setup Data, a node-relationship representation of the system's structure and relationships that is usable for static analysis, verification and simulation.

2. DSM-SMM shall accept, as input, the Model Setup Data files that DSM-MDG produces.

3. DSM-SMM shall check the format, schema, integrity and mandatory fields of a Model Setup Data file before building a Core System Model from it.

4. DSM-SMM shall convert Model Setup Data that passes the checks into a node-relationship Core System Model.

5. DSM-SMM shall associate each Core System Model with its context.

6. DSM-SMM shall represent at least the following system entities as nodes:
   1. System,
   2. Software Segment,
   3. Computer Software Configuration Item (CSCI),
   4. Computer Software Component (CSC),
   5. Computer Software Unit (CSU),
   6. Role,
   7. Topic,
   8. Message,
   9. Operator Console and Processor Units,
   10. Network components,
   11. Middleware Services,
   12. Services of Communication Technologies,
   13. Library.

7. DSM-SMM shall represent at least the following relationship types:
   1. Running on an Operator Console or Processor Unit,
   2. Using a Middleware or Communication Service,
   3. Publishing data,
   4. Consuming data,
   5. Depending on a library or software unit,
   6. Assignment of a software unit to a role,
   7. Containment in the system hierarchy (System › Software Segment › CSCI › CSC › CSU),
   8. Connection of an Operator Console or Processor Unit to a network component.

8. DSM-SMM shall represent at least the following as queryable attributes:
   1. The processor core allocation of each software unit,
   2. The operating system settings of each Operator Console and Processor Unit,
   3. The runtime environment configuration (JVM, etc.) of each software unit,
   4. The QoS parameters of each topic (DSM-MDG req 21.4),
   5. The core count, memory size and network bandwidth of each Operator Console and Processor Unit.

9. DSM-SMM shall report and record any missing entity or invalid relationship detected while building a Core System Model.

10. DSM-SMM shall accept, as input, the Analytical Evaluation Data that DSM-ADM produces.

11. DSM-SMM shall associate the Analytical Evaluation Data with its context and with a Core System Model. It shall match the record, telemetry and synthetic data to the corresponding nodes and relationships and bind it to them.

12. DSM-SMM shall preserve whether the Analytical Evaluation Data was produced from System Field Records or from synthetic data.

13. DSM-SMM shall bind Analytical Evaluation Data without altering the nodes and relationships of the Core System Model, and shall keep the two separable.

14. DSM-SMM shall report and record the records of the Analytical Evaluation Data that match no node or relationship, and the nodes and relationships that no record matches.

15. DSM-SMM shall record, for each Core System Model, the Model Setup Data file used, the creation time, the context and the model status ("building", "ready" or "failed").

16. DSM-SMM shall make each Core System Model available to DSM-DVE.

17. DSM-SMM shall let DSM-DVE access the nodes, the relationships and the Analytical Evaluation Data bound to them.

18. DSM-SMM shall keep model integrity and query consistency when multiple user sessions read and write the same Core System Model concurrently.

19. DSM-SMM shall run production deployment pipeline operations, and the analysis and simulation operations of a number of users that will be determined during the critical design phase, concurrently and independently of one another.

20. DSM-SMM shall build a separate Core System Model for each installation suitability evaluation, using the candidate versions under evaluation together with the other software units of the target system version.

---

## 8. Design Verification Engine

DSM-DVE is the interface through which users and automation clients drive the other
components. It also runs the verification, analysis and evaluation operations on the model.

1. DSM shall have a Design Verification Engine (DSM-DVE) component that lets the user interact with the DSM components to perform design verification, static analysis and evaluation operations, and presents the results of those operations.

2. DSM-DVE shall interact with DSM-MDG, DSM-SCG, DSM-FDM, DSM-ADM and DSM-SMM.

3. DSM-DVE shall authenticate users by username and password against a defined LDAP directory service. It shall admit only authenticated users, each limited to the actions their role authorizes; the role authorizations will be determined during the critical design phase.

4. DSM-DVE shall let the user select the project, platform and system version to work on, and shall distinctly display the effective system version of the selected project and platform.

5. DSM-DVE shall list the Model Setup Data files of the selected context and let the user select the file to use.

6. DSM-DVE shall let the user start a Model Setup Data production, optionally with candidate versions (DSM-MDG req 11), and cancel it. It shall show the production's status as "in progress", "successful", "failed" or "cancelled".

7. DSM-DVE shall display the accessibility status of each data source in use, with the time of its last check, refreshed at an interval that will be determined during the critical design phase.

8. DSM-DVE shall display the missing data, access, authorization, format and integrity errors detected during Model Setup Data production, with their error records (DSM-MDG req 18).

9. DSM-DVE shall let the user start building a Core System Model from the selected Model Setup Data file, and shall show the result as "successful" or "failed".

10. DSM-DVE shall let the user choose the data source of the Analytical Evaluation Data as one of:
    1. System Field Records,
    2. Synthetic data from DSM-SCG.

11. DSM-DVE shall let the user select the System Field Records to use when the source is System Field Records.

12. DSM-DVE shall let the user enter the scenario inputs of DSM-SCG req 3 when the source is synthetic data.

13. DSM-DVE shall let the user start and track a synthetic data production and view the errors raised during it.

14. DSM-DVE shall let the user start and track an Analytical Evaluation Data production and view the errors raised during it.

15. DSM-DVE shall perform design verification and analysis operations without altering the nodes and relationships of the Core System Model.

16. DSM-DVE shall display the context of the Analytical Evaluation Data bound to a Core System Model, and the matching status of its records against the nodes and relationships (DSM-SMM req 14).

17. DSM-DVE shall let the user make structural changes on a Working Model derived from a Core System Model without breaking its structural integrity: at least adding and removing nodes, adding and removing relationships, and updating node and relationship attributes. It shall run design verification and analysis operations on the changed Working Model.

18. DSM-DVE shall be able to perform analyses on the Core System Model alone, without Analytical Evaluation Data.

19. DSM-DVE shall analyze, on the Core System Model, the structural dependencies, communication connections and runtime environment relationships between system entities.

20. DSM-DVE shall verify the topic QoS parameters on the Core System Model against rules that will be determined during the critical design phase, and shall detect incompatibilities in at least:
    1. Durability,
    2. Reliability,
    3. Lifespan,
    4. Transport Priority.

21. DSM-DVE shall verify publisher and consumer matches of topics on the Core System Model, and shall detect at least:
    1. A topic with no publisher,
    2. A topic with no consumer,
    3. Topics of the same name whose content definitions differ.

22. DSM-DVE shall verify, on the Core System Model, that the source, destination, message and direction of each communication between external systems and the middleware are mutually consistent, for the communication services in scope, which will be determined during the critical design phase.

23. DSM-DVE shall verify, on the Core System Model, the distribution of software units across Operator Console and Processor Units against load-balancing rules that will be determined during the critical design phase.

24. DSM-DVE shall verify the processor core allocation of software units on the Core System Model against rules that will be determined during the critical design phase, and shall detect at least:
    1. A Processor Unit whose total allocated cores exceed its core capacity,
    2. The same cores allocated to multiple applications in conflict,
    3. An application required to run with high performance that has no dedicated cores.

25. DSM-DVE shall verify, on the Core System Model, the operating system settings of Operator Console and Processor Units against rules that will be determined during the critical design phase and against the processor core allocation.

26. DSM-DVE shall verify, on the Core System Model, the memory allocation parameters in the runtime environment configurations of software units against rules that will be determined during the critical design phase.

27. DSM-DVE shall detect, on the Core System Model, inconsistencies among processor core allocation, operating system settings and runtime environment configurations that could cause resource contention or bottlenecks, by criteria that will be determined during the critical design phase.

28. DSM-DVE shall detect circular dependencies between software units on the Core System Model.

29. DSM-DVE shall detect disconnected, missing, invalid or unmatched structural relationships between nodes of the Core System Model.

30. DSM-DVE shall detect, on the Core System Model, design patterns that violate architectural rules that will be determined during the critical design phase.

31. DSM-DVE shall be able to perform analyses using Analytical Evaluation Data produced from synthetic data.

32. DSM-DVE shall analyze the message flow direction, message count, data volume and messaging frequency between nodes, using Analytical Evaluation Data produced from synthetic data.

33. DSM-DVE shall evaluate the effects on the Core System Model of a node or relationship becoming inactive, using Analytical Evaluation Data produced from synthetic data.

34. DSM-DVE shall perform design-time traffic analysis using Analytical Evaluation Data produced from synthetic data. It shall evaluate the effect of simulated load on system entities and relationships for at least:
    1. An increase in topic or message density,
    2. A change in topic or message publishing or consumption behavior.

35. DSM-DVE shall determine, using Analytical Evaluation Data produced from synthetic data, how simulated fault, load, communication interruption or bandwidth narrowing propagates to dependent nodes. It shall identify the directly and indirectly affected nodes and relationships and the propagation path.

36. DSM-DVE shall determine, from a simulation, the system entities with the highest resource usage or the most intensive messaging, and shall present them as summary evaluation indicators.

37. DSM-DVE shall be able to perform analyses using Analytical Evaluation Data produced from System Field Records.

38. DSM-DVE shall analyze on the Core System Model, using Analytical Evaluation Data produced from System Field Records, at least:
    1. Operational and health status,
    2. Processor, memory, storage and network usage,
    3. Errors, warnings, restarts and timeouts,
    4. Message flow direction, message count, data volume and messaging frequency,
    5. Communication latency, message loss and successful transmission rates,
    6. Topic publishing and consumption activity.

39. DSM-DVE shall compare the nodes and relationships of the Core System Model with the runtime entities and relationships observed in Analytical Evaluation Data produced from System Field Records, and shall detect at least the following kinds of architectural drift:
    1. Entities and relationships in the Core System Model that are not observed at runtime,
    2. Entities and relationships observed at runtime that are not in the Core System Model,
    3. Entities and relationships whose attributes differ between the Core System Model and the runtime data.

40. DSM-DVE shall analyze the event records associated with nodes and relationships in Analytical Evaluation Data produced from System Field Records.

41. DSM-DVE shall determine, from a field-data analysis, the system entities with the highest resource usage or the most intensive messaging, and shall present them as summary evaluation indicators.

42. DSM-DVE shall classify each design verification and analysis result as "conforming" or "non-conforming" according to rules and metrics that will be determined during the critical design phase.

43. DSM-DVE shall let the user search the node-relationship structure for a system entity or relationship and filter the results by type, project, platform, system version or software unit; and shall let the user zoom in, zoom out and pan the structure, select nodes and relationships, and display their attributes.

44. DSM-DVE shall present each finding with at least:
    1. Finding identifier,
    2. Finding type,
    3. Description,
    4. Affected system entity or relationship,
    5. Related verification rule or acceptance criterion,
    6. Supporting data or evidence,
    7. Severity level: informational, low, medium, high or critical.

45. DSM-DVE shall record, and display to the user, the cause-and-effect relationships between related findings of the same operation.

46. DSM-DVE shall let the user sort and filter findings by operation type, evaluation result, finding type, severity level, project, platform, system version or affected node.

47. DSM-DVE shall record the error cause, the interrupted stage and the error time of any design verification, analysis or simulation operation that fails.

48. DSM-DVE shall record, for each simulation operation, the scenario name, the scenario inputs, the data production time and the context.

49. DSM-DVE shall generate a summary or detailed report of design verification, analysis and simulation results in an exportable file format that will be determined during the critical design phase. Each report shall contain at least:
    1. Project,
    2. Platform,
    3. System version,
    4. The Core System Model used,
    5. The Analytical Evaluation Data used and its data source,
    6. Operation identifier and operation type,
    7. Operation start and end time,
    8. Evaluation result,
    9. Findings,
    10. Affected nodes and relationships,
    11. Severity levels,
    12. Additional information on the findings.

50. DSM-DVE shall accept the analysis requests available in its user interface also from build automation tools and from a command-line interface (CLI); shall present the status of every ongoing operation both to interactive users and to automation clients (e.g. Jenkins), whichever client started it; and shall run analysis operations concurrently and independently of one another.

51. DSM-DVE shall evaluate, on the Core System Model built for the evaluation (DSM-SMM req 20), whether a software unit is suitable for installation into the target environment, under at least the following headings:
    1. Structural and architectural conformance,
    2. Interface, topic and communication conformance,
    3. Dependency and integration conformance,
    4. Resource and performance sufficiency.

52. DSM-DVE shall define each control rule of an installation suitability evaluation by rule identifier, evaluation heading, severity level, weight, acceptance criterion and blocking status. It shall classify and score the rule results by a method that will be determined during the critical design phase.

53. DSM-DVE shall decide the installation result as "non-conforming", whatever the overall conformance score, when it detects a critical finding or a violation of a blocking rule in the evaluation profile. It shall send the automation client the decision that stops the production deployment pipeline.

54. DSM-DVE shall run the installation suitability evaluations of one or more software units in a production deployment pipeline under independent operation identifiers. It shall report to the automation client, in a machine-processable format that will be determined during the critical design phase:
    * for each software unit, its conformance score, score class, blocking findings and installation decision;
    * the aggregate result of the operation.

55. DSM-DVE shall let the user add a Model Setup Data file produced elsewhere to the selected context, after checking that the file is a Model Setup Data file of that context.
