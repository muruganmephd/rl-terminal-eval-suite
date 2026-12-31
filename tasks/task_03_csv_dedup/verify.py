import csv, os


def verify(ws):
    out = os.path.join(ws, "clean_transactions.csv")
    if not os.path.exists(out):
        return 0.0, "clean_transactions.csv missing"
    with open(out, "r", newline="") as f:
        rows = list(csv.reader(f))
    expected = [
        ["tx_id", "user", "amount"],
        ["tx_101", "alice", "50.0"],
        ["tx_104", "dana", "120.0"],
    ]
    if rows == expected:
        return 1.0, "PASS: Cleaned CSV matches ground truth."
    return 0.0, f"FAIL: Got {rows}"
