"""Acceptance gate shared by the final audit and its receipt regression checks."""
import json

PHASES = ["prepared_by_helper", "mounted", "payload_written", "closed", "mounted", "payload_appended",
          "closed", "mounted", "payload_verified", "closed", "fixture_removed"]


def validate(receipt, product_commit, products, sha, inputs_sha256):
    assert receipt["status"] == "passed" and receipt["storage_operations"] is True
    assert receipt["product_commit"] == product_commit and receipt["products"] == products
    assert receipt["uid"] == receipt["euid"] == 1300
    assert receipt["production_inputs_verified"] == 140 and receipt["inputs_sha256"] == inputs_sha256
    assert receipt["fixture_root_removed"] and receipt["normal_closes"] == 6
    assert receipt["driver_sha256"] == "0526e98913c851c8c8781f174f295e57dcdae082c8c1889dbd6c22337e6ec65c"
    assert sha(receipt["test_binary"]) == receipt["test_binary_sha256"]
    assert sha(receipt["build_log"]) == receipt["build_log_sha256"]
    default = receipt["default_create"]
    assert default["exit_code"] == 0 and sha(default["log"]) == default["log_sha256"]
    with open(default["log"]) as stream:
        assert "1 passed; 0 failed" in stream.read()
    assert len(receipt["cases"]) == 2 and {x["filesystem"] for x in receipt["cases"]} == {"ntfs", "ufs2"}
    for case in receipt["cases"]:
        assert case["status"] == "passed" and case["exit_code"] == 0
        assert case["backend"] == "luks" and case["source_kind"] == "file"
        assert sha(case["log"]) == case["log_sha256"]
        with open(case["log"]) as stream:
            text = stream.read()
        assert "1 passed; 0 failed" in text
        events = [json.loads(line.split("DESKTOP_STORAGE_EVENT ", 1)[1]) for line in text.splitlines()
                  if line.startswith("DESKTOP_STORAGE_EVENT ")]
        assert events == case["events"] and [e["phase"] for e in events] == PHASES
        assert all(e["uid"] == 1300 and e["filesystem"] == case["filesystem"] for e in events)
        types = {"ntfs", "ntfs3"} if case["filesystem"] == "ntfs" else {"fuse.ufs"}
        assert all(e["fstype"] in types for e in events if e["phase"] == "mounted")
