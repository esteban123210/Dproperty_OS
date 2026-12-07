---
project: B_RealEstate
title: "M04 Economics Model: notes and first finding"
type: model_note
status: v0.5 (illustrative inputs only)
owner: Esteban
last_updated: 2026-12-07
tags: [tokenization, economics, model]
---

# Economics Model

**Files:** `Tokenization_Economics_Model.xlsx` (built by `build_model.py` in this folder; rerun the script to regenerate). Sheets: *Model* (three scenarios, live formulas, yellow = inputs), *Size sensitivity*, *Read me*.

**Status:** every input is an **illustrative assumption `[A]`**, not a quote. Formulas were recalculated in LibreOffice on 2026-12-07 and checked. Not a forecast `[M]` until real quotes replace the inputs.

## Viability test
Investor cash yield on the raise must be within **1 percentage point** of the net yield an owner would earn buying **the same property directly** (no vehicle, no token fees).

## First finding (2026-12-07) `[M]` illustrative

| Property price (Base inputs) | 0.5M | 1M | 1.5M | 2M | 3M | 5M |
|---|---|---|---|---|---|---|
| Investor cash yield | -0.1% | 1.6% | 2.1% | 2.4% | 2.7% | 3.0% |
| Direct-ownership net yield | 4.5% | 4.5% | 4.5% | 4.5% | 4.5% | 4.5% |
| Passes (gap ≤ 1 pp)? | NO | NO | NO | NO | NO | NO |

Same calculation with a lower asset-management fee (on property value): only the **5M property at 0.25%/yr** passes.

**Why:** (1) fixed vehicle costs (trustee, platform, KYC, audit: about 18.5k/yr in the Base case) swamp small properties; (2) an asset-management fee of 1% of property value takes roughly a fifth of a 4.5% net yield; (3) one-off costs (legal, setup, token audit, placement, structuring) inflate the raise, diluting yield permanently.

## Implications for the program `[A]`
1. **Do not tokenize single apartments.** Target whole buildings or bundles of units of roughly 2M USD or more in one vehicle.
2. **Restructure Dproperty's fees:** charge on distributable income or on exit (performance), not as a % of property value per year.
3. **Negotiate fixed costs** in the RFPs (C03 to C05): a per-vehicle price that falls with volume; one trust or umbrella structure for several properties if counsel allows (series/compartments).
4. **Decide the benchmark (owner decision):** a small investor cannot buy a 2M building directly. If the honest alternative is a bank deposit or a REIT, the test changes. This is a positioning choice, not a modelling detail. Logged in Open Questions.

## Next step
Replace inputs with quotes from C01, C03, C05 and a real candidate from M01; rerun; record the result here with date.
