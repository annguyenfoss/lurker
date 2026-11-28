#!/usr/bin/env python3
"""Run the memory-only native ABI gate on owned root-filesystem work storage."""
import os
from pathlib import Path
import subprocess
import sys

output = Path.home()/".cache/lurker/host-finish-20261128-dragonflybsd"/("jfuse-abi-"+Path(os.environ["LURKER_TEST_JOB_DIR"]).name)
subprocess.run([sys.executable, str(Path(__file__).with_name("probe.py")),
                "--output", str(output), "--cc", "/usr/bin/cc",
                "--java-home", "/usr/local/openjdk25"], check=True, timeout=400)
