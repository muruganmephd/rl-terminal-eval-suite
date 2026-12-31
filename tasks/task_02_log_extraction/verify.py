import os


def verify(ws):
    out = os.path.join(ws, "failed_ips.txt")
    if not os.path.exists(out):
        return 0.0, "failed_ips.txt not created"
    with open(out, "r") as f:
        lines = [line.strip() for line in f if line.strip()]
    expected = ["10.0.0.42", "192.168.1.99"]
    if lines == expected:
        return 1.0, "PASS: Exact IP list matched."
    return 0.0, f"FAIL: Expected {expected}, got {lines}"
