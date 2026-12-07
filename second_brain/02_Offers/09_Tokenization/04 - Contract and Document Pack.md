---
project: B_RealEstate
title: "Tokenization Program: Contract and Document Pack"
type: legal_note
status: Draft v0.5 (skeletons for counsel)
owner: Esteban
last_updated: 2026-12-07
tags: [tokenization, contracts, templates, legal]
---

> Precedence: [[../../01_Canon/00 - Precedence and Canonical Reconciliation]]
> **Not legal advice.** These are clause skeletons so counsel drafts from a finished structure instead of a blank page. Executed documents never live in Obsidian; they go to the secure legal archive.

# Contract and Document Pack

> [!NOTE] Update 2026-12-07
> Full Spanish drafts now exist in `10_Legal_Templates_ES/` (T01 to T15) and `11_Policies/` (P01 to P07); counsel and tax briefs in `12_Counsel_and_Vendors/`. Word versions in `_exports/`. Items 1 and 2 (opinions) and the counsel review of every draft remain open `[R]`.

## How to read this

- `READY-NOW`: can be finalised by counsel today; no pending law changes it.
- `LAW-DEPENDENT`: draft now, but the clause will be rewritten against the final law and regulations.
- Language: final versions in **Spanish** (governing text), with English convenience translations for foreign investors.

## 1. Full document inventory

| # | Document | Parties | Status | Notes |
|---|---|---|---|---|
| 1 | Securities and structure legal opinion | Counsel → Dproperty | **Missing `[R]`** | Gate for everything else |
| 2 | Tax opinion | Tax counsel → Dproperty | Missing `[R]` | See [[03 - Legal Structure]] §5 |
| 3 | SPV articles (pacto social) **or** trust deed (contrato de fideicomiso) | Sponsor, trustee | READY-NOW | Template per property |
| 4 | Shareholder / beneficiaries agreement | Vehicle, investors | READY-NOW + LAW-DEPENDENT clauses | Skeleton §2.1 |
| 5 | Token terms and conditions | Vehicle, investors | LAW-DEPENDENT | Skeleton §2.2 |
| 6 | Offering memorandum / información del emisor | Vehicle | LAW-DEPENDENT format, READY-NOW content | Skeleton §2.3 |
| 7 | Subscription agreement | Vehicle, investor | READY-NOW | Skeleton §2.4 |
| 8 | Risk disclosure statement | Vehicle → investor | READY-NOW | Skeleton §2.5 |
| 9 | Investor qualification questionnaire | Investor | LAW-DEPENDENT thresholds | Mirrors exemption criteria |
| 10 | KYC / AML policy and procedures manual | Dproperty | READY-NOW | Extends [[../../07_Legal_and_Compliance/Compliance Package]] §3.3 |
| 11 | Property purchase agreement (promesa + escritura) | Seller, vehicle | READY-NOW | Standard conveyancing |
| 12 | Property management agreement | Vehicle, manager | READY-NOW | Fees, KPIs, reporting, termination |
| 13 | Sponsor / servicing agreement | Vehicle, Dproperty | READY-NOW | Skeleton §2.6, conflicts of interest |
| 14 | Tokenization platform services agreement | Dproperty or vehicle, vendor | READY-NOW | SLA, audit, IP, exit/portability of register |
| 15 | Custody agreement | Vehicle/investors, custodian | LAW-DEPENDENT (VASP licence) | |
| 16 | Placement / distribution agreement | Vehicle, licensed casa de valores | LAW-DEPENDENT | If counsel says a licensed placer is required |
| 17 | Smart-contract audit engagement | Vendor or Dproperty, auditor | READY-NOW | Independent auditor |
| 18 | Distribution (dividend) policy | Vehicle | READY-NOW | Frequency, reserves, currency |
| 19 | Valuation policy | Vehicle | READY-NOW | Independent appraiser, annual |
| 20 | Redemption, buy-back and exit policy | Vehicle | READY-NOW + LAW-DEPENDENT (secondary) | Skeleton §2.7 |
| 21 | Privacy notice and data processing terms | Dproperty, investors | READY-NOW | Ley 81 de 2019 on personal data `[A]` |
| 22 | Marketing materials disclaimer set | Dproperty | READY-NOW | No return guarantees; past performance language |
| 23 | Broker / referral agreement for token offerings | Dproperty, partners | LAW-DEPENDENT | **No transaction-based commission to unlicensed referrers on securities** until counsel clears it `[A]` |
| 24 | Regulator application pack (sandbox or licence) | Dproperty | LAW-DEPENDENT | Assemble from this folder |

## 2. Clause skeletons (core six)

### 2.1 Shareholder / beneficiaries agreement
1. Definitions (Property, Vehicle, Token, Legal Register, Token Ledger, Qualified Investor).
2. **Primacy of the Legal Register** over the Token Ledger; correction procedure.
3. Classes of interest; one token = one share/participation (no fractions of the legal unit). `LAW-DEPENDENT` if DLT registers become legally recognised.
4. Governance: reserved matters needing investor vote (sale of the property, new debt above threshold, change of manager, amendment of terms); quorum; voting via platform with legal record.
5. Distributions: waterfall (operating costs → reserves → management fee → investor distributions → sponsor promote if any).
6. Transfer restrictions: only to whitelisted (KYC-verified, eligible) holders; lock-up period; right of first refusal if desired.
7. **Forced transfer and recovery**: lost keys, court orders, sanctions hits, death/inheritance.
8. Drag-along / tag-along on sale of the property.
9. Information rights: quarterly report, annual audited accounts, annual valuation.
10. Conflicts of interest: sponsor dealings, related-party contracts disclosed and capped.
11. Dispute resolution: arbitration in Panama (CeCAP) or courts; governing law Panama.

### 2.2 Token terms and conditions
1. What the token represents and what it does not (no title to the property, no debt claim on Dproperty).
2. Blockchain network, token standard, contract addresses, upgradeability and who controls admin keys.
3. Eligibility and whitelisting; consequences of transfer to a non-eligible wallet (blocked).
4. Custody options (custodial wallet vs self-custody where allowed).
5. Technical risk: forks, network outage, smart-contract bugs, key loss.
6. Migration clause: right to migrate the token to another network or platform with the legal register preserved. `LAW-DEPENDENT`
7. Regulatory change clause: the vehicle may amend token mechanics to comply with new law without investor consent, provided economic rights are not reduced.

### 2.3 Offering memorandum (contents)
Issuer and sponsor description · property description, title status, photos, appraisal · business plan and rent roll · use of proceeds · fees (all of them, in one table) · distribution policy · risk factors · conflicts of interest · governance and voting · tax summary (from tax opinion) · transfer restrictions and liquidity · token mechanics · exit strategy and horizon · legal opinion summary · contacts and complaints procedure.

### 2.4 Subscription agreement
Investor representations (identity, source of funds, eligibility, read the memorandum, can bear total loss) · amount and price per token · payment instructions (vehicle bank account; never Dproperty's operating account) · minimum raise and **refund if minimum not reached by deadline** · issuance timing · acceptance or rejection at vehicle's discretion · AML cooperation · data consent.

### 2.5 Risk disclosure (minimum headings)
Total loss possible · illiquidity (no guaranteed secondary market) · property-market and vacancy risk · concentration (single asset) · regulatory change, including that new law may require restructuring · technology and custody risk · currency and stablecoin risk if used · conflicts of interest · tax change · forced-transfer powers of the vehicle.

### 2.6 Sponsor / servicing agreement (Dproperty ↔ vehicle)
Services (sourcing, structuring, investor relations, reporting) · fees with truth labels from [[07 - Economics]] · standard of care · co-investment commitment by Dproperty (skin in the game) · removal of sponsor by investor vote for cause · non-compete on competing properties in same building · data ownership (investor data belongs to the vehicle; Dproperty processes it).

### 2.7 Redemption and exit policy
Target holding period · sale process (independent valuation, investor vote, broker marketing) · buy-back window funded from reserves, if any, at NAV with a discount · treatment if secondary trading becomes legal (`LAW-DEPENDENT`) · wind-up and final distribution.
