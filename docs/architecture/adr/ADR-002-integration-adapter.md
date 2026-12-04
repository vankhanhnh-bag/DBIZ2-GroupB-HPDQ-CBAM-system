# ADR-002: One integration adapter for external systems

> EcoTrace — HPDQ Carbon Management & Reporting System.

| Field | Value |
|---|---|
| Status | Proposed |
| Date | Lesson 4 |

**Context.** The physical design identifies SAP S/4HANA, Hoa Phat Logistics and the EU ETS price source as external dependencies (SyR-13 and the CBAM service). The context-diagram reconciliation remains open in architecture section 5.

**Decision.** Route all data from SAP S/4HANA, Hoa Phat Logistics and the EU ETS price source through one Integration adapter.

**Consequences.** The Integration adapter is the only architectural element that communicates with external systems. The actual interfaces and external access remain to be confirmed.

Source: [architecture.md](../architecture.md), original Lesson 4 proposed decision. This record reorganizes the existing proposal; it does not establish acceptance or a new decision.
