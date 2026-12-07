---
project: B_RealEstate
title: "X05 BluePrint Evidence Rules and X06 Investor Portal Journeys"
type: spec
status: v0.9
owner: Esteban
last_updated: 2026-12-07
tags: [tokenization, blueprint, evidence, portal, ux]
---

# X05. BluePrint evidence rules for tokenized vehicles

BluePrint's rule applies unchanged: **no attachment, no record.** BluePrint observes and verifies; it never executes mints, transfers or payments.

| Event | Required evidence | Verification level reached |
|---|---|---|
| Subscription received | Signed T06 + bank credit advice | Financially verified |
| Refund | T13-F5 + bank debit advice | Financially verified |
| Issuance | T13-F1 signed (maker + checker) + tx hash + X03 clean report | Operationally verified |
| Rent income | Bank statement line + lease | Financially verified |
| Expense | Invoice/receipt + payment proof | Financially verified |
| Distribution | T13-F2 + snapshot file + bank payout confirmation | Financially verified |
| Valuation / NAV | Signed appraisal (P03) + NAV calculation | Operationally verified |
| Forced transfer / freeze | T13-F3 + supporting document | Operationally verified |
| Vote result | T13-F6 + snapshot | Operationally verified |
| Daily reconciliation | X03 output (`--json`) | Control evidence |
| Period close | Audited financial statements | Closed-period / final |

**Glitch Report signals to watch (COO agent):** recurring reconciliation breaks; KYC expiries not refreshed; distribution paid late versus P02; property manager reports missing evidence (T10 §5); CRM stage advanced without matching evidence.

**Data model entities:** see `05 - Technology Stack` §6.

# X06. Investor portal journeys (vendor white-label, Spanish first)

1. **Discover (pre-launch):** landing page with education and T12 form only; T14 short disclaimer in footer.
2. **Register:** email + phone verification; T11 consent.
3. **Qualify:** T08 questionnaire with comprehension test; jurisdiction blocks immediately.
4. **Verify:** KYC vendor flow (document + selfie); result in minutes or manual review notice.
5. **Read:** memorandum and annexes in a data room; T07 acknowledged section by section.
6. **Subscribe:** choose units (min/max enforced); sign T06 electronically; see payment instructions for the vehicle account.
7. **Wait for close:** status tracker (funds received, minimum reached, closing date); refund messaging if minimum not reached.
8. **Hold:** dashboard with units, NAV, distributions history, documents, tax certificates; wallet shown in plain language ("su registro digital"), never forcing crypto jargon.
9. **Act:** vote in assemblies; request transfer to another eligible investor (after lock-up); report lost access; update KYC.
10. **Exit:** sale notice, final distribution, closure confirmation.

**UX rules:** Spanish default, English toggle; no yield shown without scenario context; every number links to its source document; accessibility AA; mobile first.
