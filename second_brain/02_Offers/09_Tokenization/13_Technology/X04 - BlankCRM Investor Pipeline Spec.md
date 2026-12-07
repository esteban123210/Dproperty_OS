---
project: B_RealEstate
title: "X04 BlankCRM Investor Pipeline Spec"
type: spec
status: v0.9
owner: Esteban
last_updated: 2026-12-07
tags: [tokenization, blankcrm, gohighlevel, pipeline]
---

> BlankCRM (powered by GoHighLevel) owns the investor commercial lifecycle. It **stores status, not documents or KYC data**: identity documents stay in the KYC vendor; signed documents in the legal archive. See `02_Offers/02_BlankCRM/12 - GoHighLevel Build Manifest.md` for build conventions.

# BlankCRM Investor Pipeline

## Pipeline: "Inversionistas Tokenización"
| # | Stage | Entry trigger | Exit criterion | Automation |
|---|---|---|---|---|
| 1 | Lista de espera | T12 form submitted | Program authorised (legal go) | Educational nurture only; **no price/return content** (T14) |
| 2 | Invitado a oferta | Legal go + offering open | Starts onboarding | Send memorandum link (portal), log delivery |
| 3 | En verificación (KYC) | Started T08 in portal | KYC result received | Reminder D+2, D+5 |
| 4 | KYC aprobado | Vendor webhook: approved | Signs T06 | Task to Program Lead to confirm allocation |
| 4b | No elegible | Vendor or Compliance rejection | Terminal | Polite closure email; no reason disclosed if AML-related |
| 5 | Suscripción firmada | e-signature completed | Funds received | Payment instructions (vehicle account only); reminder D+3 |
| 6 | Fondos recibidos | Bank confirmation (manual or bank feed) | Closing | Confirmation email |
| 7 | Emitido | T13-F1 executed | Ongoing | Welcome pack, portal access |
| 8 | Inversionista activo | | Exit or transfer | Quarterly report notifications |
| 9 | Reembolsado / Salida | Refund (T13-F5) or exit | Terminal | |

## Custom fields (contact)
`tok_investor_type` (natural/jurídica) · `tok_country_residence` · `tok_us_person` (bool) · `tok_pep` (bool) · `tok_risk_tier` (bajo/medio/alto) · `tok_kyc_status` · `tok_kyc_expiry` (date) · `tok_vendor_ref` (KYC case id, **no documents**) · `tok_wallet_whitelisted` (bool) · `tok_interest_band` · `tok_waitlist_source`.

## Custom fields (opportunity, one per investor per vehicle)
`tok_vehicle` · `tok_units_requested` · `tok_units_allocated` · `tok_amount_usd` · `tok_subscription_signed_at` · `tok_funds_received_at` · `tok_issuance_tx_ref`.

## Tags
`tok-waitlist`, `tok-vehicle-<code>`, `tok-edd` (enhanced due diligence), `tok-frozen`.

## Rules
- Brokers, B_ Partners and franchisees **cannot** see this pipeline and receive no referral commissions until counsel clears it (T14).
- No AML reasoning is ever written in CRM notes; only the status.
- Every stage change from 5 onward must match an evidence record in BluePrint (X05).
