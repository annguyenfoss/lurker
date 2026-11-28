#!/usr/bin/env python3
"""Install an exact native candidate into its fresh fixed administrator prefix."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import platform
import stat
import subprocess


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def trusted(path):
    for item in [path, *path.parents, path.resolve(), *path.resolve().parents]:
        info = item.lstat()
        if info.st_uid or (not stat.S_ISLNK(info.st_mode) and info.st_mode & 0o022):
            raise RuntimeError("untrusted administrator path: " + str(item))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--result",type=Path,required=True)
    parser.add_argument("--source",required=True)
    parser.add_argument("--engine-sha256",required=True)
    parser.add_argument("--broker-sha256",required=True)
    args = parser.parse_args()
    if platform.system() != "DragonFly" or os.getuid() != 1300 or os.geteuid() != 1300:
        raise RuntimeError("native login UID1300 required")
    if any(name.startswith("LD_") for name in os.environ):
        raise RuntimeError("loader overrides refused")
    result = json.loads(args.result.read_text())
    expected = {"cryfs":args.engine_sha256,"broker":args.broker_sha256}
    if result["source"] != args.source or result["status"] != "compiled-native-cryfs-managed-candidate" or result["sha256"] != expected:
        raise RuntimeError("native build identity differs")
    for name, digest in expected.items():
        if sha(args.result.parent / name) != digest:
            raise RuntimeError("build artifact differs: " + name)
    prefix = Path(result["trusted_prefix"])
    if prefix != Path("/usr/local/libexec/lurker-dfly-pilot/cryfsmanaged05"):
        raise RuntimeError("unexpected embedded bootstrap prefix")
    trusted(prefix.parent)
    if prefix.exists():
        raise RuntimeError("fresh administrator prefix required; reconcile before reuse")
    dynamic = subprocess.check_output(["/usr/bin/readelf","-d",str(args.result.parent / "cryfs")],text=True,timeout=15)
    paths = []
    for line in dynamic.splitlines():
        if "RPATH" in line or "RUNPATH" in line:
            for directory in line.split("[",1)[1].split("]",1)[0].split(":"):
                if directory != "/usr/lib/gcc120":
                    raise RuntimeError("unexpected runtime search path: " + directory)
                trusted(Path(directory));paths.append(directory)
    libraries = []
    for name in expected:
        for line in subprocess.check_output(["/usr/bin/ldd",str(args.result.parent / name)],text=True,timeout=15).splitlines():
            if "=>" in line:
                path = Path(line.split("=>",1)[1].strip().split()[0])
                if not path.is_absolute():
                    raise RuntimeError("unresolved native dependency")
                trusted(path)
                digest = sha(path)
                if path.name == "libfuse.so.2" and digest != "3e792a8ccbc99e7722b79a98fd9076b8745cccb4d544ca496ba8d0a562a84eb5":
                    raise RuntimeError("qualified external FUSE2 cohort changed")
                libraries.append({"component":name,"path":str(path),"resolved":str(path.resolve()),"sha256":digest})
    def install(argv):
        subprocess.run(["sudo","-n",*map(str,argv)],check=True,timeout=30)
    install(["/bin/mkdir","-m","0755",prefix])
    for name in expected:
        install(["/usr/bin/install","-o","root","-g","wheel","-m","0555",args.result.parent / name,prefix / name])
        trusted(prefix / name)
        if sha(prefix / name) != expected[name]:
            raise RuntimeError("installed artifact differs")
    manifest = {"source":args.source,"sha256":expected,"build_result":str(args.result),
                "phase":"staged-native-managed-cryfs-pilot-only","installed_product":False,
                "libraries":libraries,"compiler_runtime_search_paths":paths,"inputs":result["inputs"],
                "reused_engine":result.get("reused_engine"),
                "components":{"cryfs":{"source":result.get("reused_engine",{}).get("source",args.source)},
                              "broker":{"source":args.source}},
                "scope":"private native candidate; no core/CLI/helper/desktop admission"}
    temporary = Path(os.environ["LURKER_TEST_JOB_DIR"]) / "cryfs-pilot-manifest.json"
    temporary.write_text(json.dumps(manifest,indent=2)+"\n")
    install(["/usr/bin/install","-o","root","-g","wheel","-m","0444",temporary,prefix / "manifest.json"])
    trusted(prefix / "manifest.json")
    print(json.dumps({"status":"staged-native-cryfs-candidate","prefix":str(prefix),"sha256":expected}))


if __name__ == "__main__":
    main()
