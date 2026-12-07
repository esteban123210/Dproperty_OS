---
project: B_RealEstate
title: "X01 Token Configuration Spec (per offering)"
type: spec
status: v0.9
owner: Esteban
last_updated: 2026-12-07
tags: [tokenization, technology, configuration]
---

# Token Configuration Spec

Fill one copy per vehicle. Values flagged **COUNSEL** come from the legal opinion; **VENDOR** from the selected platform. This sheet becomes Annex C of T01.

## 1. Identity
| Parameter | Value | Source |
|---|---|---|
| Vehicle legal name | [[ ]] | T01/T02 |
| Token name / symbol | [[Dproperty <Inmueble>]] / [[DP-XXX]] | Program |
| Network | [[ ]] | VENDOR |
| Standard | Permissioned with on-chain identity (ERC-3643 class) | 05 §3 |
| Decimals | 0 | T03 §2 |
| Total supply | = number of Participaciones [[N]] | T01 |
| Price per token (primary) | [[ ]] USD | M04 |

## 2. Compliance rules (enforced in contract)
| Rule | Value | Source |
|---|---|---|
| Allowed investor countries | [[list]] | COUNSEL |
| Blocked countries | US + sanctioned + FATF call-for-action | COUNSEL / P01 |
| Max number of holders | [[ ]] | COUNSEL (exemption cap) |
| Min holding per investor | [[ ]] tokens | M04 |
| Max holding per investor | [[ ]] % of supply | Program |
| Lock-up after issuance | [[ ]] months (transfers blocked except forced) | T03 §5.2 |
| Eligibility claim required | "KYC_APPROVED" + "ELIGIBLE_<VEHICLE>" | P01 |
| Claim expiry | KYC refresh cycle per risk tier | P01 §5 |

## 3. Administration
| Parameter | Value |
|---|---|
| Admin model | Multi-sig / MPC [[3 of 5]] (P06 §1) |
| Agent roles | Issuer agent (mint/burn), Compliance agent (freeze/forced transfer), Pauser |
| Timelock on upgrades | [[48 h]] |
| Emergency pause | Any 2 signers, no timelock |
| Upgradeability | Proxy pattern [[yes/no]], VENDOR |

## 4. Distributions and voting
| Parameter | Value |
|---|---|
| Distribution currency | USD bank transfer (off-chain) [[stablecoin only if COUNSEL]] |
| Record date snapshot | Platform snapshot at 23:59 Panama time on record date, reconciled (X03) |
| Voting | Platform e-voting weighted by reconciled balance at snapshot |

## 5. Lifecycle events
Mint at issuance (T13-F1) · forced transfer (T13-F3) · pause (T13-F4) · buyback burn (P04 §3) · final burn (T13-F7).

## 6. Pre-mainnet gates
☐ Independent audit report received, no open critical/high findings · ☐ X02 acceptance tests all pass on testnet · ☐ Counsel sign-off on parameters marked COUNSEL · ☐ Fiduciary sign-off · ☐ Multi-sig signers onboarded and test-signed.
