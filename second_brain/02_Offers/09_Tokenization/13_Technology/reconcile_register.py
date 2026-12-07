#!/usr/bin/env python3
"""Reconcile the legal register (source of truth) against a token-ledger export.

Spec: X03 - Register Reconciliation Spec.md (same folder).

Inputs (CSV, UTF-8, header row):
  legal register : holder_id, wallet, units
  token ledger   : wallet, balance
  optional --supply N : expected total units (Participaciones issued)

Output: a report on stdout and exit code
  0 = clean, 1 = breaks found, 2 = input error.

Usage:
  python3 reconcile_register.py register.csv ledger.csv [--supply 1000] [--json]
"""
import argparse
import csv
import json
import sys
from collections import defaultdict


def _read(path, required):
    try:
        with open(path, newline="", encoding="utf-8") as fh:
            rows = list(csv.DictReader(fh))
    except OSError as exc:
        raise ValueError(f"cannot read {path}: {exc}") from exc
    if rows:
        missing = [c for c in required if c not in rows[0]]
        if missing:
            raise ValueError(f"{path}: missing columns {missing}")
    return rows


def _int(value, where):
    try:
        number = int(str(value).strip())
    except ValueError as exc:
        raise ValueError(f"{where}: '{value}' is not a whole number") from exc
    if number < 0:
        raise ValueError(f"{where}: negative amount {number}")
    return number


def reconcile(register_rows, ledger_rows, supply=None):
    breaks = []
    reg = defaultdict(int)
    holders_by_wallet = defaultdict(set)
    for i, row in enumerate(register_rows, start=2):
        wallet = row["wallet"].strip().lower()
        if not wallet:
            breaks.append({"type": "REGISTER_NO_WALLET", "holder_id": row["holder_id"], "line": i})
            continue
        reg[wallet] += _int(row["units"], f"register line {i}")
        holders_by_wallet[wallet].add(row["holder_id"].strip())

    led = defaultdict(int)
    for i, row in enumerate(ledger_rows, start=2):
        wallet = row["wallet"].strip().lower()
        led[wallet] += _int(row["balance"], f"ledger line {i}")

    for wallet, ids in holders_by_wallet.items():
        if len(ids) > 1:
            breaks.append({"type": "WALLET_SHARED_BY_HOLDERS", "wallet": wallet, "holders": sorted(ids)})

    for wallet in sorted(set(reg) | set(led)):
        r, l = reg.get(wallet, 0), led.get(wallet, 0)
        if r == l:
            continue
        if wallet not in led or l == 0:
            kind = "MISSING_ON_CHAIN"
        elif wallet not in reg or r == 0:
            kind = "UNREGISTERED_ON_CHAIN"
        else:
            kind = "BALANCE_MISMATCH"
        breaks.append({"type": kind, "wallet": wallet, "register": r, "ledger": l,
                       "action": "correct token ledger to match register (T13 Form 3)"})

    totals = {"register_units": sum(reg.values()), "ledger_units": sum(led.values())}
    if supply is not None:
        totals["expected_supply"] = supply
        for key in ("register_units", "ledger_units"):
            if totals[key] != supply:
                breaks.append({"type": "SUPPLY_MISMATCH", "source": key,
                               "value": totals[key], "expected": supply})
    elif totals["register_units"] != totals["ledger_units"]:
        breaks.append({"type": "TOTAL_MISMATCH", **totals})

    return {"clean": not breaks, "totals": totals, "breaks": breaks}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("register")
    parser.add_argument("ledger")
    parser.add_argument("--supply", type=int)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    try:
        result = reconcile(_read(args.register, ["holder_id", "wallet", "units"]),
                           _read(args.ledger, ["wallet", "balance"]), args.supply)
    except ValueError as exc:
        print(f"INPUT ERROR: {exc}", file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print("RECONCILIATION", "CLEAN" if result["clean"] else "BREAKS FOUND (stop the line)")
        print("Totals:", result["totals"])
        for b in result["breaks"]:
            print(" -", b)
    return 0 if result["clean"] else 1


if __name__ == "__main__":
    sys.exit(main())
