# Cash Flow, NPV, IRR & Payback

> Whole-project analysis using the Base scope (Must + Should). Initial investment links to W5; update only the yellow assumption cells.

<!-- Chỉ sửa trong các bảng 'input'. Phần giữa BEGIN/END sẽ được build.py ghi lại. -->

## 1. Cash-flow assumptions

<!-- BEGIN:assumptions | input table -->
| Assumption | Value | Unit | Source / basis |
|---|---|---|---|
| Scope | Whole project — Base (Must + Should) |  | Lecturer guidance: whole-project analysis is acceptable |
| Initial implementation cost | 111,500,000 | VND | Linked from W5_Handover Base cost (Must + Should) |
| Discount rate | 0.1 | % | Team assumption — replace with WACC / required return if available |
| Analysis horizon | 5 | years | Team assumption; model supports 1–10 years |
| Year 1 gross annual benefit | 65600000 | VND / year | INPUT REQUIRED — quantify validated business benefits |
| Annual benefit growth | 0.3 | % / year | Team assumption |
| Year 1 recurring operating cost | 16,725,000 | VND / year | INPUT REQUIRED — hosting, maintenance, data/API, support, etc. |
| Annual operating-cost growth | 0.0331 | % / year | Team assumption |
| Terminal / residual value | 0 | VND | Optional; received at the end of the analysis horizon |
<!-- END:assumptions -->

## 2. Scenario drivers | inherited assumptions and W5 scope

<!-- BEGIN:drivers | derived - auto-generated, do not edit -->
| Input / metric | Pessimistic: Must | Base: Must + Should | Optimistic: Full | Calculation basis |
|---|---|---|---|---|
| Build cost (VND) | 88,440,000 | 111,500,000 | 113,940,000 | W5 scope costs; Base also links to existing B8 |
| Must-only contingency (VND) | 8,844,000 | 8,844,000 | 8,844,000 | 10% of Must cost as defined in W5 assumptions |
| Year-0 investment (VND) | 97,284,000 | 120,344,000 | 122,784,000 | Build cost + Must contingency |
| Benefit allocation / Base | 79.3% | 100.0% | 102.2% | Proxy: relative build cost vs. the Base scope |
| Year-1 gross annual benefit (VND) | 52,032,861 | 65,600,000 | 67,035,552 | Existing B11 × benefit allocation |
| Year-1 annual running cost (VND) | 13,266,000 | 16,725,000 | 17,091,000 | Existing B13 × benefit allocation |
<!-- END:drivers -->

_Benefit and running-cost allocations are proportional sensitivity proxies; confirm scenario-specific benefits before treating decisions as final._

## 3. Pessimistic: Must only | cash flow (VND)

<!-- BEGIN:pessimistic | derived - auto-generated, do not edit -->
| Line item (VND) | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| Benefits | 0 | 52,032,861 | 67,642,719 | 87,935,535 | 114,316,196 | 148,611,054 |
| Running cost | 0 | -13,266,000 | -13,705,105 | -14,158,744 | -14,627,398 | -15,111,565 |
| Investment (build + contingency) | -97,284,000 | 0 | 0 | 0 | 0 | 0 |
| Terminal / residual value | 0 | 0 | 0 | 0 | 0 | 0 |
| Net cash flow | -97,284,000 | 38,766,861 | 53,937,615 | 73,776,792 | 99,688,798 | 133,499,489 |
| Cumulative net cash flow | -97,284,000 | -58,517,139 | -4,579,524 | 69,197,267 | 168,886,065 | 302,385,554 |
| PV of net cash flow | -97,284,000 | 35,242,601 | 44,576,541 | 55,429,595 | 68,088,790 | 82,892,680 |
| Payback point (years) |  |  |  | 2.0621 |  |  |
<!-- END:pessimistic -->

## 3. Base: Must + Should | cash flow (VND)

<!-- BEGIN:base | derived - auto-generated, do not edit -->
| Line item (VND) | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| Benefits | 0 | 65,600,000 | 85,280,000 | 110,864,000 | 144,123,200 | 187,360,160 |
| Running cost | 0 | -16,725,000 | -17,278,598 | -17,850,519 | -18,441,371 | -19,051,781 |
| Investment (build + contingency) | -120,344,000 | 0 | 0 | 0 | 0 | 0 |
| Terminal / residual value | 0 | 0 | 0 | 0 | 0 | 0 |
| Net cash flow | -120,344,000 | 48,875,000 | 68,001,402 | 93,013,481 | 125,681,829 | 168,308,379 |
| Cumulative net cash flow | -120,344,000 | -71,469,000 | -3,467,598 | 89,545,883 | 215,227,712 | 383,536,092 |
| PV of net cash flow | -120,344,000 | 44,431,818 | 56,199,506 | 69,882,405 | 85,842,380 | 104,506,262 |
| Payback point (years) |  |  |  | 2.0373 |  |  |
<!-- END:base -->

## 3. Optimistic: full scope | cash flow (VND)

<!-- BEGIN:optimistic | derived - auto-generated, do not edit -->
| Line item (VND) | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| Benefits | 0 | 67,035,552 | 87,146,217 | 113,290,082 | 147,277,107 | 191,460,239 |
| Running cost | 0 | -17,091,000 | -17,656,712 | -18,241,149 | -18,844,931 | -19,468,699 |
| Investment (build + contingency) | -122,784,000 | 0 | 0 | 0 | 0 | 0 |
| Terminal / residual value | 0 | 0 | 0 | 0 | 0 | 0 |
| Net cash flow | -122,784,000 | 49,944,552 | 69,489,505 | 95,048,933 | 128,432,175 | 171,991,540 |
| Cumulative net cash flow | -122,784,000 | -72,839,448 | -3,349,943 | 91,698,989 | 220,131,165 | 392,122,705 |
| PV of net cash flow | -122,784,000 | 45,404,138 | 57,429,343 | 71,411,670 | 87,720,904 | 106,793,215 |
| Payback point (years) |  |  |  | 2.0352 |  |  |
<!-- END:optimistic -->

## 4. Results | five-year scenario investment appraisal

<!-- BEGIN:results | derived - auto-generated, do not edit -->
| Metric | Pessimistic: Must only | Base: Must + Should | Optimistic: full scope |
|---|---|---|---|
| Year-0 investment (VND) | 97,284,000 | 120,344,000 | 122,784,000 |
| Year-1 gross benefit (VND) | 52,032,861 | 65,600,000 | 67,035,552 |
| Year-5 gross benefit (VND) | 148,611,054 | 187,360,160 | 191,460,239 |
| NPV at hurdle rate (VND) | 188,946,207 | 240,518,371 | 245,975,270 |
| IRR | 56.3% | 57.4% | 57.4% |
| Simple payback (years) | 2.0621 | 2.0373 | 2.0352 |
| Profitability index | 2.9422 | 2.9986 | 3.0033 |
| Decision signal | ACCEPT | ACCEPT | ACCEPT |
<!-- END:results -->

## 5. Reading the model

- The three MoSCoW cases use W5_Handover's Must, Must + Should and full-scope build costs, not LabDesk's sample VND figures.
- Existing CashFlow assumptions B7:B15 have been retained. Benefits use original Year-1 Base benefit and annual growth; costs use original recurring-cost assumption and annual growth.
- Must contingency equals the 10% assumption in W5_Handover and is added once in Year 0 for each scenario. No separate 20% Could money buffer is added.
- Pessimistic and Optimistic benefit and running-cost estimates are scaled proportionally to build cost. This is an illustrative sensitivity proxy, not separately validated revenue or savings.
- NPV = sum of discounted Year-0 to Year-5 net cash flows; IRR solves NPV = 0; simple payback interpolates the first positive cumulative cash flow; PI = 1 + NPV / Year-0 investment.
- ACCEPT when NPV is positive, IRR exceeds the existing hurdle rate and PI is greater than 1. Payback is shown separately; financial acceptance still requires validating project benefits.
