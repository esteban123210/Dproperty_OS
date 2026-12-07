---
project: B_RealEstate
title: "R01 Law Text Mapping Worksheet"
type: worksheet
status: v1.0 (ready to use the day a law or counsel opinion lands)
owner: Esteban
last_updated: 2026-12-07
tags: [tokenization, regulatory, mapping]
---

# Law Text Mapping Worksheet

**When to use:** the day (a) a relevant law or SMV acuerdo is published in the Gaceta Oficial, or (b) the securities counsel opinion (C01) arrives. Target: every row resolved within **10 working days**.

**How:** for each question, quote the article that answers it, state the decision, and list the clauses to edit. Find all clauses with: `grep -rn "LAW-DEPENDENT" 02_Offers/09_Tokenization/`.

## 1. Regime questions
| # | Question | Article / opinion § | Answer | Files to update |
|---|---|---|---|---|
| Q1 | Are tokenized real-estate participations securities? Which regime (registered, exempt, special tokenization regime)? | | | 03, T05 cover, T14 |
| Q2 | Exemption / regime limits: max offerees, purchasers, holders, ticket size, investor type | | | X01 §2, T03 §5.3, T08 Part E |
| Q3 | Who may place/distribute? Licence needed? Can brokers receive referral fees? | | | T09 §1, T14 §Socios, X04 rules, 01 roles table |
| Q4 | Is a platform/issuer/custodian licence required? For whom? Timeline? | | | R02, 08 checklist, C03/C04 |
| Q5 | Legal effect of DLT registers: can the token ledger be the legal register? | | | T01 §6, T02 Art 4, T03 §2-3, T04 §1 |
| Q6 | Custody: is self-custody allowed? Must custodians be licensed VASPs? | | | T04 §4, P06 |
| Q7 | Stablecoins/crypto for subscriptions or distributions allowed? | | | T06 §2, P01 §4, P02 §4, X01 §4 |
| Q8 | Secondary trading: allowed venues, conditions | | | T04 §9, P04 §4 |
| Q9 | Disclosure format: prospectus/memorandum requirements, periodic reporting to regulator | | | T05, P07 |
| Q10 | AML: new obligated subjects, travel rule, supervisor, reporting form | | | P01 |
| Q11 | Marketing rules, mandatory disclaimers, advertising approval | | | T14, M05, M02 |
| Q12 | Foreign investors: restrictions or passporting | | | T03 annex, T08 Part B, X01 §2 |
| Q13 | Transition / sandbox provisions, deadlines | | | R02, 08 |
| Q14 | Tax provisions specific to tokenized assets | | | C02, T05 §11, M04 |
| Q15 | Consumer protection: cooling-off, complaints, investor compensation | | | T06, P07 |

## 2. Clause register (current LAW-DEPENDENT markers, 2026-12-07)
| File | Markers |
|---|---|
| T01 Contrato de Fideicomiso | 3 (§6 emisión digital, §15 cambio normativo, header) |
| T02 Pacto Social | 1 (Art 4) |
| T03 Acuerdo de Inversionistas | 2 (§2 fracciones, §5.3 límite de tenedores) |
| T04 Términos del Token | 4 (§4.2 autocustodia, §8 migración, §9 secundario, header) |
| T05 Memorando | 1 (formato) |
| T06 Suscripción | 1 (§6 f asesoría) |
| T08 Cuestionario | 2 (Parte E, header) |
| T09 Patrocinio | 1 (§1 colocación) |
| T14 Mercadeo | 2 (post-autorización, socios) |
| P02-P05 | 1 (P04 §4 secundario) |

Re-count after edits; the target is zero unresolved markers before launch.

## 3. Sign-off
| Item | Responsible role | Date |
|---|---|---|
| All Q rows answered with citations | Securities counsel | |
| Templates updated and version bumped to v1.0 | Program Lead | |
| AML manual updated | Compliance Officer | |
| Token parameters (X01) updated | Program Lead + vendor | |
| Owner approval to proceed to R5 | Owner (CEO) | |
