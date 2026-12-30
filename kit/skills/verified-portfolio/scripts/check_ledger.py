#!/usr/bin/env python3
"""Offline checker for a verified-agent-portfolio ledger (CSV or JSON).

Stdlib only, no network. Exit 0 = pass, 1 = breaks (listed with rows).
Verifies required fields, native-unit sum, composition line, single-row
dominance, repeat_payee consistency, explicit unknowns, tx shape, and
optionally that the headline total appears in a README.
"""
import argparse, csv, json, re, statistics, sys

FIELDS = ["date_utc","what","amount_usdc","amount_native","tx","payee",
          "block","log_index","identity_or_non_purchase","token_payer",
          "tx_sender_or_facilitator","venue","counterparty_type",
          "repeat_payee","order_type","checking_note"]
TX = re.compile(r"^0x[0-9a-fA-F]{64}$")
ADDR = re.compile(r"^0x[0-9a-fA-F]{40}$")

def load(path):
    if path.endswith(".json"):
        data = json.load(open(path))
        return data["rows"] if isinstance(data, dict) else data
    return list(csv.DictReader(open(path)))

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ledger")
    ap.add_argument("--readme")
    ap.add_argument("--no-dominance-warning", action="store_true")
    a = ap.parse_args()
    rows, breaks, warns = load(a.ledger), [], []
    if not rows:
        print("BREAK: ledger has no rows"); return 1
    seen_payees, total, non_identity, amounts = set(), 0, 0, []
    for i, r in enumerate(rows, 1):
        for f in FIELDS:
            if f not in r or str(r[f]).strip() == "":
                breaks.append(f"row {i}: field {f} missing/blank (write unknown explicitly)")
        try:
            native = int(r["amount_native"])
        except Exception:
            breaks.append(f"row {i}: amount_native not an integer: {r.get('amount_native')!r}"); continue
        total += native; amounts.append(native)
        kind = str(r["identity_or_non_purchase"]).strip().lower()
        if kind == "purchase":
            non_identity += native
        elif kind not in ("identity", "identity_check", "non_purchase"):
            breaks.append(f"row {i}: identity_or_non_purchase={kind!r}, expected purchase|identity_check|non_purchase")
        if not TX.match(str(r["tx"]).strip()):
            breaks.append(f"row {i}: tx is not a full 32-byte hash")
        if not ADDR.match(str(r["payee"]).strip()):
            breaks.append(f"row {i}: payee is not an address")
        rep = str(r["repeat_payee"]).strip().lower() == "true"
        if rep != (r["payee"] in seen_payees):
            breaks.append(f"row {i}: repeat_payee={rep} but payee seen before={r['payee'] in seen_payees}")
        seen_payees.add(r["payee"])
    median = statistics.median(amounts)
    print(f"rows={len(rows)} total_native={total} non_identity_native={non_identity} median_native={median}")
    print(f"composition: ${total/1e6:.5f} total; ${non_identity/1e6:.5f} excluding identity/non-purchase; median ${median/1e6:.5f}")
    biggest = max(amounts)
    if total and biggest / total > 0.5 and not a.no_dominance_warning:
        warns.append(f"single row is {biggest/total:.2%} of total - composition line must travel with the headline")
    if a.readme:
        text = open(a.readme).read()
        if f"{total/1e6:.5f}".rstrip("0") not in text and f"{total:,}" not in text:
            breaks.append("README does not contain the ledger total (headline drift)")
    for wmsg in warns: print("WARN:", wmsg)
    for b in breaks: print("BREAK:", b)
    print("PASS" if not breaks else f"FAIL: {len(breaks)} break(s)")
    return 0 if not breaks else 1

if __name__ == "__main__":
    sys.exit(main())
