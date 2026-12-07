---
project: B_RealEstate
title: "C03 to C05 RFPs: tokenization platform, custody/KYC/on-chain analytics, trustee"
type: rfp
language: en (send in English or Spanish as the vendor prefers)
status: READY TO SEND (after owner review)
owner: Esteban
last_updated: 2026-12-07
tags: [tokenization, rfp, vendors]
---

> Usage: send C03 to 3 to 5 platforms, C04 to 2 or 3 per category, C05 to 3 Panamanian fiduciarias. Score every answer with C06. Use the **same** company description for all (below). Do not share investor data or a specific property in the RFP.

## Common company description (paste into every RFP)

We are a Panama-based real-estate company preparing a program to offer fractional interests in single, income-producing Panamanian properties. One vehicle per property (licensed trust or single-purpose company). Interests will be represented by permissioned tokens. We act as sponsor only: we do not hold investor funds or keys. Launch depends on our counsel's confirmation of the legal route; we want vendors selected and a testnet dry run completed beforehand. Initial scale: [[1 pilot vehicle, 20 to 100 investors]]; target [[N vehicles]] in 24 months.

# C03. RFP: Tokenization platform

**Questions**
1. Token standard(s) supported; on-chain identity/eligibility model; transfer-rule modules (jurisdiction, holder cap, lock-up, max balance).
2. Admin functions: freeze, forced transfer, recovery, pause, mint/burn; multi-sig or MPC; timelocks.
3. Networks supported; who pays gas; cost predictability.
4. Investor onboarding portal: white-label, **Spanish** UI, mobile, e-signature, document room, voting, distribution statements.
5. KYC/KYB integrations; Panama cédula and passport coverage; UBO collection.
6. Distribution tooling: record-date snapshots, fiat payout file export for banks, withholding fields.
7. Register: export of full holder register and history (format, frequency); support for "legal register prevails" reconciliation.
8. Regulatory posture: licences held (where), experience with Latin American regulators, sandbox applications supported.
9. Real-estate references (name, jurisdiction, size) we can call.
10. Security: smart-contract audits (reports), SOC 2 / ISO 27001, insurance, incident history.
11. Exit: migration support, data ownership, termination assistance.
12. Pricing: setup per vehicle, annual fee, per-investor fee, per-transaction fee, testnet/sandbox cost.
13. Timeline to deploy a vehicle once documents are final.

# C04. RFP: Custody, KYC and on-chain analytics

**Custody:** licence status and jurisdiction (and plans under a Panama VASP law); custody model (MPC/HSM, segregated accounts); insurance; SOC reports; support for permissioned tokens and recovery flows; integration with platform shortlist; pricing.
**KYC/KYB:** document and biometric coverage for Panama and LatAm; PEP and sanctions lists; adverse media; UBO workflows; ongoing monitoring; data residency; API and portal; pricing per check.
**On-chain analytics:** wallet risk scoring; sanctions exposure; travel-rule support; alerting API; coverage of our chosen networks; pricing.

# C05. RFP: Panamanian trustee (fiduciaria)

1. Licence (Superintendencia de Bancos) and years operating real-estate administration trusts.
2. Willingness and experience administering a trust whose beneficial participations are represented digitally; internal approvals needed.
3. Register keeping: can you maintain the beneficiary register and reconcile daily with a token ledger export?
4. Act as multi-sig signer for administrative token actions (2 of 5 keys).
5. Bank accounts: opening timeline for the trust; payout capability to many beneficiaries.
6. AML: your KYC on beneficiaries; reliance on our KYC vendor; who files reports.
7. Reporting to beneficiaries; audit coordination.
8. Fees: setup, annual (fixed or % of assets), per-distribution, termination.
9. Timeline from signed engagement to trust constituted.
