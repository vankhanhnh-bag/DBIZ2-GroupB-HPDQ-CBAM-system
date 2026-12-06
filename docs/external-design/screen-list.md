# Screen List: EcoTrace


Screen ID pattern: `S-<feature>-<nn>`. Shared screens use `S-F00-<nn>`.

| Screen ID | Screen name | Actor | Feature | Shown when (purpose) | Entry points | Use cases / FRs served | Priority | Screen spec |
|---|---|---|---|---|---|---|---|---|
| S-F00-01 | Sign in | All Users | F-04 | A user who is not authenticated opens EcoTrace or requests a protected destination. | EcoTrace sign-in entry; redirect from a protected page when no valid session exists. | UC-10 Authenticate and Sign In; FR-04-01; shared access/authorization gate FR-04-03. | Must | `screens/screen-spec-S-F00-01.md` |
| S-F01-01 | Shipment-level PCF Calculation | Export Sales & Marketing | F-01 | User selects a shipment to calculate, store and review its shipment-level product carbon footprint from batch carbon intensities and applicable logistics emissions. | EcoTrace workspace > Shipment PCF; may also be opened when preparing missing PCF data for CBAM estimation. | UC-04 Calculate shipment-level PCF; FR-01-05, FR-01-09 | Must | `screens/screen-spec-S-F01-01.md` |
| S-F01-02 | Supplier & Raw Material Carbon Data Entry | Procurement & Raw Materials Dep. | F-01 | User needs to submit a supplier delivery together with the supplier's raw material carbon data. | EcoTrace workspace > Supplier Carbon Data. | UC-01 Submit supplier & raw material carbon data; FR-01-01 | Must | `screens/screen-spec-S-F01-02.md` |
| S-F01-03 | GHG Methodology & Emission Factor Library | Sustainability & ESG Dep. | F-01 | User needs to add or update a GHG methodology version or an emission factor used in carbon calculations. | EcoTrace workspace > GHG Methodology & Emission Factors. | UC-02 Manage GHG methodology & emission factors; FR-01-02 | Must | `screens/screen-spec-S-F01-03.md` |
| S-F01-04 | Batch Carbon Intensity | Production Dep. | F-01 | User wants to see the carbon intensity of a production batch and the data sources behind it. | EcoTrace workspace > Batch Carbon Intensity. | UC-03 Access batch carbon intensity; FR-01-03, FR-01-04 | Must | `screens/screen-spec-S-F01-04.md` |
| S-F01-05 | Scope 3 Assessment | Procurement & Raw Materials Dep. | F-01 | User wants to assess Scope 3 emissions for a supplier or a raw material category. | EcoTrace workspace > Scope 3 Assessment. | UC-05 Perform Scope 3 assessment; FR-01-06 | Should | `screens/screen-spec-S-F01-05.md` |
| S-F01-06 | Carbon Traceability Record | Sustainability & ESG Dep. | F-01 | User wants to follow a shipped product batch back through production to its raw material sources. | EcoTrace workspace > Carbon Traceability. | UC-06 View carbon traceability record; FR-01-07, FR-01-08 | Must | `screens/screen-spec-S-F01-06.md` |
| S-F02-01 | CBAM Estimation & Analysis | Export Sales & Marketing Dep.; Procurement & Raw Materials Dep. | F-02 | User wants to estimate the CBAM cost of a shipment and review supporting detail before quoting or purchasing | Sidebar nav "CBAM & Carbon Cost > CBAM Estimation"; Home dashboard shortcut | UC-07; Core: FR-02-01–09 (Must); Optional: FR-02-10–12 (Should), FR-02-13 (Could) | Must | `screens/screen-spec-S-F02-01.md` |
| S-F02-02 | CBAM Regulatory Settings | Compliance / Product Owner | F-02 | User wants to see which CBAM rule set is currently active and which are scheduled, before deciding to create or edit one | Sidebar nav "CBAM & Carbon Cost > Regulatory Settings" | UC-08; FR-02-14 | Must | `screens/screen-spec-S-F02-02.md` |
| S-F02-03 | CBAM Regulatory Rule Set Editor | Compliance / Product Owner | F-02 | User is creating a new rule set, or editing an existing draft, before validating and activating it | "Create new rule set" button on S-F02-02; "Edit" on a draft row in S-F02-02 | UC-08; FR-02-15, FR-02-16, FR-02-17 | Must | `screens/screen-spec-S-F02-03.md` |
| S-F03-01 | Green Steel Filter & Comparison Criteria | Customers / Procurement | F-03 | When the user selects criteria (category, steel grade, destination) to filter products | Main Menu / Home Page | UC-09 (FR-03-01, FR-03-02) | Must | `screens/screen-spec-S-F03-01.md` |
| S-F03-02 | Green Steel Comparison & Recommendation Board | Customers / Procurement | F-03 | When the system has calculated scores and returned comparison results & optimal product recommendations |From S-F03-01 after clicking filter/compare | UC-09 (FR-03-03, FR-03-04) | Must | `screens/screen-spec-S-F03-02.md` |
| S-F04-01 | User & Access Management | System Admin |F-04|A System Admin opens the administration area to perform the user/access-administration use case (UC-11).|After successful sign-in and authorization; Platform / Access menu.|UC-11 (working label: Manage User Access); FR-04-02 and FR-04-03.| Must |`screens/screen-spec-S-F04-01.md`|
|S-F04-02|Audit Log Viewer|System Admin; Auditor|F-04|A System Admin or Auditor opens the audit area to review system activity recorded by EcoTrace (UC-12).|After successful sign-in and authorization; Platform / Audit Logs menu.|UC-12 (working label: Review Audit Logs); FR-04-04 and FR-04-03.|Must|`screens/screen-spec-S-F04-02.md`|


## Modals and overlays

| Modal | Opened from screen | Purpose |
|---|---|---|
| M-F01-01 Download supplier delivery sample file | S-F01-02 | Let Procurement download `supplier-delivery-sample.csv`, a template containing the four FR-01-01 fields (supplier identity, raw material type, quantity and supplier-declared carbon data), to prepare supplier delivery data for upload. The modal is opened by the **Sample file** link (Element 15); it is an overlay, not a separate screen. |
| M-F02-01 Share CBAM result | S-F02-01 | Create a shareable, access-controlled link to the current estimate (FR-02-13) |
| M-F02-02 View assumptions | S-F02-01 | Show the full list of regulation version, price reference date and calculation method used (part of FR-02-09) |
| M-F02-03 Confirm rule set activation | S-F02-03 | Confirm a system-wide rule-set change before FR-02-17 takes effect; new estimates use the applicable version by effective date and previous versions are preserved |
| M-F03-01 View Calculation Breakdown | S-F03-02 | Show detailed weighted scoring breakdown, carbon intensity factors, and CBAM cost components for a selected green steel option |

## What is deliberately not a screen

| Candidate | Why it is not a screen |
|---|---|
| "M-F01-01 Download supplier delivery sample file" | Modal overlay opened from S-F01-02 by the Sample file link (Element 15); it is documented in the Modals and overlays table and does not receive a separate Screen ID. |
| "Comparison loading state" | Loading state while fetching product profiles and calculating scores from the backend|
| "Data entry validation errors" | Error state of S-F01-02 and S-F01-03 (FR-01-01, FR-01-02) |
| "Batch carbon intensity calculation" | Runs in the background (FR-01-03); the result is shown on S-F01-04 |
| "Traceability linkage maintenance" | Runs in the background when records are created (FR-01-07); the result is shown on S-F01-06 |
| "Invalid credentials" | Error state of S-F00-01 (Sign In) |
| "Access denied" | Access-control result/state of the requested screen (FR-04-03); it is not a separate screen |
| "Audit log access denied" | Error/authorization state of S-F04-02 (Audit Log Viewer) |
