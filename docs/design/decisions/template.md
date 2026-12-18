# ADR-NNNN: {Short title of the problem and the chosen solution}

| Field | Value |
|---|---|
| Status | {Proposed \| Accepted \| Rejected \| Superseded by [ADR-NNNN](NNNN-title.md)} |
| Date | {YYYY-MM-DD of the last status change} |
| Deciders | {people who took the decision} |
| Consulted | {people or teams whose opinion was sought} |
| Traces | {SRS requirements, e.g. DSM-SMM req 18–19, DSM-DVE req 50} |
| Settles | {SRS clauses deferred to the critical design phase, e.g. DSM-MDG req 15 (see [ADR Roadmap §4](roadmap.md#4-critical-design-phase-register)), or —} |
| Decide by | {decision date and consuming SDP increment, from [ADR Roadmap §3](roadmap.md#3-decision-schedule)} |
| Supersedes | {[ADR-NNNN](NNNN-title.md) or —} |

<!-- The English file is the authoritative text; its Turkish translation is the sibling NNNN-title.tr.md, updated in the same pull request. Cite requirements as the SRS numbers them: DSM-MDG req 4, DSM-MDG req 2.1. -->

## Context and Problem Statement

{Describe the context and the problem in two or three sentences, or as a question. Cite the SRS requirements, the SDP increment that consumes the decision, and any clause the SRS defers "to the critical design phase".}

## Decision Drivers

* {Driver 1, e.g. a requirement (DSM-DVE req 54)}
* {Driver 2, e.g. a constraint (offline target host, existing code in a component package)}
* {…}

## Considered Options

* {Option 1, e.g. a choice listed in SDP §5}
* {Option 2, e.g. an implementation already in a component package}
* {Option 3}

## Decision Outcome

Chosen option: "{Option N}", because {justification: which drivers it satisfies, which knock-out criterion it meets, or why it is better than the others}.

### Consequences

* Good, because {positive consequence, e.g. a requirement now satisfiable, simpler deployment}
* Bad, because {negative consequence, e.g. migration work, a new dependency to operate}
* {Follow-up work: deferred clauses to mark settled in ADR Roadmap §4, code to change}

### Confirmation

{How compliance with this decision is checked: a pytest test, an item in the Test or Demo of the consuming SDP increment, or a review checklist item.}

## Pros and Cons of the Options

### {Option 1}

{Example, description or link to more information}

* Good, because {argument}
* Neutral, because {argument}
* Bad, because {argument}

### {Option 2}

{…}

## More Information

{Links to related ADRs, SRS requirements, SDP sections, code paths, prototypes or measurements. State any condition under which this decision should be revisited.}
