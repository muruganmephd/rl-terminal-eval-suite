import json, os


def verify(ws):
    path = os.path.join(ws, "config.json")
    if not os.path.exists(path):
        return 0.0, "config.json missing"
    try:
        with open(path, "r") as f:
            data = json.load(f)
    except Exception as e:
        return 0.0, f"Invalid JSON: {e}"
    if data.get("max_retries") == 3 and data.get("env") == "production" and data.get("service") == "worker-node":
        return 1.0, "PASS: Schema and syntax verified."
    return 0.0, f"FAIL: Incorrect field values {data}"
