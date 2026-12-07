---
project: B_RealEstate
title: "Tokenization Program: Operations Runbook"
type: process
status: Draft v0.9
owner: Esteban
last_updated: 2026-12-07
tags: [tokenization, operations, runbook, process]
---

> Precedence: [[../../01_Canon/00 - Precedence and Canonical Reconciliation]]
> Roles, never names. Role codes follow [[../../08_Operations/Process Library/00 - Process Library Index]] where they exist; new roles are marked (new).

# Operations Runbook: one property, end to end

## Pilot property selection criteria `[T]`

1. Already curated and approved by Dproperty Select.
2. **Completed and income-producing** (no presale or construction risk for the first offering).
3. Clean title, no litigation, PH regulations allow the use.
4. Stable lease(s) with documented rent history of at least 12 months.
5. Ticket size small enough to fill with a limited investor group (respecting any exemption cap from counsel).
6. Located in Panama City in a submarket where Dproperty has comparable data.
7. Seller willing to transfer into the vehicle on a timeline we control.

## Process stages

| # | Stage | Key outputs | Owner role | System |
|---|---|---|---|---|
| 1 | Sourcing and Select approval | Select approval record | Select curator | BlankCRM / Select |
| 2 | Due diligence | Title certificate, lien search, appraisal, lease audit, inspection | Legal coordinator + valuer | Data room |
| 3 | Structuring | Vehicle choice, cap table, fee table, terms version | Program lead (new) | This folder |
| 4 | Vehicle formation | SPV registered or trust deed signed; bank account opened | Counsel + trustee | Registro Público, bank |
| 5 | Acquisition | Purchase deed registered to vehicle (bridge-funded or conditional on raise) | Counsel | Registro Público |
| 6 | Documents | Memorandum, subscription, risk disclosure, token terms finalised | Counsel | Legal archive |
| 7 | Token setup | Contract deployed, audited, rules configured to counsel limits | Vendor + program lead | Tokenization platform |
| 8 | Investor onboarding | KYC passed, eligibility confirmed, wallet assigned | Compliance officer (new) | Vendor + BlankCRM |
| 9 | Subscription | Funds received in vehicle account; minimum raise check | Finance role | Bank + BluePrint |
| 10 | Issuance | Tokens minted to holders; legal register updated; reconciliation clean | Program lead | Platform + register |
| 11 | Operation | Rent collection, expenses, reserves | Property manager | Accounting + BluePrint |
| 12 | Distributions | Record-date snapshot, withholding, payment, evidence | Finance role | Bank + platform + BluePrint |
| 13 | Reporting | Quarterly report, annual audit, annual valuation, AGM | Program lead | Portal + BluePrint |
| 14 | Corporate actions | Votes, forced transfers, inheritance cases | Compliance officer | Platform + register |
| 15 | Exit | Investor vote, sale, final distribution, token burn, vehicle wind-up | Program lead + counsel | All |

## Bridge question to decide `[R]`

Does the vehicle buy the property **before** the raise (needs bridge capital from Dproperty or a lender, and creates risk if the raise fails) or **conditionally** (purchase promise contingent on minimum raise)? Default for the pilot: **conditional purchase with escrowed deposit**, so Dproperty never carries the property on its own balance sheet. `[A]`

## Controls

- Funds never touch Dproperty operating accounts.
- Two-person approval (maker/checker) for mint, burn, forced transfer and distributions.
- Daily reconciliation legal register ↔ token ledger; any break is a stop-the-line event.
- Monthly sanctions re-screening of all holders.
- Complaint register with response deadlines.
