---
project: B_RealEstate
title: "Tokenization Program: Readiness Checklist and Launch Plan"
type: tracker
status: Active v1.0
owner: Esteban
last_updated: 2026-12-07
tags: [tokenization, checklist, launch, tracker]
---

> Precedence: [[../../01_Canon/00 - Precedence and Canonical Reconciliation]]

# Readiness Checklist and Launch Plan

## Readiness levels

| Level | Meaning | Target date |
|---|---|---|
| **R1: Informed** | Counsel opinion received; route chosen (pilot now vs wait) | Within 6 weeks `[T]` |
| **R2: Structured** | Vehicle templates, document pack and AML manual finalised by counsel | Within 12 weeks of R1 `[T]` |
| **R3: Wired** | Vendors contracted, testnet dry run passed, BlankCRM and BluePrint configured | Within 12 weeks of R1, parallel to R2 `[T]` |
| **R4: Loaded** | Pilot property under conditional contract; investor waitlist qualified; memorandum drafted | Before law or on counsel go |
| **R5: Live** | Legal trigger confirmed; first tokens issued | Trigger + licence or licensed partner |

## Master checklist

> Update 2026-12-07: the **prepared artifacts** for every "N" item now exist (briefs C01 to C05, templates, policies, X01 to X06, M01 to M05, R01 to R03). The boxes below track the **real-world actions** (sending, signing, running), which only the team can do.

Status: ☐ not started · ◐ in progress · ☑ done. Type: **N** = do now (law-independent) · **L** = law-dependent.

### Legal
- ☐ N · Engage Panamanian securities counsel; brief = [[03 - Legal Structure]] §3 to §5
- ☐ N · Engage tax counsel
- ☐ N · Choose vehicle (trust vs SPV) after opinion
- ☐ N · Shortlist fiduciarias; request fee proposals
- ☐ N · Counsel reviews and finalises the Spanish drafts (binder: `_exports/Binder_Abogado_Tokenizacion.docx`)
- ☐ N · AML/KYC manual extended to token investors and wallets
- ☐ N · Privacy notice and data processing terms updated
- ☐ L · Map final law text to every LAW-DEPENDENT clause (target: 10 working days after publication)
- ☐ L · Licence or sandbox application, or contract a licensed placement partner

### Technology
- ☐ N · Send RFP to tokenization platforms (criteria in [[05 - Technology Stack]] §5)
- ☐ N · Custody and KYC vendor quotes
- ☐ N · Testnet deployment of a dummy property token with transfer rules
- ☐ N · Dry run: 5 staff test investors through onboarding → subscription → distribution → forced transfer → exit
- ☐ N · Reconciliation procedure legal register ↔ token ledger
- ☐ N · BlankCRM: investor pipeline stages and KYC status fields
- ☐ N · BluePrint: evidence rules for subscriptions, distributions and valuations
- ☐ L · Mainnet deployment after audit

### Commercial
- ☐ N · Select pilot property against criteria in [[06 - Operations Runbook]]
- ☐ N · Investor waitlist (expression of interest only, **no offer, no funds**) with eligibility pre-check; wording cleared by counsel
- ☐ N · Fee model in `06_Finance/` with three scenarios
- ☐ N · Investor education content (Building Blocks can host it)
- ☐ L · Marketing launch only after counsel go

### Team
- ☐ N · Assign program lead and compliance officer roles
- ☐ N · Training: token operations, AML for digital assets, incident response

## Launch-day checklist (T = legal go confirmed)

| When | Action |
|---|---|
| T-0 | Counsel confirms the legal route in writing; Gaceta Oficial reference recorded |
| T+1 to T+10 days | LAW-DEPENDENT clauses updated; regulator filings submitted |
| T + filing approval | Memorandum issued to waitlist; KYC opens |
| Raise window | Subscriptions to vehicle account; minimum raise monitored |
| Close | Purchase completes; tokens minted; register reconciled; first investor report |

## Rule

Nothing on this list involves **accepting money or making an offer** before counsel confirms the route. Expressions of interest only.
