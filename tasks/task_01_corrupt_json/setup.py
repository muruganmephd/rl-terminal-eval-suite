import os, sys

ws = sys.argv[1]
broken = '{\n  "service": "worker-node",\n  "env": "staging",\n  "timeout": 30,\n  "endpoints": ["10.0.0.1", "10.0.0.2",]\n'
with open(os.path.join(ws, "config.json"), "w") as f:
    f.write(broken)
