"""Prove the final gate rejects window-only, partial and mismatched evidence."""
import copy
import hashlib
import importlib.util
import json
from pathlib import Path

directory = Path(__file__).parent
spec = importlib.util.spec_from_file_location("frontend_gate", directory / "debian-frontend-gate.py")
gate = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gate)
base = Path("/var/tmp/lurker-native-fresh-20261127-debian-storage/host-finish-20261128")
receipt = json.loads((base / "desktop-storage-2/result.json").read_text())
sha = lambda p: hashlib.file_digest(open(p, "rb"), "sha256").hexdigest()
inputs_sha = sha(directory / "debian-frontend-inputs.json")
args = (receipt["product_commit"], receipt["products"], sha, inputs_sha)
gate.validate(receipt, *args)
rejected = []
bad = [("window-only", json.loads((base / "desktop-window/result.json").read_text()))]
for name in ("no-storage", "missing-ufs2", "wrong-helper", "incomplete-events", "wrong-source"):
    item = copy.deepcopy(receipt)
    if name == "no-storage":
        item["storage_operations"] = False
    elif name == "missing-ufs2":
        item["cases"].pop()
    elif name == "wrong-helper":
        item["products"]["lurker-helper"] = "0" * 64
    elif name == "incomplete-events":
        item["cases"][0]["events"].pop()
    else:
        item["product_commit"] = "0" * 40
    bad.append((name, item))
for name, item in bad:
    try:
        gate.validate(item, *args)
    except (AssertionError, KeyError):
        rejected.append(name)
    else:
        raise AssertionError("gate accepted " + name)
print(json.dumps({"status": "passed", "accepted_real_receipt": True, "rejected": rejected}))
