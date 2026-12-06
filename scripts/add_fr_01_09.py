#!/usr/bin/env python3
"""One-time, idempotent migration: add FR-01-09 to the W1 Excel source.

The W1 Markdown row is maintained alongside this migration. This script creates
two L3 work items under the new L2 requirement, preserving existing rows,
styles, and row-relative formulas.
"""
from copy import copy
from pathlib import Path

from openpyxl import load_workbook
from openpyxl.formula.translate import Translator
from openpyxl.worksheet.formula import ArrayFormula

ROOT = Path(__file__).resolve().parents[1]
WORKBOOK = ROOT / "model" / "Midterm_-_Excel.xlsx"
FR_ID = "FR-01-09"

wb = load_workbook(WORKBOOK)
ws = wb["W1_FunctionList"]

if any(ws.cell(r, 2).value == FR_ID for r in range(10, 130)):
    print(f"{FR_ID} already exists; no migration needed.")
    raise SystemExit(0)

fr08_rows = [r for r in range(10, 130) if ws.cell(r, 2).value == "FR-01-08"]
if not fr08_rows:
    raise SystemExit("Cannot find FR-01-08 in W1_FunctionList; workbook layout changed.")
insert_at = max(fr08_rows) + 1
last_used = max(r for r in range(10, 130) if ws.cell(r, 2).value)

# Move populated W1 rows down, retaining their formatting and translating formulas.
for src_r in range(last_used, insert_at - 1, -1):
    dst_r = src_r + 2
    for c in range(1, 18):
        src = ws.cell(src_r, c)
        dst = ws.cell(dst_r, c)
        dst._style = copy(src._style)
        dst.alignment = copy(src.alignment)
        dst.protection = copy(src.protection)
        dst.number_format = src.number_format
        if isinstance(src.value, ArrayFormula):
            formula = Translator(src.value.text, origin=src.coordinate).translate_formula(dst.coordinate)
            dst.value = ArrayFormula(ref=dst.coordinate, text=formula)
        elif isinstance(src.value, str) and src.value.startswith("="):
            dst.value = Translator(src.value, origin=src.coordinate).translate_formula(dst.coordinate)
        else:
            dst.value = src.value
    if src_r in ws.row_dimensions:
        ws.row_dimensions[dst_r].height = ws.row_dimensions[src_r].height

name = "Validate shipment PCF calculation prerequisites"
criterion = (
    "IF shipment data, constituent-batch carbon intensity, or batch-to-shipment linkage "
    "is missing or invalid, the system SHALL block shipment-level PCF calculation "
    "and identify the missing or invalid input."
)
items = [
    ["F-01", FR_ID, name, criterion, "UC-04", "Must", "NC", FR_ID + "-BE", "BE",
     "Validate shipment data, batch carbon intensity and batch-to-shipment linkage before PCF calculation",
     "M", None, "Yes", "Yes"],
    ["F-01", FR_ID, name, criterion, "UC-04", "Must", "NC", FR_ID + "-FE", "FE",
     "Display missing-data notice and identify missing or invalid PCF inputs",
     "S", None, "Yes", "No"],
]
for offset, values in enumerate(items):
    r = insert_at + offset
    style_row = r + 2
    ws.row_dimensions[r].height = ws.row_dimensions[style_row].height
    for c, value in enumerate(values, start=1):
        cell = ws.cell(r, c)
        template = ws.cell(style_row, c)
        cell._style = copy(template._style)
        cell.alignment = copy(template.alignment)
        cell.protection = copy(template.protection)
        cell.number_format = template.number_format
        cell.value = value

    ws.cell(r, 12).value = ArrayFormula(
        ref=f"L{r}",
        text=f'=IF(K{r}="","",IFERROR(INDEX(Parameters!$B$9:$B$11,MATCH(K{r},Parameters!$A$9:$A$11,0)),"?"))'
    )
    ws.cell(r, 15).value = f'=IF(B{r}="","",IF(B{r}<>B{r-1},1,0))'
    ws.cell(r, 16).value = f'=IF(B{r}="","",SUM($O$10:O{r}))'
    ws.cell(r, 17).value = ArrayFormula(
        ref=f"Q{r}",
        text=f'=IF(O{r}=1,IFERROR(INDEX(Parameters!$B$32:$B$37,MATCH(G{r},Parameters!$A$32:$A$37,0)),0),0)'
    )

wb.save(WORKBOOK)
print(f"Added {FR_ID} at W1 rows {insert_at}-{insert_at + 1} in {WORKBOOK}.")
