---
project: B_RealEstate
title: "W01 Worked Example Vehicle: Edificio Demo (FICTITIOUS)"
type: worked_example
status: v1.0 (fictitious property, illustrative inputs [A], Design E)
owner: Esteban
last_updated: 2026-12-07
tags: [tokenization, worked-example, pilot, launch]
---

> [!WARNING] Fictitious
> "Edificio Demo" does not exist. Every figure uses the illustrative Design E inputs from `14_Commercial/Tokenization_Economics_Model.xlsx` ("Recommended design" sheet). Purpose: show **every variable in every template filled once**, so a real pilot is a matter of replacing values, not designing. Never show this to investors.

# Worked Example: Compartimento "Edificio Demo"

## 1. The asset
| Item | Value |
|---|---|
| Property | Edificio Demo, 10 rented apartments, Panama City (fictitious) |
| Purchase price | 2,200,000 USD |
| Gross rent at full occupancy | 158,400 USD/yr (7.2% gross yield) |
| Leases | 10 leases, average 18 months remaining |
| M01 score | Knock-outs passed; scored 380/500 (fictitious) |

## 2. Structure
Compartment 01 of the umbrella trust "Fideicomiso Inmobiliario [[MARCA]]" (T01 with clause DECIMOQUINTA BIS). Licensed trustee holds title. Dproperty is sponsor (T09) and co-invests 5%.

## 3. The raise (all-or-nothing)
| Line | USD | Source |
|---|---|---|
| Purchase price | 2,200,000 | T15 |
| Transfer tax, notary, registry (2.5%) | 55,000 | C02 to confirm |
| Dproperty structuring fee (1%) | 22,000 | T09 §2 BIS |
| Shared legal, setup, token deployment, appraisal, initial reserve (compartment share) | 30,000 | C01, C03, C05 quotes |
| Placement fee (1.5% of raise) | 35,145 | Licensed placer |
| Surplus to reserve | 855 | P02 |
| **Total raise** | **2,343,000** | |
| Price per Participación / token | 1,000 | X01 |
| **Participaciones = tokens** | **2,343** | X01 total supply |
| Dproperty co-investment (5%) | 117 tokens | T01 CUARTA |
| Minimum raise | 2,343,000 (all-or-nothing: below this the property is not bought and funds are refunded, T06 §4) | T13-F5 |
| Minimum ticket | 5 tokens (5,000 USD) `[A]` | X01 §2 |

## 4. Year-1 cash flow (Base case)
| Line | USD/yr |
|---|---|
| Gross rent | 158,400 |
| Vacancy and bad debt (7%) | -11,088 |
| Operating costs (22% of gross rent) | -34,848 |
| Property manager (8% of collected rent, T10) | -11,785 |
| **Net operating income** | **100,679** |
| Compartment fixed costs (trustee, platform, KYC, audit share) | -9,250 |
| Distributable before Dproperty fee | 91,429 |
| Dproperty fee (10%, T09 §2 BIS) | -9,143 |
| **Distributable to investors** | **82,286** |
| Per token per year / per quarter | 35.12 / 8.78 |
| **Investor cash yield on 1,000** | **3.5%** |
| Direct-ownership yield on same building | 4.5% (gap 0.9 pp: **passes**) |

Plus any appreciation at exit (not included in cash yield). Dproperty earns 22,000 at closing + about 9,100/yr, plus returns on its 117 tokens.

## 5. Template variables, filled
| Template | Variable | Example value |
|---|---|---|
| T01 | [[NOMBRE DEL INMUEBLE]] / Folio | Edificio Demo / Folio [[real folio]] |
| T01 | [[NÚMERO TOTAL]] Participaciones | 2,343 |
| T01 | [[MONTO MÍNIMO]] | 2,343,000 USD |
| T01 | [[PORCENTAJE DE COINVERSIÓN]] / plazo | 5% / 24 months |
| T01 | Reserve (UNDÉCIMA 3) | 3 months of operating costs |
| T01 | Duration | 7 years, extendable by Assembly |
| T03 | Lock-up | 12 months |
| T03 | Holder cap | per counsel (example: 99) |
| T03 / T01 | Reserved-matter majority | 66.7% |
| T04 | Symbol | DP-DEMO01, decimals 0 |
| T04 / P06 | Admin multi-sig | 3 of 5, 48 h timelock |
| T06 | Payment window | 5 business days from acceptance |
| T06 | Refund deadline if minimum missed | 10 business days |
| T08 | Enhanced due diligence threshold | Investment > 50,000 USD or PEP |
| T09 | Fees | 1% structuring; 10% of distributable income |
| T10 | Approval threshold for repairs | 2,500 USD |
| P02 | Distribution frequency / payment | Quarterly / within 30 days |
| P03 | Appraisal | Annual, rotate appraiser every 3 years |
| P04 | Target hold / buyback | 5 to 7 years / optional annual window up to 5% at NAV −10% |

## 6. Launch-day timeline for this compartment (T = counsel go in writing)
| Day | Action | Artifact |
|---|---|---|
| Before T | T15 signed with seller (conditional, escrowed deposit), umbrella trust constituted, testnet dry run passed | T15, T01, X02 |
| T | R01 completed; LAW-DEPENDENT clauses updated; X01 parameters locked | R01, X01 |
| T+1 | Contract deployed on mainnet after audit; whitelist empty | X01 §6 |
| T+2 | Memorandum (T05) to waitlist (BlankCRM stage 2); portal opens | M05 B1, X04 |
| T+2 to T+30 | KYC, subscriptions, payments to compartment account | T08, T06, P01 |
| T+31 | Close: minimum check; T13-F1; purchase deed signed and registered | T13, T15 |
| T+32 | Mint 2,343 tokens; register reconciled (X03 clean) | reconcile_register.py |
| T+120 | First quarterly distribution and report | P02, M03, T13-F2 |
