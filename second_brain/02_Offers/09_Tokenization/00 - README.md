---
project: B_RealEstate
title: "Tokenization Program: README"
type: offer_readme
status: Readiness program v1.0 (not launched, not counsel-approved)
owner: Esteban
last_updated: 2026-12-07
tags: [tokenization, readiness, panama, legal, offers]
---

> Precedence: [[../../01_Canon/00 - Precedence and Canonical Reconciliation]] · Architecture: [[../../00_Start_Here/Vault Architecture Map]]

> [!WARNING] Read this first
> Nothing in this folder is legal advice and **no Panamanian counsel has reviewed any of it.** `[R]` It is an internal readiness package so that counsel, vendors and the team start from a finished draft instead of a blank page. Every clause marked `LAW-DEPENDENT` must be rewritten against the final legal text.

# Tokenization Program

**The question this folder answers:** *What must already exist, so that Dproperty can issue and sell tokenized interests in Panamanian real estate the day the legal path is confirmed?*

Working name only. "Tokenization Program" is descriptive, not a brand; a commercial name is an open decision.

> [!NOTE] Not yet registered in canon
> This folder follows the offer skeleton but is **not** added to [[../../01_Canon/04 - Offer Portfolio Map]] or [[../../01_Canon/03 - Product and Channel Hierarchy]] until the decision to launch is ratified. Logged in [[../../00_Start_Here/Open Questions]].

## Status snapshot (2026-12-07)

| Item | State | Label |
|---|---|---|
| Specific Panamanian law for tokenized real-world assets | **Does not exist** | `[F]` per public sources, see [[02 - Regulatory Watch and Trigger Map]] |
| Pending bills (247 of 2025, two more filed Aug/Oct 2025, Anteproyecto 314 fintech framework of Jan 2026) | None reported at first debate | `[F]` press reports; verify on Asamblea tracker `[R]` |
| SMV securities-law reform with IDB including tokenization | Requested by the market; **no filing date** | `[F]` press, 2026-12-04 |
| Is tokenizing real estate *prohibited* today? | **No.** It is unregulated, and a token sold to investors expecting a return is likely a security under the current securities law | `[A]` counsel opinion required `[R]` |
| Dproperty legal structure, contracts, tech, ops | Drafted in this folder | `[T]` |

## What exists in this folder

| File | Purpose | Ready now? |
|---|---|---|
| [[01 - Definition and Boundaries]] | What the program is, Dproperty's role, what it does NOT own | Yes |
| [[02 - Regulatory Watch and Trigger Map]] | Legal status, four law scenarios, what each unlocks, signals to watch | Yes, refresh monthly |
| [[03 - Legal Structure]] | SPV vs trust structure, title, securities posture, tax and AML questions for counsel | Draft for counsel |
| [[04 - Contract and Document Pack]] | Every document needed, status, plus clause skeletons for the core six | Skeletons; counsel converts |
| [[05 - Technology Stack]] | Buy-not-build architecture, token standard, vendor shortlist and RFP criteria, system-of-record rules | Yes, vendor quotes `[R]` |
| [[06 - Operations Runbook]] | End-to-end per-property process from sourcing to exit | Yes |
| [[07 - Economics]] | Fee model hypotheses and cost lines to quote | Hypotheses `[A]` |
| [[08 - Readiness Checklist and Launch Plan]] | Master tracker, T-minus plan, launch-day checklist | Yes, the working tracker |

## Full package (added 2026-12-07)

**Resume point for any new session:** [[00A - SESSION HANDOFF - Start Here]].

| Folder | Contents | Count |
|---|---|---|
| [[10_Legal_Templates_ES/README\|10_Legal_Templates_ES]] | Spanish drafts: trust deed, SPV articles, investors agreement, token terms, offering memorandum, subscription, risk disclosure, eligibility questionnaire, sponsor, property management, privacy, waitlist, instruction forms, marketing rules, conditional purchase | 15 |
| [[11_Policies/README\|11_Policies]] | AML/KYC, distributions, valuation, exit, conflicts, keys and incidents, investor reporting | 7 |
| [[12_Counsel_and_Vendors/README\|12_Counsel_and_Vendors]] | Securities counsel brief, tax brief, three RFPs, vendor scorecard | 6 |
| [[13_Technology/README\|13_Technology]] | Token config, 19-test dry run, reconciliation tool (tested), BlankCRM pipeline, BluePrint evidence rules, portal journeys | 6 + script |
| [[14_Commercial/README\|14_Commercial]] | Property scorecard, investor FAQ, quarterly report, economics model (xlsx), launch comms | 5 + model |
| [[15_Regulatory_Ready/README\|15_Regulatory_Ready]] | Law-mapping worksheet, application pack, monthly watch log | 3 |
| [[16_Pilot_Vehicle_Example/README\|16_Pilot_Vehicle_Example]] | Fictitious 2.2M building run through Design E with every template variable filled and a launch-day timeline | 1 |
| `_exports/` | Word (.docx) versions of all templates, policies and briefs + one counsel binder. Rebuild: `python3 build_binder.py` | 24 |

## Key finding from the economics model `[M]` illustrative

Single apartments do not work as tokenized vehicles: fixed vehicle costs and a percentage-of-value fee consume the yield. The recommended **Design E** (umbrella trust with compartments, Dproperty fee 10% of distributable income, 1% structuring, ≥ 2M USD per compartment) passes the viability test. See [[14_Commercial/M04 - Economics Model Notes]] and the worked example [[16_Pilot_Vehicle_Example/W01 - Worked Example Vehicle (FICTICIO)]].

## What is genuinely missing

1. **A written opinion from Panamanian securities counsel** on whether a pilot can run today under the existing private-placement rules. This is the single highest-value item and it is not waiting on any law. `[R]`
2. Vendor quotes (tokenization platform, custody, KYC, smart-contract audit). `[R]`
3. A trust company (fiduciaria) relationship, if the trust structure is chosen. `[R]`
4. A pilot property that passes the selection criteria in [[06 - Operations Runbook]]. `[R]`
5. Tax opinion on indirect transfers of Panamanian real estate via shares or trust participations. `[R]`

## Relationship to the rest of the ecosystem

- **Dproperty Select** is the source of properties. Only Select-approved assets are eligible.
- **BlankCRM** runs the investor pipeline (lead, qualification, KYC status, subscription milestones).
- **BluePrint** verifies: no distribution, valuation or cap-table entry is recorded without evidence.
- **VAULTED** may later list tokenized offerings to qualified participants.
- Custody, money movement and on-chain issuance are **bought from licensed vendors**, consistent with the canon rule that no B_ product owns escrow, custody or money movement.
