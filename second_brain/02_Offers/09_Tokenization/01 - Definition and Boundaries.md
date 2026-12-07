---
project: B_RealEstate
title: "Tokenization Program: Definition and Boundaries"
type: offer_definition
status: Draft v1.0
owner: Esteban
last_updated: 2026-12-07
tags: [tokenization, definition, boundaries]
---

> Precedence: [[../../01_Canon/00 - Precedence and Canonical Reconciliation]]

# Definition and Boundaries

## Definition `[T]`

The Tokenization Program lets investors acquire **fractional economic interests in a single Panamanian property** that Dproperty Select has curated. The legal interest (shares in a property-holding company, or beneficial participations in a trust) is the real asset. The **token is the digital record and transfer mechanism** for that interest, never a substitute for it.

> [!IMPORTANT] The token is not the deed
> Transferring a token does not transfer title to Panamanian real estate. Title moves only by public deed registered in the Registro Público. Our structure therefore puts title in a vehicle once, and tokenizes the vehicle. `[F]` (Chambers Panama Blockchain 2026 guide; confirm with counsel `[R]`)

## Roles in a tokenized offering

Each role must be assigned to a named legal person before launch. Dproperty should hold as few regulated roles as possible.

| Role | What it does | Who should hold it |
|---|---|---|
| **Originator / sponsor** | Finds and curates the property, negotiates purchase, structures the deal | **Dproperty** (via Dproperty Select) |
| **Issuer** | The legal vehicle whose interests are sold | **One SPV or trust per property** (never Dproperty itself) |
| **Trustee (if trust)** | Holds title on behalf of beneficiaries | Licensed fiduciaria (Superintendencia de Bancos) |
| **Asset / property manager** | Leasing, maintenance, rent collection | Dproperty or a contracted manager, under a management agreement |
| **Placement / distribution** | Markets and sells the interests | **LAW-DEPENDENT**: today likely requires a licensed casa de valores if the interest is a security `[A]` |
| **Tokenization platform** | Smart contracts, investor wallets, transfer rules | Vendor |
| **Custodian** | Holds keys or digital assets for investors | Vendor (licensed where required) |
| **Transfer agent / registrar** | Keeps the legal holder register | SPV secretary or vendor; legal register prevails over chain |
| **KYC / AML** | Identity, sanctions, PEP, source of funds | Dproperty compliance function using vendor tools |
| **Payments** | Subscriptions in, distributions out | Panamanian bank account of the SPV; stablecoin rails only if permitted |
| **Auditor / valuer** | Annual accounts, independent valuation | Independent firms |

## What the program owns

- Asset eligibility and curation rules (via Dproperty Select governance).
- Deal structuring templates, offering document set, investor communications.
- Per-property operating calendar: distributions, reporting, valuation, AGMs, exit.
- Integration rules between the legal register, the token ledger, BlankCRM and BluePrint.

## What it does NOT own

- **Custody of investor funds or keys.** Bought from licensed providers.
- **Money movement, FX, escrow.** Bank and payment providers.
- **Smart-contract development.** Vendor platform with an independent audit; no in-house Solidity.
- **Secondary trading venue.** Only via a licensed venue if and when the law allows one.
- **Legal title to properties.** Always in the SPV or trust, never in Dproperty.
- **Investment advice.** Materials describe; they never recommend suitability without the required license.

## Why buy, not build `[A]`

Dproperty's advantage is sourcing and curating property, not writing financial smart contracts. Building in-house adds audit cost, security liability and a regulatory surface (operating a platform) that a licensed vendor already carries. Revisit only after five or more live offerings.
