---
project: B_RealEstate
title: "X03 Register Reconciliation Spec"
type: spec
status: v1.0 (script tested 2026-12-07 on sample data)
owner: Esteban
last_updated: 2026-12-07
tags: [tokenization, technology, reconciliation, control]
---

# Register Reconciliation

## Rule
The **legal register** (beneficiary or share register kept by the trustee or secretary) is the source of truth. The **token ledger** (on-chain balances exported by the platform) must match it exactly. Any difference is a **stop-the-line** event: no mint, transfer approval, distribution or vote until resolved.

## Frequency
Daily, and immediately before: issuance, distribution snapshot, vote snapshot, buyback, liquidation.

## Inputs
- `register.csv`: `holder_id, wallet, units` (one row per holder-wallet; export from the trustee register).
- `ledger.csv`: `wallet, balance` (platform export or chain query at the same timestamp).
- Expected supply (Participaciones issued).

## Tool
`reconcile_register.py` in this folder. Run:
```
python3 reconcile_register.py register.csv ledger.csv --supply 1000
```
Exit code `0` clean · `1` breaks · `2` input error. `--json` prints machine-readable output for BluePrint ingestion.
Sample files in `sample_data/` (one clean, one with every break type). Wallet comparison is case-insensitive.

## Break types and response
| Break | Meaning | Response |
|---|---|---|
| `BALANCE_MISMATCH` | Same wallet, different amounts | Investigate; correct ledger via T13-F3 |
| `MISSING_ON_CHAIN` | Holder in register, no tokens | Mint or forced transfer to holder (T13-F3) |
| `UNREGISTERED_ON_CHAIN` | Tokens in a wallet not in the register | Freeze wallet; investigate (possible S1 incident, P06) |
| `WALLET_SHARED_BY_HOLDERS` | Two holders mapped to one wallet | Data error in register; fix register record |
| `REGISTER_NO_WALLET` | Holder without wallet | Assign verified wallet before next action |
| `SUPPLY_MISMATCH` / `TOTAL_MISMATCH` | Totals differ from expected | S2 incident; full review |

## Evidence
Each run's output is saved (date-stamped) and referenced in BluePrint as the control evidence for the period (X05).
