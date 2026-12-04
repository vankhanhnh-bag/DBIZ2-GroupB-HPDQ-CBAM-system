# ADR-003: Platform sign-in, RBAC and audit service

> EcoTrace — HPDQ Carbon Management & Reporting System.

| Field | Value |
|---|---|
| Status | Proposed |
| Date | Lesson 4 |

**Context.** EcoTrace requires sign-in, role management, protected access and audit records (SyR-10 to SyR-12; FR-04-01 to FR-04-04).

**Decision.** Keep sign-in, roles (RBAC) and the audit log inside the platform, in the Access & audit service.

**Consequences.** The service checks requests from the web app. Platform accounts with roles are the working default; the choice between platform accounts and HPDQ corporate sign-in remains open (architecture section 5, point 5).

Source: [architecture.md](../architecture.md), original Lesson 4 proposed decision. This record reorganizes the existing proposal; it does not establish acceptance or a new decision.
