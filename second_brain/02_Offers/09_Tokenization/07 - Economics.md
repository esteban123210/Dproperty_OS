---
project: B_RealEstate
title: "Tokenization Program: Economics"
type: economics
status: Hypotheses v0.1
owner: Esteban
last_updated: 2026-12-07
tags: [tokenization, economics, fees]
---

> Precedence: [[../../01_Canon/00 - Precedence and Canonical Reconciliation]]
> **No figures are published here.** Per canon, a number needs a definition, source, owner approval and a matching model. This note defines the lines to quote and model.

# Economics

## Revenue lines for Dproperty (hypotheses `[A]`)

| Line | Basis | Note |
|---|---|---|
| Structuring / sponsor fee | % of property value at issuance | One-off; disclose in memorandum |
| Placement fee | % of capital raised | **May be payable only to a licensed placer**; counsel `[R]` |
| Asset management fee | % of NAV or of gross rent per year | Recurring |
| Property management fee | % of collected rent | If Dproperty manages |
| Disposition fee | % of sale price at exit | One-off |
| Sponsor promote | Share of returns above a hurdle | Optional; aligns incentives; adds disclosure burden |
| Retained Select commission on the acquisition | Existing Select economics | Do not double-charge with structuring fee |

## Cost lines to quote `[R]`

Per offering: legal (opinion amortised + documents), vehicle formation and registry, trustee setup, notary and registration, transfer taxes, appraisal, smart-contract deployment and audit share, marketing.
Per year: tokenization platform licence, custody, KYC per investor, on-chain analytics, trustee annual fee, audit of accounts, annual valuation, regulatory fees, insurance.

## Recommended design (2026-12-07)
Model result: the original fee stack fails; **Design E** (umbrella trust with compartments, Dproperty fee 10% of distributable income, 1% structuring, 1.5% placement, ≥ 2M USD per compartment) passes. See [[14_Commercial/M04 - Economics Model Notes]]. Pending owner adoption and counsel confirmation of compartments.

## Viability test before launch

Model in `06_Finance/` with three scenarios. The program only proceeds if, at a realistic raise size, **investor net yield after all vehicle costs stays competitive with buying a comparable unit directly**. Fixed costs per offering are the main risk; small properties may not clear the bar. `[A]`
