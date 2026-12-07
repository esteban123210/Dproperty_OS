---
project: B_RealEstate
title: "Tokenization Program: Legal Structure"
type: legal_note
status: Draft v0.5 for counsel
owner: Esteban
last_updated: 2026-12-07
tags: [tokenization, legal, spv, trust, securities, aml, tax]
---

> Precedence: [[../../01_Canon/00 - Precedence and Canonical Reconciliation]]
> **Not legal advice. Local-market variable (Panama).** Every statute reference below is to be confirmed by counsel `[R]`.

# Legal Structure

## 1. Principle

**One property, one vehicle, one register.** Title is put in a vehicle once, by public deed registered in the Registro Público. Investors own interests in the vehicle. The token mirrors the vehicle's legal register; where they disagree, **the legal register wins** and the token ledger is corrected (forced transfer function, see [[05 - Technology Stack]]).

## 2. Two candidate structures

| | **A. SPV company** (Sociedad Anónima or S. de R.L.) | **B. Real-estate trust** (fideicomiso, Ley 1 de 1984 as amended by Ley 21 de 2017 `[A]`) |
|---|---|---|
| Who holds title | The SPV | Licensed trustee (fiduciaria) |
| What investors own | Shares or quotas | Beneficial participations (derechos fiduciarios) |
| Governance | Articles + shareholder agreement; board | Trust deed; trustee acts on instructions; investor committee |
| Bankruptcy remoteness from Dproperty | Good if properly separated | **Strong**: trust assets are segregated by law `[A]` |
| Investor trust / marketing | Familiar | Licensed trustee adds credibility with foreign investors |
| Cost | Lower | Trustee fees on top |
| Securities exposure | Shares are classic securities | Participations sold to many investors are very likely securities too |
| Fit for our first pilot | Faster, cheaper | **Preferred** for credibility and segregation `[A]` |

**Option C (recommended by the economics model): umbrella trust with compartments.** One trust deed, one licensed trustee, one compartment (sub-fund, segregated estate and beneficiary class) per property. Shares fixed costs; each compartment's investors only have rights over their own property. Viability depends on Panamanian trust law allowing segregated compartments `[R]` (C01 question 11). See [[14_Commercial/M04 - Economics Model Notes]].

Recommendation for counsel to test: **C (umbrella trust with compartments) if permitted; otherwise B (single trust); A as last fallback.** Decide by the counsel opinion, not by this note.

## 3. Securities posture (the critical question)

Questions for securities counsel, in this order:

1. Is a fractional interest in a single rental property, sold via token, a "valor" under the Texto Único? `[R]`
2. If yes, does an existing **private-placement exemption** cover a pilot (limited number of offerees and purchasers within a period, or institutional/qualified investors only)? What are the exact numeric limits and conditions? `[R]` Our working assumption is that such an exemption exists with small numeric caps `[A]`; do not rely on it until confirmed.
3. Who may market and place the offering? Does Dproperty need a licensed casa de valores as placement agent? `[R]`
4. Does SMV Opinion 01-2026 or any prior opinion change the answer for real-estate-backed tokens? `[R]`
5. Can investors outside Panama participate, and which foreign securities rules then apply (for example US, EU)? Default: **exclude US persons** until counsel says otherwise. `[A]`

## 4. AML / KYC posture

- Real-estate activity is already supervised for AML in Panama as a non-financial obligated subject (Ley 23 de 2015 framework, UAF reporting) `[A]`. Dproperty's existing KYC duties extend naturally to token investors.
- Requirements we adopt regardless of law: identity verification, beneficial owner identification, sanctions and PEP screening, source of funds above a threshold, **wallet screening** (on-chain analytics), travel-rule readiness, record keeping, suspicious activity escalation.
- A VASP law (scenario S1) would add obligations for whoever holds custody. We avoid holding custody.

## 5. Tax questions for counsel `[R]`

1. Transfer tax and capital-gains treatment when the property goes **into** the vehicle.
2. Treatment of **indirect transfers** of Panamanian real estate via share or participation transfers (each token trade could be one).
3. Withholding on distributions (dividends from SPV vs trust distributions) to local and foreign investors.
4. ITBMS (VAT) on platform, management and placement fees.
5. Annual property tax and who files.

## 6. Property-level legal checklist (per asset)

Title search and certificate from Registro Público · liens and mortgages released or disclosed · zoning and occupancy permits · condominium (PH) regulations allow the use · existing leases assigned · independent appraisal · insurance · environmental or structural reports where relevant.

## 7. Decision required

**Engage Panamanian securities counsel now for a written opinion on sections 3 to 5.** This is the item that converts this folder from preparation into a launch path, and it does not depend on any pending law.
