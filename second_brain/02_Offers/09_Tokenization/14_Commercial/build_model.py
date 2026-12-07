#!/usr/bin/env python3
"""Build Tokenization_Economics_Model.xlsx (per-vehicle economics, three scenarios).

All inputs are ILLUSTRATIVE [A] placeholders (yellow cells) to be replaced with
vendor quotes, counsel fees and a real property. Every output is a live formula.
Run:  python3 build_model.py   (writes the xlsx next to this script)
"""
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

OUT = Path(__file__).with_name("Tokenization_Economics_Model.xlsx")
YELLOW = PatternFill("solid", fgColor="FFF2CC")
GREY = PatternFill("solid", fgColor="E7E6E6")
BOLD = Font(bold=True)
SCEN = ["Pessimistic", "Base", "Optimistic"]

# (label, unit, pessimistic, base, optimistic, note)
INPUTS = [
    ("PROPERTY", None, None, None, None, None),
    ("Property purchase price", "USD", 500000, 500000, 500000, "Same asset in all scenarios"),
    ("Transfer tax, notary, registry", "% of price", 0.03, 0.025, 0.02, "[A] confirm with tax counsel"),
    ("Gross annual rent at full occupancy", "USD", 33000, 36000, 39000, "From rent roll"),
    ("Vacancy and bad debt", "% of rent", 0.12, 0.07, 0.04, ""),
    ("Operating costs (HOA, tax, insurance, maintenance)", "% of rent", 0.25, 0.22, 0.20, ""),
    ("Annual property value growth", "%", 0.00, 0.02, 0.04, ""),
    ("Holding period", "years", 5, 5, 5, "P04 horizon"),
    ("Exit selling costs", "% of sale", 0.05, 0.04, 0.04, ""),
    ("ONE-OFF VEHICLE COSTS", None, None, None, None, None),
    ("Legal (opinion share + documents)", "USD", 25000, 18000, 12000, "[R] counsel quotes (C01)"),
    ("Vehicle / trust setup", "USD", 5000, 4000, 3000, "[R] fiduciaria quotes (C05)"),
    ("Token deployment + audit share", "USD", 15000, 10000, 6000, "[R] platform quotes (C03)"),
    ("Appraisal + due diligence", "USD", 4000, 3000, 2500, ""),
    ("Initial reserve", "USD", 10000, 8000, 6000, "P02 reserve"),
    ("Placement fee", "% of raise", 0.03, 0.02, 0.015, "May be payable only to licensed placer"),
    ("Dproperty structuring fee", "% of price", 0.02, 0.02, 0.02, "[A] fee hypothesis"),
    ("ANNUAL VEHICLE COSTS", None, None, None, None, None),
    ("Trustee annual fee", "USD", 6000, 5000, 4000, "[R]"),
    ("Platform + custody annual", "USD", 10000, 7000, 5000, "[R]"),
    ("KYC + analytics annual", "USD", 2500, 1500, 1000, "[R]"),
    ("Audit + valuation annual", "USD", 6000, 5000, 4000, "[R]"),
    ("Property manager fee", "% of collected rent", 0.08, 0.08, 0.08, "T10"),
    ("Dproperty asset management fee", "% of property value", 0.01, 0.01, 0.01, "[A] fee hypothesis"),
    ("BENCHMARK", None, None, None, None, None),
    ("Max acceptable yield gap vs direct ownership", "pp", 0.01, 0.01, 0.01, "Viability tolerance (07 - Economics)"),
]

# outputs: (label, unit, formula template using {c} for column and name lookups)
OUTPUTS = [
    ("Acquisition costs", "USD", "={c}{price}*{c}{ttax}"),
    ("One-off costs excl. placement", "USD", "=SUM({c}{legal}:{c}{reserve})+{c}{price}*{c}{struct}"),
    ("Total raise required", "USD", "=({c}{price}+{c}{acq}+{c}{oneoff})/(1-{c}{place})"),
    ("Placement fee amount", "USD", "={c}{raise}*{c}{place}"),
    ("Effective rent", "USD/yr", "={c}{rent}*(1-{c}{vac})"),
    ("Property operating costs", "USD/yr", "={c}{rent}*{c}{opex}"),
    ("Property manager fee amount", "USD/yr", "={c}{eff}*{c}{pm}"),
    ("Vehicle fixed costs", "USD/yr", "=SUM({c}{trustee}:{c}{auditv})"),
    ("Dproperty asset mgmt fee amount", "USD/yr", "={c}{price}*{c}{am}"),
    ("Net distributable income", "USD/yr", "={c}{eff}-{c}{opx}-{c}{pmf}-{c}{fixed}-{c}{amf}"),
    ("Investor cash yield on raise", "%", "={c}{ndi}/{c}{raise}"),
    ("Exit value (gross)", "USD", "={c}{price}*(1+{c}{growth})^{c}{hold}"),
    ("Exit proceeds net of selling costs + reserve back", "USD", "={c}{exitg}*(1-{c}{sellc})+{c}{reserve}"),
    ("Investor multiple (cash + exit) / raise", "x", "=({c}{ndi}*{c}{hold}+{c}{exitn})/{c}{raise}"),
    ("Investor approx. annual return", "%", "={c}{mult}^(1/{c}{hold})-1"),
    ("Direct-ownership net yield (same property, no vehicle)", "%", "=({c}{eff}-{c}{opx}-{c}{pmf})/({c}{price}+{c}{acq})"),
    ("Gap vs direct ownership (cash yield)", "pp", "={c}{yield}-{c}{direct}"),
    ("PASSES viability test?", "", '=IF({c}{yield}>={c}{direct}-{c}{tol},"YES","NO")'),
    ("Dproperty one-off revenue (structuring)", "USD", "={c}{price}*{c}{struct}"),
    ("Dproperty recurring revenue", "USD/yr", "={c}{amf}"),
    ("Dproperty revenue over holding period", "USD", "={c}{dpone}+{c}{dprec}*{c}{hold}"),
]
KEYS = {"Property purchase price": "price", "Transfer tax, notary, registry": "ttax",
        "Gross annual rent at full occupancy": "rent", "Vacancy and bad debt": "vac",
        "Operating costs (HOA, tax, insurance, maintenance)": "opex",
        "Annual property value growth": "growth", "Holding period": "hold",
        "Exit selling costs": "sellc", "Legal (opinion share + documents)": "legal",
        "Initial reserve": "reserve", "Placement fee": "place",
        "Dproperty structuring fee": "struct", "Trustee annual fee": "trustee",
        "Audit + valuation annual": "auditv", "Property manager fee": "pm",
        "Dproperty asset management fee": "am",
        "Max acceptable yield gap vs direct ownership": "tol"}
OUTKEYS = {"Acquisition costs": "acq", "One-off costs excl. placement": "oneoff",
           "Total raise required": "raise", "Effective rent": "eff",
           "Property operating costs": "opx", "Property manager fee amount": "pmf",
           "Vehicle fixed costs": "fixed", "Dproperty asset mgmt fee amount": "amf",
           "Net distributable income": "ndi", "Investor cash yield on raise": "yield",
           "Direct-ownership net yield (same property, no vehicle)": "direct",
           "Exit value (gross)": "exitg",
           "Exit proceeds net of selling costs + reserve back": "exitn",
           "Investor multiple (cash + exit) / raise": "mult",
           "Dproperty one-off revenue (structuring)": "dpone",
           "Dproperty recurring revenue": "dprec"}
PCT_UNITS = {"%", "% of price", "% of rent", "% of raise", "% of sale",
             "% of collected rent", "% of property value", "pp"}


def build():
    wb = Workbook()
    ws = wb.active
    ws.title = "Model"
    ws["A1"] = "Tokenization Program: per-vehicle economics (ILLUSTRATIVE [A], replace yellow inputs)"
    ws["A1"].font = Font(bold=True, size=13)
    ws["A2"] = "Viability rule (07 - Economics): investor cash yield must stay within 1 pp of direct ownership."
    header = ["Item", "Unit"] + SCEN + ["Note / source"]
    for i, h in enumerate(header, 1):
        cell = ws.cell(row=4, column=i, value=h)
        cell.font = BOLD
        cell.fill = GREY
    rows, r = {}, 5
    for label, unit, p, b, o, note in INPUTS:
        ws.cell(row=r, column=1, value=label)
        if unit is None:
            ws.cell(row=r, column=1).font = BOLD
            r += 1
            continue
        ws.cell(row=r, column=2, value=unit)
        for j, v in enumerate((p, b, o)):
            c = ws.cell(row=r, column=3 + j, value=v)
            c.fill = YELLOW
            if unit in PCT_UNITS:
                c.number_format = "0.0%"
            elif unit.startswith("USD"):
                c.number_format = "#,##0"
        ws.cell(row=r, column=6, value=note)
        if label in KEYS:
            rows[KEYS[label]] = r
        r += 1
    r += 1
    ws.cell(row=r, column=1, value="OUTPUTS (formulas)").font = BOLD
    r += 1
    # assign output rows first so formulas can reference later rows too
    out_rows = {}
    for k, (label, _, _) in enumerate(OUTPUTS):
        if label in OUTKEYS:
            out_rows[OUTKEYS[label]] = r + k
    refs = {**rows, **out_rows}
    for label, unit, tmpl in OUTPUTS:
        ws.cell(row=r, column=1, value=label)
        ws.cell(row=r, column=2, value=unit)
        for j in range(3):
            col = get_column_letter(3 + j)
            c = ws.cell(row=r, column=3 + j, value=tmpl.format(c=col, **refs))
            if unit in PCT_UNITS:
                c.number_format = "0.0%"
            elif unit == "x":
                c.number_format = "0.00"
            elif unit.startswith("USD"):
                c.number_format = "#,##0"
        r += 1
    widths = {"A": 52, "B": 20, "C": 14, "D": 14, "E": 14, "F": 46}
    for col, w in widths.items():
        ws.column_dimensions[col].width = w
    ws.freeze_panes = "C5"

    # Size sensitivity: Base-case percentages and fixed costs, property price varies,
    # rent scales with price at the Base gross yield.
    ss = wb.create_sheet("Size sensitivity")
    ss["A1"] = "Base case at different property sizes (rent scales at Base gross yield; fixed costs do not)"
    ss["A1"].font = BOLD
    prices = [500000, 1000000, 1500000, 2000000, 3000000, 5000000]
    ss.cell(row=3, column=1, value="Property price").font = BOLD
    for j, p in enumerate(prices):
        c = ss.cell(row=3, column=2 + j, value=p)
        c.fill = YELLOW
        c.number_format = "#,##0"
    m = "Model!$D${}"
    R = {k: m.format(v) for k, v in rows.items()}
    oneoff_fixed = "SUM(Model!$D${}:Model!$D${})".format(rows["legal"], rows["reserve"])
    fixed_annual = "SUM(Model!$D${}:Model!$D${})".format(rows["trustee"], rows["auditv"])
    lines_ss = [
        ("Gross rent", "={p}*" + R["rent"] + "/" + R["price"], "#,##0"),
        ("Total raise", "=({p}*(1+" + R["ttax"] + "+" + R["struct"] + ")+" + oneoff_fixed + ")/(1-" + R["place"] + ")", "#,##0"),
        ("Net distributable income",
         "={rent}*(1-" + R["vac"] + ")-{rent}*" + R["opex"] + "-{rent}*(1-" + R["vac"] + ")*" + R["pm"]
         + "-" + fixed_annual + "-{p}*" + R["am"], "#,##0"),
        ("Investor cash yield", "={ndi}/{raise}", "0.0%"),
        ("Direct-ownership net yield", "=({rent}*(1-" + R["vac"] + ")-{rent}*" + R["opex"] + "-{rent}*(1-" + R["vac"] + ")*" + R["pm"] + ")/({p}*(1+" + R["ttax"] + "))", "0.0%"),
        ("Gap vs direct ownership", "={yld}-{dir}", "0.0%"),
        ("Passes?", '=IF({yld}>={dir}-' + R["tol"] + ',"YES","NO")', None),
    ]
    for j in range(len(prices)):
        col = get_column_letter(2 + j)
        ref = {"p": f"{col}3", "rent": f"{col}4", "raise": f"{col}5", "ndi": f"{col}6", "yld": f"{col}7", "dir": f"{col}8"}
        for i, (label, tmpl, fmt) in enumerate(lines_ss):
            ss.cell(row=4 + i, column=1, value=label)
            c = ss.cell(row=4 + i, column=2 + j, value=tmpl.format(**ref))
            if fmt:
                c.number_format = fmt
    ss.column_dimensions["A"].width = 30
    for j in range(len(prices)):
        ss.column_dimensions[get_column_letter(2 + j)].width = 14

    # Recommended design (Design E, 2026-12-07): umbrella trust with compartments shares
    # fixed costs; Dproperty fee on distributable income, not on property value.
    rd = wb.create_sheet("Recommended design")
    rd["A1"] = "Recommended design E: umbrella trust + income-based fee (inputs [A], yellow)"
    rd["A1"].font = BOLD
    rd_inputs = [
        ("Gross rent yield on price", 0.072, "0.0%"),
        ("Vacancy and bad debt", 0.07, "0.0%"),
        ("Operating costs (% of rent)", 0.22, "0.0%"),
        ("Property manager fee (% collected)", 0.08, "0.0%"),
        ("Transfer tax, notary, registry", 0.025, "0.0%"),
        ("Structuring fee (% of price)", 0.01, "0.0%"),
        ("Placement fee (% of raise)", 0.015, "0.0%"),
        ("One-off costs per compartment (shared legal/setup)", 30000, "#,##0"),
        ("Annual fixed costs per compartment (shared trustee/platform/audit)", 9250, "#,##0"),
        ("Dproperty fee (% of distributable income)", 0.10, "0.0%"),
        ("Max acceptable yield gap vs direct ownership", 0.01, "0.0%"),
        ("Holding period (years)", 5, "0"),
    ]
    for i, (label, val, fmt) in enumerate(rd_inputs, start=3):
        rd.cell(row=i, column=1, value=label)
        c = rd.cell(row=i, column=2, value=val)
        c.fill = YELLOW
        c.number_format = fmt
    g = {k: f"$B${3 + i}" for i, k in enumerate(
        ["gy", "vac", "opex", "pm", "ttax", "struct", "place", "oneoff", "fixed", "fee", "tol", "hold"])}
    top = 3 + len(rd_inputs) + 1
    rd.cell(row=top, column=1, value="Property price").font = BOLD
    rd_prices = [1000000, 1500000, 2000000, 3000000, 5000000]
    for j, p in enumerate(rd_prices):
        c = rd.cell(row=top, column=2 + j, value=p)
        c.fill = YELLOW
        c.number_format = "#,##0"
    rd_lines = [
        ("Gross rent", "={p}*" + g["gy"], "#,##0"),
        ("Net operating income (direct owner)", "={rent}*(1-" + g["vac"] + ")-{rent}*" + g["opex"] + "-{rent}*(1-" + g["vac"] + ")*" + g["pm"], "#,##0"),
        ("Total raise", "=({p}*(1+" + g["ttax"] + "+" + g["struct"] + ")+" + g["oneoff"] + ")/(1-" + g["place"] + ")", "#,##0"),
        ("Distributable before Dproperty fee", "={noi}-" + g["fixed"], "#,##0"),
        ("Dproperty annual fee", "=MAX(0,{pre})*" + g["fee"], "#,##0"),
        ("Investor cash yield", "=({pre}-{fee})/{raise}", "0.0%"),
        ("Direct-ownership net yield", "={noi}/({p}*(1+" + g["ttax"] + "))", "0.0%"),
        ("Passes?", '=IF({yld}>={dir}-' + g["tol"] + ',"YES","NO")', None),
        ("Dproperty revenue over holding period", "={p}*" + g["struct"] + "+{fee}*" + g["hold"], "#,##0"),
    ]
    for j in range(len(rd_prices)):
        col = get_column_letter(2 + j)
        base = top + 1
        ref = {"p": f"{col}{top}", "rent": f"{col}{base}", "noi": f"{col}{base + 1}",
               "raise": f"{col}{base + 2}", "pre": f"{col}{base + 3}", "fee": f"{col}{base + 4}",
               "yld": f"{col}{base + 5}", "dir": f"{col}{base + 6}"}
        for i, (label, tmpl, fmt) in enumerate(rd_lines):
            rd.cell(row=base + i, column=1, value=label)
            c = rd.cell(row=base + i, column=2 + j, value=tmpl.format(**ref))
            if fmt:
                c.number_format = fmt
    rd.column_dimensions["A"].width = 58
    for j in range(len(rd_prices)):
        rd.column_dimensions[get_column_letter(2 + j)].width = 14

    notes = wb.create_sheet("Read me")
    lines = [
        "How to use",
        "1. Replace yellow cells with real quotes (C01 to C05) and a real property (M01).",
        "2. Outputs recalculate. 'PASSES viability test?' compares investor cash yield with buying the SAME property directly; it must read YES in the Base case before launch.",
        "   Sheet 'Size sensitivity' shows how property size changes the answer (fixed vehicle costs do not scale).",
        "3. Every input carries a truth label in the note column. Nothing here is a forecast.",
        "4. Rebuild from scratch with: python3 build_model.py (overwrites this file).",
        "Source notes: 02_Offers/09_Tokenization/07 - Economics.md; M04 note in 14_Commercial.",
    ]
    for i, line in enumerate(lines, 1):
        notes.cell(row=i, column=1, value=line).alignment = Alignment(wrap_text=True)
    notes["A1"].font = BOLD
    notes.column_dimensions["A"].width = 110
    wb.save(OUT)
    return OUT


if __name__ == "__main__":
    print(build())
