# Sequence Diagram: SD-UC-05 Perform Scope 3 assessment

Lesson 4, analysis level: how EcoTrace components interact when the Procurement Department requests a Scope 3 assessment for one supplier or one raw material category. The lifelines are the elements of the [physical design](../architecture/architecture.md); the user-facing outcomes match the five states of screen [S-F01-05](../external-design/screens/screen-spec-S-F01-05.md).

| Field | Value |
|---|---|
| Use case | UC-05 Perform Scope 3 assessment |
| Primary actor | Procurement Department |
| Version | v1 |
| FRs | FR-01-06 (Should) |

## Diagram
```mermaid
sequenceDiagram
    autonumber
    actor User as Procurement Department
    participant UI as Scope 3 assessment UI
    participant CDT as Carbon data / traceability service
    participant Store as EcoTrace carbon data store

    User->>UI: Select supplier OR raw material category
    User->>UI: Request Scope 3 assessment
    UI->>CDT: Request assessment (basis and selected target)
    CDT->>Store: Retrieve supplier-declared and calculated emissions for the scope

    alt Retrieval or aggregation fails
        Store-->>CDT: Retrieval error
        CDT-->>UI: Assessment unavailable
        UI-->>User: Show system-error notice, no category summary
    else No associated emissions found
        Store-->>CDT: No associated emissions
        CDT-->>UI: No result for the scope
        UI-->>User: Show no-associated-emissions notice
    else Associated emissions returned
        Store-->>CDT: Supplier-declared and calculated emissions
        CDT->>CDT: Aggregate emissions into Scope 3 category summary
        Note over CDT: FR-01-06 (Should)
        CDT-->>UI: Scope 3 category summary
        UI-->>User: Display Scope 3 category summary
    end
```

The `alt` fragments are **system-decided outcomes**: the data store either fails, returns nothing, or returns emissions for the selected scope. The first two branches correspond to the **System Error** and **No Associated Emissions** states of S-F01-05.

**Traceability and limits:** W1 FR-01-06 specifies only the successful path: aggregate the supplier-declared and calculated emissions associated with a supplier or material category into a Scope 3 category summary. The failure and empty-result branches are **not separate SHALL statements in W1**. They are drawn so that the diagram is not limited to the success path and so that it matches the designed screen states; they need team confirmation (see S-F01-05 open questions 7 and 8). Not decided and therefore not modelled: the Scope 3 category taxonomy, the aggregation formula, units, whether only one of the two emission sources can be returned (partial result), and retry behaviour. Sign-in and the authorization check (UC-10, FR-04-03) are preconditions, not steps of this sequence.
