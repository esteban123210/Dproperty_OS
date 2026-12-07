---
project: B_RealEstate
title: "Tokenization Program: Technology Stack"
type: architecture
status: Draft v0.9
owner: Esteban
last_updated: 2026-12-07
tags: [tokenization, technology, architecture, vendors]
---

> Precedence: [[../../01_Canon/00 - Precedence and Canonical Reconciliation]]

# Technology Stack

## 1. Decision: buy the rails, own the data and the process `[T]`

Dproperty builds **no smart contracts and holds no keys**. It selects a tokenization platform, a custodian and compliance tooling, and integrates them with BlankCRM and BluePrint. What Dproperty owns is the investor relationship, the asset data and the operating process.

## 2. Architecture

```
Investor
  │ web/mobile onboarding (vendor white-label portal, Dproperty brand)
  ▼
KYC/KYB + sanctions/PEP + wallet screening  ──►  Compliance case file
  │ approved
  ▼
Identity registry (on-chain claim: "eligible for Property X")
  │
  ▼
Permissioned token per property (transfer rules enforced in contract)
  │                 ▲
  │ mint/burn/      │ forced transfer / freeze / recovery (vehicle admin, multi-sig)
  ▼                 │
Custody (custodial wallets via licensed provider; self-custody only if allowed)
  │
  ▼
Cash leg: vehicle bank account (USD) ── distributions ──► investors
  │
  ├──► Legal Register (source of truth, kept by secretary/trustee)  ◄── daily reconciliation ──► Token Ledger
  ├──► BlankCRM: investor pipeline, KYC status, subscription milestones, communications
  └──► BluePrint: evidence-backed record of subscriptions, distributions, fees, valuations; audit trail
```

## 3. Requirements the token must meet

| Requirement | Why |
|---|---|
| **Permissioned token standard** with on-chain identity (ERC-3643 / T-REX class or equivalent) | Transfers only between eligible, KYC-verified holders `[F]` the standard exists for this purpose |
| Transfer rules: jurisdiction blocks, holder caps, lock-ups, max holders | Mirrors exemption limits from counsel |
| Freeze, forced transfer, recovery | Court orders, sanctions, lost keys; legal register primacy |
| Pause and upgrade under multi-sig with time-lock | Security; regulatory change clause |
| Snapshot for distributions and votes | Pay the right holders at record date |
| Network: low-fee EVM chain with institutional support | Cost and vendor compatibility; final choice with vendor `[A]` |
| Independent smart-contract audit before mainnet | Non-negotiable |
| Portability: export of full register and history | Exit from vendor without losing records |

## 4. Vendor categories and shortlist to RFP `[A]`

Shortlist is a starting point for quotes, not a recommendation of any vendor.

| Category | Examples to approach | Must prove |
|---|---|---|
| Tokenization platform | Tokeny (ERC-3643 originator), Securitize, Brickken, other LatAm-active platforms | Real-estate references, Spanish support, white-label portal, permissioned standard, register export, LatAm investor onboarding |
| Custody / wallets | Fireblocks-based providers, licensed custodians (prefer a Panamanian VASP if S1 law passes) | Licence status, insurance, segregation, SOC 2 |
| KYC / KYB | Sumsub, Onfido, Veriff, local providers | Panamanian cédula and passport coverage, PEP lists, UBO checks |
| On-chain AML | Chainalysis, TRM Labs, Elliptic | Wallet risk scoring, travel-rule support |
| Smart-contract audit | Independent audit firm | Track record on permissioned tokens |
| Payments | Panamanian bank for the vehicle; stablecoin on/off ramp only if counsel allows | Account opening for SPV/trust, cross-border receipts |

## 5. RFP scoring criteria

Regulatory fit and licence posture (25) · real-estate track record (15) · investor UX in Spanish (10) · compliance tooling depth (15) · data portability and exit terms (10) · total cost per offering and per year (15) · security (audits, SOC 2, insurance) (10).

## 6. Data model additions (for [[../../09_Data_and_AI/Data Architecture and Canonical Entities]])

New entities, owned by the program, read by BluePrint:
`TokenizedOffering` (property, vehicle, token contract, status, terms version) · `Vehicle` (type SPV/trust, registry data, bank account) · `InvestorHolding` (investor, offering, quantity, legal-register ref, token-ledger ref, reconciliation status) · `Distribution` (record date, gross, withholding, net, evidence) · `Valuation` (date, appraiser, value, report evidence) · `ComplianceCase` (KYC status, screening results, expiry).

Rule: **no `Distribution` or `Valuation` is recorded without its evidence document**, consistent with BluePrint's no-attachment-no-record principle.

## 7. What can be done before any law

Vendor RFP and selection · sandbox/testnet deployment of a dummy property token · end-to-end dry run with staff as test investors · reconciliation script legal register ↔ token ledger · BlankCRM investor pipeline configuration · BluePrint evidence rules for distributions. None of this requires selling a token.
