---
project: B_RealEstate
title: "X02 Testnet Dry Run: Test Plan and Acceptance Tests"
type: test_plan
status: v0.9
owner: Esteban
last_updated: 2026-12-07
tags: [tokenization, technology, testing, dry-run]
---

# Testnet Dry Run

**Purpose:** prove the full lifecycle works **before** any law or sale, using a fictitious property ("Inmueble Demo"), the selected vendor's sandbox, testnet tokens and **no real money**. Participants: 5 staff acting as investors (roles: INV-1 to INV-5), Program Lead, Compliance Officer, Fiduciary contact, vendor.

**Pass rule:** every test passes, and X03 reconciliation is clean after every step.

| ID | Test | Steps | Expected result |
|---|---|---|---|
| TC-01 | Onboarding happy path | INV-1 completes T08, KYC sandbox, accepts T07/T11 | Claim KYC_APPROVED issued; BlankCRM stage = "KYC aprobado" |
| TC-02 | KYC rejection | INV-5 declares US person | Not eligible; no wallet whitelisted; CRM stage = "No elegible" |
| TC-03 | Comprehension test fail | INV-2 answers T08 §12 wrong | Cannot proceed until correct |
| TC-04 | Subscription and minimum not reached | Raise below minimum; close | No mint; refund list via T13-F5; BluePrint records refund evidence |
| TC-05 | Subscription and issuance | Raise ≥ minimum; T13-F1 | Tokens minted = Participaciones; register updated; X03 clean |
| TC-06 | Transfer during lock-up | INV-1 → INV-3 | Rejected by contract |
| TC-07 | Transfer to non-whitelisted wallet | After lock-up, INV-1 → random wallet | Rejected |
| TC-08 | Valid secondary transfer | After lock-up, INV-1 → INV-3 (both eligible) | Succeeds; register updated; X03 clean |
| TC-09 | Holder cap | Attempt to add holder beyond cap | Rejected |
| TC-10 | Distribution | T13-F2 with sample rent and expenses | Snapshot correct; payout file correct per holder; evidence in BluePrint |
| TC-11 | Lost key recovery | INV-4 reports lost access; T13-F3 | Tokens reassigned to new verified wallet; old frozen |
| TC-12 | Security incident S1 drill | Simulate compromised signer | Pause within 15 min; signer rotated; resume with 2 signatures; P06 timeline met |
| TC-13 | Reconciliation break | Manually edit register to differ | X03 flags break; stop-the-line; corrected via forced transfer or register fix |
| TC-14 | Vote | Assembly on "sale of property" | Votes weighted by snapshot; result recorded with T13-F6 |
| TC-15 | Sanctions hit on existing holder | Flag INV-3 in screening sandbox | Wallet frozen; distributions withheld; escalation logged |
| TC-16 | Inheritance | INV-2 "deceased"; heir onboarded | Heir passes KYC; forced transfer; withheld distributions released |
| TC-17 | Buyback and burn | P04 §3 window | Tokens burned; supply = register |
| TC-18 | Register export and migration drill | Export full history from vendor | File complete and re-importable; matches register |
| TC-19 | Exit and liquidation | T13-F7 | All tokens burned; register closed; final distribution evidence |

**Output:** a dry-run report (date, results per test, issues, fixes, sign-off by Program Lead, Compliance Officer, Fiduciary). Store in the program folder; log completion in `00A - SESSION HANDOFF`.
