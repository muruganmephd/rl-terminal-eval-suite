import os, sys

ws = sys.argv[1]
rows = [
    "tx_id,user,amount",
    "tx_101,alice,50.0",
    "tx_102,bob,-12.5",
    "tx_101,alice,50.0",
    "tx_103,charlie,",
    "tx_104,dana,120.0",
]
with open(os.path.join(ws, "transactions.csv"), "w") as f:
    f.write("\n".join(rows) + "\n")
