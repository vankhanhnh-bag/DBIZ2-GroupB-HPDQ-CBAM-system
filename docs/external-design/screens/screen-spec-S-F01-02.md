# Screen Spec: S-F01-02 Supplier & Raw Material Carbon Data Entry

> **Product:** EcoTrace — HPDQ Carbon Management & Reporting System  
> **Status:** Draft for team review  
> **Source of truth:** UC-01, SD-UC-01, AD-UC-01, FR-01-01 in W1, Screen List and UI Conventions.

| Field | Value |
|---|---|
| Screen ID | S-F01-02 |
| Screen name | Supplier & Raw Material Carbon Data Entry |
| Actor | Procurement & Raw Materials Department (called Procurement Department in UC-01 / SD-UC-01) |
| Priority | Must |
| Feature | F-01 Carbon Traceability & Product Carbon Footprint Management |
| Use case | UC-01 Submit supplier & raw material carbon data |
| Activity diagram | AD-UC-01 — submit delivery, validate required information, correct/resubmit when invalid, store the record, review success/failure outcome |
| Sequence diagram | SD-UC-01 — submit supplier delivery; validate; store; return success or failure outcome |
| Linked requirement | FR-01-01 (Must) |
| Mockup / Figma plugin | [Five numbered state mockups in §2](#2-mockup) — Default, Loading / Submitting, Success, Validation Error and Save Failure. Figma plugin task: **EcoTrace — Build S-F01-02 States**; creates five editable state frames on page **02 — F-01 Supplier & Raw Material Carbon Data Entry**. The Default state also contains **Upload files** (Element 14) and **Sample file** (Element 15); Sample file opens the **Download sample file** modal (Elements 16–28), which is an overlay on S-F01-02, not a separate screen or one of the five primary states. |
| Inputs | Supplier identity; raw material type; quantity; supplier-declared carbon data |
| Important limitation | Exact validation rules, quantity/carbon units, supplier lookup method, and post-save-failure input retention are not defined in the current source documents. |

## 1. Purpose

**Shown when:** an authorized Procurement & Raw Materials Department user opens Supplier & Raw Material Data Entry to submit a supplier delivery together with the supplier's raw-material carbon information.

**The user provides:** supplier identity, raw material type, quantity, and supplier-declared carbon data for the delivery.

**The system does:** validate the submitted delivery information; if it is complete and valid, store the supplier/raw-material carbon record and return a submission outcome. If information is missing or invalid, the system returns validation feedback so Procurement can correct and resubmit.

**The user leaves this screen when:** they review a successful submission outcome, review an unsuccessful save outcome, or navigate to another permitted workspace feature. The current UC-01 flow does not specify a dedicated post-submit destination.

## 2. Mockup

<img width="1440" height="1024" alt="image" src="img/S-F01-02%20%E2%80%94%20Default.png" />

**Default, numbered**

<img width="1440" height="1024" alt="S-F01-02 — Default - numbered" src="img/S-F01-02%20%E2%80%94%20Default%20-%20numbered.png" />

**Loading, numbered**

<img width="1440" height="1024" alt="S-F01-02 — Loading · Submitting - numbered" src="img/S-F01-02%20%E2%80%94%20Loading%20%C2%B7%20Submitting%20-%20numbered.png" />
 
**Success, numbered**

<img width="1440" height="1024" alt="S-F01-02 — Success - numbered" src="img/S-F01-02%20%E2%80%94%20Success%20-%20numbered.png" />

**Error, numbered**

<img width="1440" height="1024" alt="S-F01-02 — Validation Error - numbered" src="img/S-F01-02%20%E2%80%94%20Validation%20Error%20-%20numbered.png" />

**Save failure, numbered**

<img width="1440" height="1024" alt="S-F01-02 — Save Failure - numbered" src="img/S-F01-02%20%E2%80%94%20Save%20Failure%20-%20numbered.png" />

**Additional Default-state controls and modal**

- **Element 14 — Upload files:** secondary file-selection control alongside the primary submission action.
- **Element 15 — Sample file:** link beside Upload files. Activating it opens the modal below.
- **M-F01-01 Download supplier delivery sample file modal:** a modal overlay on S-F01-02. It displays the `supplier-delivery-sample.csv` template, its four FR-01-01 columns and the Download CSV template / Cancel actions. It is not a separate Screen ID and does not change the five primary states of S-F01-02.
- The modal footer currently contains the note “Visual modal component — wire the actions in the application prototype.” This is a design annotation, not end-user content, and should be removed from the production UI.

## 3. Element inventory

| # | Element | Type | Content / data source | Required | Validation / behaviour |
|---|---|---|---|---|---|
| 1 | Application shell | Sidebar + top bar | EcoTrace navigation; signed-in role / department | Yes | Use the standard operational-user sidebar: Overview, F-01 / F-02 / F-03 destinations and Help & Support. Do not show F-04 admin links on this screen. Sign-in is not a sidebar item; F-04 navigation is reserved for authorized System Admins / Auditors (FR-04-03). |
| 2 | Breadcrumb and page title | Header | Carbon Traceability & PCF / Supplier & Raw Material Data | Yes | Identifies the current screen. |
| 3 | Supplier identity | Text input / searchable select (control type TBD) | Supplier identity supplied by Procurement for the delivery (FR-01-01) | Yes | Must capture the supplier identity. Whether users select an existing supplier or enter free text is not defined. |
| 4 | Raw material type | Select / text input (control type TBD) | Raw material type supplied by Procurement for the delivery (FR-01-01) | Yes | Must capture the material type. The controlled vocabulary / allowed values are not defined. |
| 5 | Quantity | Numeric input | Delivery quantity supplied by Procurement (FR-01-01) | Yes | Must capture quantity. Permitted units, decimal precision and range checks are not defined. |
| 6 | Supplier-declared carbon data | Input / structured data field (control type TBD) | Carbon data declared by the supplier for this delivery (FR-01-01) | Yes | Must capture the supplier-declared carbon data. Its precise schema, unit, basis and validation range are not defined. |
| 7 | Submit supplier delivery | Primary button | Static action label | Yes | Sends the four input groups for validation and storage. Do not add additional required fields unless approved in the data contract. |
| 8 | Validation feedback | Error banner / field feedback | Validation errors returned by the system (SD-UC-01, AD-UC-01) | Conditional | Explain that information is missing or invalid and direct the user to correct affected fields. Exact field-level messages depend on validation rules. |
| 9 | Submission progress | Loading indicator / disabled button | Submission request in progress | Conditional | Prevent duplicate submission while the request is pending. This is a transient UI state, not a persisted record status. |
| 10 | Save-failure feedback | Error banner | Save failure outcome returned by the service / store (SD-UC-01, AD-UC-01) | Conditional | Clearly state that the delivery record was not saved. Do not imply successful persistence. |
| 11 | Success confirmation | Success banner / confirmation panel | Save confirmation returned by the data store through the service (SD-UC-01) | Conditional | Confirm that the supplier/raw-material carbon record was stored. Do not invent a generated record ID or timestamp. |
| 12 | Captured data summary | Read-only summary | The four submitted values | Success state | Show values returned / confirmed by the saved record. If actual values are not available in the response contract, do not fabricate them. |
| 13 | Submission flow | Read-only process-flow panel / ordered stepper | Three stages from UC-01: (1) Validate delivery information — Supplier carbon API; (2) Store supplier/raw-material carbon record — EcoTrace carbon data store; (3) Return submission outcome — submission result sent to the Supplier carbon entry form / Procurement Department (SD-UC-01, AD-UC-01, FR-01-01) | Yes — informational flow panel remains visible on the screen | Show the three stages in order. Storage is attempted only when the submitted information passes validation. If validation fails, return validation errors and request correction; the user may correct and resubmit, and the storage stage is not reached for that failed attempt. If storage succeeds, return the successful-submission confirmation; if storage fails, return the unsuccessful outcome (**Submission not saved**) and do not imply that a record was saved. The panel is explanatory, not an interactive control or a record-status indicator. Do not imply automatic retry after a save failure. |
| 14 | Upload files | Secondary button / file-input trigger | A supplier-delivery data file selected by Procurement | Proposed UI addition; confirm scope | Opens the system file picker so the user can choose a file. Accepted formats, file-size limits, parsing rules, row-level validation, duplicate handling, partial-import behaviour and upload outcome are not specified by FR-01-01; do not imply that a selected file has been validated or saved until those behaviours are defined. |
| 15 | Sample file | Text link | Downloadable CSV template named `supplier-delivery-sample.csv` | Yes — helper action in the current design | Opens the **Download sample file** modal (Elements 16–28). It does not download the file directly. |
| 16 | Modal backdrop / overlay | Modal overlay | Dims the S-F01-02 screen while the sample-file dialog is open | Conditional | Blocks visual focus on the underlying screen. Clicking the backdrop to dismiss the modal is not specified; do not assume this behaviour. |
| 17 | M-F01-01 Download supplier delivery sample file dialog | Modal container | Dialog containing the file card, template-column mapping, guidance note and actions | Conditional | Opens when Element 15 is activated. Remains part of S-F01-02; it is not a separate screen or Screen ID. |
| 18 | Modal title | Dialog heading | “Download sample file” | Conditional | Identifies the purpose of the dialog. |
| 19 | Modal description | Supporting text | “Use this template to prepare supplier delivery data for upload.” | Conditional | Explains how the sample template is intended to be used. |
| 20 | Close modal | Icon button | Close (X) icon in the top-right corner of the dialog | Conditional | Closes the dialog without downloading the template. |
| 21 | CSV template file card | File information card | CSV icon; `supplier-delivery-sample.csv`; metadata “CSV template · 4 columns · Opens in Excel”; CSV format label | Conditional | Identifies the file offered by the modal. The card is informational; the explicit download action is Element 27. |
| 22 | Template columns heading | Section heading | “Template columns” | Conditional | Introduces the CSV-to-form-field mapping. |
| 23 | Template columns description | Supporting text | “The four required data groups in FR-01-01” | Conditional | Connects the template schema to the four data groups in the requirement. |
| 24 | CSV column mapping table | Data table | Two columns — “CSV column” and “Required field” — with four rows: `supplier_identity` → Supplier identity; `raw_material_type` → Raw material type; `quantity` → Quantity; `supplier_declared_carbon_data` → Supplier-declared carbon data | Conditional | Contains exactly the four FR-01-01 data groups. Do not add unit, date, supplier code or other columns unless approved in the data contract. |
| 25 | Template guidance banner | Informational banner | “The template contains only the four FR-01-01 fields. Enter values as supplied; units and detailed validation rules are not prescribed here.” | Conditional | Clarifies the scope of the template; it must not imply unapproved unit or validation rules. |
| 26 | Cancel | Secondary button | “Cancel” | Conditional | Closes the modal without downloading the CSV template. |
| 27 | Download CSV template | Primary button | “Download CSV template” | Conditional | Initiates download of `supplier-delivery-sample.csv`. The downloaded CSV columns must match Element 24. |
| 28 | Prototype-only note | Design annotation | “Visual modal component — wire the actions in the application prototype.” | Prototype-only; not end-user UI | Keep as a Figma/design annotation only, or remove it before production. Do not render this instruction to Procurement users. |

## 4. States

**Modal ID:** M-F01-01 — Download supplier delivery sample file. This overlay is opened from Element 15 (Sample file) and contains Elements 16–28; it is not a separate screen or a sixth primary state.

The five states below map to the initial form and the outcomes described by SD-UC-01 / AD-UC-01. Loading is a transient presentation state between the user submission and the system outcome.

| State | What the user sees | Trigger | Source / notes |
|---|---|---|---|
| **1. Default — Ready to submit** | Empty form with four labelled inputs: Supplier identity, Raw material type, Quantity, and Supplier-declared carbon data. Primary action: **Submit supplier delivery**. | Procurement opens S-F01-02. | FR-01-01 defines the four data groups; AD-UC-01 starts with submission of supplier delivery information. |
| **2. Loading — Submitting** | The entered form remains visible; inputs are temporarily disabled; the primary button shows **Submitting…** with a progress indicator. A neutral message explains that EcoTrace is validating and submitting the delivery. | User selects **Submit supplier delivery** and the request is being processed. | Transient feedback inferred from the request/response sequence. No new persisted business status is introduced. |
| **3. Validation Error — Correction required** | Error banner: **Some delivery information is missing or invalid.** Supporting text: **Review the validation feedback, correct the affected fields, and submit again.** Form remains editable; primary action returns to **Submit supplier delivery**. Field-level feedback is shown only for fields identified by the validator. | The system determines that required delivery information is missing or invalid. | SD-UC-01 validation alternative; AD-UC-01 decision d1 [no] and correction loop. Exact mandatory-field logic and error messages remain TBD. |
| **4. Save Failure — Submission not saved** | Error banner: **Submission not saved.** Supporting text: **EcoTrace could not store this supplier delivery record. No record was saved.** The screen does not show a successful confirmation. | Information passed validation, but storage returned a failure outcome. | SD-UC-01 save-failure alternative; AD-UC-01 decision d2 [no]. AD-UC-01 ends after the unsuccessful outcome and does not specify a save-failure retry. Whether the entered values remain on screen is an open question. |
| **5. Success — Submission saved** | Success banner: **Supplier delivery submitted successfully.** A read-only confirmation area summarises Supplier identity, Raw material type, Quantity and Supplier-declared carbon data using the values from the successful submission. | The data store confirms that the record was stored successfully. | SD-UC-01 save-success alternative; AD-UC-01 decision d2 [yes], followed by confirmation and Procurement review. The confirmation wording is a team-confirmed outcome, not a separate SHALL sentence in W1. |

**Modal note:** Opening Element 15 displays Elements 16–28 as an overlay while the underlying screen remains in the Default state. The modal is not a sixth primary screen state and does not introduce a new Screen ID.

## 5. Interactions and navigation

| # | Element | User action | System response | Goes to screen |
|---|---|---|---|---|
| 1 | Supplier identity | Enters or selects supplier identity | Retains the supplied identity as part of the delivery input. | Stays on S-F01-02 |
| 2 | Raw material type | Enters or selects material type | Retains the supplied material type as part of the delivery input. | Stays on S-F01-02 |
| 3 | Quantity | Enters delivery quantity | Retains the supplied quantity. | Stays on S-F01-02 |
| 4 | Supplier-declared carbon data | Enters supplier-declared carbon data | Retains the declared data for submission. | Stays on S-F01-02 |
| 5 | Submit supplier delivery | Clicks | Sends the four data groups for system validation; loading feedback is shown while processing. | Stays on S-F01-02 |
| 6 | Validation feedback | Reviews errors, corrects affected fields and submits again | System validates the corrected information. The validation loop can repeat; the number of retries is not specified. | Stays on S-F01-02 |
| 7 | Save-failure outcome | Reviews unsuccessful submission outcome | System indicates that the record was not saved. No retry action is defined in AD-UC-01. | Stays on S-F01-02 / user navigates away |
| 8 | Success confirmation | Reviews successful submission outcome | System confirms that the record was stored. | Stays on S-F01-02 / user navigates away |
| 9 | Global navigation | Selects another permitted feature | Opens the selected EcoTrace destination subject to authorization. | Target screen outside UC-01 |
| 10 | Upload files (Element 14) | Clicks | Opens the system file picker. Subsequent upload parsing, validation and save behaviour remain undefined pending confirmation of the upload requirement. | Stays on S-F01-02 |
| 11 | Sample file (Element 15) | Clicks | Opens the M-F01-01 Download supplier delivery sample file modal (Elements 16–28) over the current screen. | Modal overlay on S-F01-02 |
| 12 | Close modal (Element 20) | Clicks X | Closes the modal and returns to the underlying S-F01-02 Default state without downloading. | Stays on S-F01-02 |
| 13 | Cancel (Element 26) | Clicks | Closes the modal without downloading the template. | Stays on S-F01-02 |
| 14 | Download CSV template (Element 27) | Clicks | Downloads `supplier-delivery-sample.csv`, containing the four columns listed in Element 24. | Stays on S-F01-02 |

## 6. Screen-level rules

| Rule ID | Rule | Source |
|---|---|---|
| SR-001 | The submission captures supplier identity, raw material type, quantity and supplier-declared carbon data for one supplier delivery. | FR-01-01 |
| SR-002 | The screen must not introduce additional business fields as required inputs unless approved in the UC-01 data contract. | FR-01-01; current source scope |
| SR-003 | The system validates submitted delivery information before attempting to store the supplier/raw-material carbon record. | SD-UC-01; AD-UC-01 d1 |
| SR-004 | If information is missing or invalid, the system returns validation feedback and Procurement can correct and resubmit. | SD-UC-01 validation branch; AD-UC-01 d1 [no] |
| SR-005 | The system stores the record only after the validation outcome is valid. | SD-UC-01; AD-UC-01 d1 [yes] |
| SR-006 | A storage failure must not be displayed as a successful submission; show the unsuccessful outcome. | SD-UC-01 save-failure branch; AD-UC-01 d2 [no] |
| SR-007 | A success confirmation is displayed only after the data store confirms that the record was stored. | SD-UC-01 save-success branch; AD-UC-01 d2 [yes] |
| SR-008 | Do not add a retry after storage failure or duplicate-submission/idempotency behaviour until the team defines it. | AD-UC-01 reading notes and open question 3 |
| SR-009 | Do not infer quantity units, carbon units, permitted ranges, decimal precision or raw-material code lists from the screen design. | Not specified in FR-01-01 / SD-UC-01 / AD-UC-01 |
| SR-010 | Status and validation outcomes must be conveyed with text/icon as well as colour. | UI Conventions §5 |
| SR-011 | The Sample file template contains only the four data groups defined by FR-01-01: supplier identity, raw material type, quantity and supplier-declared carbon data. | FR-01-01; current template design |
| SR-012 | The M-F01-01 Download supplier delivery sample file modal is an overlay within S-F01-02, not a separate screen or additional primary screen state. | Current screen design |
| SR-013 | The Upload files control is a proposed UI addition; allowed file types, size limits, parsing, validation and persistence behaviour must be defined before implementation is treated as covered by FR-01-01. | Current screen design; not specified in W1 FR-01-01 |

## 7. Linked requirements

| ID | What this screen does for it |
|---|---|
| FR-01-01 (Must) | Captures supplier identity, raw material type, quantity and supplier-declared carbon data for a supplier delivery; supports submission to the system for validation and storage. |

No other FR is assigned to this screen in the current Screen List / W1 mapping.

**Upload/template scope note:** The four CSV template columns map directly to FR-01-01. The **Upload files** action itself is not explicitly stated in the current FR-01-01 acceptance criterion. Treat file import as a proposed design extension until the team confirms whether it is included in FR-01-01 or requires a separate requirement / acceptance criterion. The Sample file modal is a supporting template-discovery/download interaction.

## 8. Responsive and accessibility notes

- Follow the shared EcoTrace application shell from ui-conventions.md: persistent desktop sidebar, top bar, breadcrumbs and consistent page-title placement.
- On smaller widths, collapse the sidebar into a drawer and stack the form and information panel into one column.
- Use explicit labels above all four fields; do not rely on placeholder text as the only label.
- Mark required fields consistently. Exact validation constraints and field-specific messages must come from the approved data contract.
- Keep keyboard order aligned with the visual form order: Supplier identity → Raw material type → Quantity → Supplier-declared carbon data → Submit supplier delivery.
- During submission, provide a visible progress indicator and a readable label; do not rely on animation alone.
- Validation errors must be associated with the affected controls and explained in text.
- Success and failure messages must remain understandable without colour; use iconography and text.
- Ensure body text contrast at least 4.5:1 and interactive targets at least 24 × 24 CSS px, preferably 40–44 px for common controls, per UI Conventions §5.
- When the Sample file modal opens, expose it as a labelled dialog, move keyboard focus into it, keep keyboard navigation within the dialog while open, and return focus to the Sample file link when it closes.
- Give the X icon an accessible name such as “Close sample file dialog”. Keep Cancel and Download CSV template as distinct, keyboard-accessible actions.
- Use semantic column headers for the CSV mapping table. The prototype-only note must not be exposed as user-facing content.
- For Upload files, display the selected filename and any upload/validation outcome only after the corresponding behaviour and error handling have been defined.

## 9. Open questions

| # | Question | Blocking? | Status / default |
|---|---|---|---|
| 1 | Which exact fields are mandatory and what validation rules apply to supplier identity, material type, quantity and supplier-declared carbon data? | Yes — for final validation and acceptance criteria | Open. The screen captures the four FR-01-01 data groups; it does not invent field-level rules. |
| 2 | Is supplier identity selected from a supplier master list, searched, or entered as free text? Is raw material type a controlled list? | Yes — for final control type | Open. Figma shows neutral text/select-style controls pending confirmation. |
| 3 | Which quantity units and carbon-data units/basis are supported, and must the unit be stored with the value? | Yes — for field validation and display | Open. The screen does not pre-populate a unit or allowed-value list. |
| 4 | After storage failure, should the previously entered values remain available on the screen, and is manual resubmission permitted? | No for the current AD flow; yes before adding retry behaviour | Open. Current AD-UC-01 ends after the unsuccessful outcome and contains no storage-failure retry. |
| 5 | Does the successful save response return a delivery-record ID and timestamp that should be displayed? | No | Open. No generated identifier or timestamp is assumed. |
| 6 | Which file formats, maximum file size and CSV encoding are accepted by Upload files? | Yes — before implementing upload | Open. The modal offers a CSV sample, but FR-01-01 does not define file-upload constraints. |
| 7 | What happens after a file is selected: preview, column mapping, row-level validation, partial acceptance, duplicate detection or all-or-nothing save? | Yes — before defining upload states | Open. Do not infer upload processing from the presence of the Upload files button. |
| 8 | Should the Sample file CSV include a header row and which exact encoding / delimiter is required? | Yes — before publishing the downloadable template | Open. The four column names are identified in Element 24; file-level technical format details are not specified. |

---

## Completion checklist

- [x] Screen ID, actor, feature, priority and UC-01 match the Screen List / W0-W1 baseline.
- [x] All four FR-01-01 data groups appear in the element inventory.
- [x] Five states are specified: Default, Loading, Validation Error, Save Failure and Success.
- [x] Validation correction/resubmission loop matches AD-UC-01.
- [x] Storage failure and success are separate outcomes.
- [x] No save-failure retry action is invented.
- [x] Elements 14–15 document Upload files and Sample file on the Default state.
- [x] Elements 16–28 number the Sample file modal, its content, actions and prototype-only note.
- [x] Modal is documented as an overlay on S-F01-02, not a separate screen or sixth primary state.
- [x] Upload capability is marked as a proposed extension pending requirement confirmation.
- [x] Units, ranges, master-data controls and generated identifiers are marked as open questions.
- [ ] Figma plugin executed and five frames visually reviewed by the team.
- [ ] Open questions 1–3 confirmed against the supplier/raw-material data contract.
