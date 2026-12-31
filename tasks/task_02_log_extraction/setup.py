import os, sys

ws = sys.argv[1]
logs = "\n".join([
    "192.168.1.10 - GET /api/v1/items 200",
    "10.0.0.42 - POST /api/v1/pay 500",
    "172.16.0.5 - GET /health 200",
    "10.0.0.42 - POST /api/v1/pay 500",
    "192.168.1.99 - DELETE /api/v1/user 500",
    "192.168.1.10 - GET /api/v1/items 404",
])
with open(os.path.join(ws, "server.log"), "w") as f:
    f.write(logs + "\n")
