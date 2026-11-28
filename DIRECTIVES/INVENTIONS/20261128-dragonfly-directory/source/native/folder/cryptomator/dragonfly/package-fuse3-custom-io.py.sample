#!/usr/bin/env python3
"""Prepare, but do not install, the tested external native FUSE3 package."""
import hashlib
import json
import os
from pathlib import Path
import platform
import shutil
import subprocess
import tarfile

from importlib.util import spec_from_file_location, module_from_spec


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    if platform.system() != "DragonFly" or os.getuid() != 1300 or os.geteuid() != 1300:
        raise RuntimeError("native login UID1300 required")
    here = Path(__file__).resolve().parent
    spec = spec_from_file_location("frozen_candidate", here/"fuse3-candidate-controls.py")
    frozen = module_from_spec(spec)
    spec.loader.exec_module(frozen)
    controls = Path.home()/".cache/lurker/remote-test/native/09308c91068eaa8e5118/fuse3-candidate-controls-20261128T102838Z-9196a2b5-dragonflybsd/result.json"
    gate = json.loads(controls.read_text())
    if (gate["status"] != "passed-frozen-uninstalled-fuse3-candidate-controls"
            or gate["library_sha256"] != frozen.LIBRARY_SHA
            or sha(Path(gate["library"])) != frozen.LIBRARY_SHA):
        raise RuntimeError("frozen native candidate gate differs")
    work = Path(os.environ["LURKER_NATIVE_CACHE_DIR"])/("fuse3-package-"+Path(os.environ["LURKER_TEST_JOB_DIR"]).name)
    work.mkdir(mode=0o700)
    record = {"status":"incomplete", "source":os.environ["LURKER_TEST_SOURCE_COMMIT"],
              "controls":str(controls), "controls_sha256":sha(controls), "commands":[]}
    def run(argv):
        log = work/("command-%02d.log"%len(record["commands"]))
        with log.open("wb") as output:
            process = subprocess.run(list(map(str,argv)),stdout=output,stderr=subprocess.STDOUT,timeout=60)
        record["commands"].append({"argv":list(map(str,argv)),"exit":process.returncode,"log":str(log),"sha256":sha(log)})
        if process.returncode:
            raise RuntimeError("native package preparation failed: "+str(log))
        return log.read_text()
    try:
        installed = json.loads(run(["/usr/local/sbin/pkg","info","--raw","--raw-format","json","fusefs-libs3"]))
        if len(installed)!=1 or installed[0]["version"]!="3.18.3":
            raise RuntimeError("installed external prerequisite changed")
        original = installed[0]
        record["original_metadata"] = original
        rollback = work/"rollback"; rollback.mkdir()
        # The installed pkg has no builtin zstd compressor. Its documented xz
        # format is available and can also be independently inspected here.
        run(["/usr/local/sbin/pkg","create","-f","txz","-o",rollback,"fusefs-libs3"])
        record["rollback_packages"] = {str(p):sha(p) for p in rollback.iterdir() if p.is_file()}
        if len(record["rollback_packages"])!=1:
            raise RuntimeError("one intact rollback package required")
        stage = work/"stage"; stage.mkdir()
        paths = (frozen.BUILD/"official-port/pkg-plist").read_text().replace("%%VERSION%%","3.18.3").splitlines()
        if len(paths)!=11 or any(p.startswith("@") or ".." in Path(p).parts or Path(p).is_absolute() for p in paths):
            raise RuntimeError("official payload list differs")
        for relative in paths:
            source = frozen.BUILD/"stage/usr/local"/relative
            if relative=="libdata/pkgconfig/fuse3.pc":
                source = frozen.BUILD/"stage/usr/local/lib/pkgconfig/fuse3.pc"
            target = stage/"usr/local"/relative
            target.parent.mkdir(parents=True,exist_ok=True)
            if source.is_symlink():
                link = os.readlink(source)
                if link not in ["libfuse3.so.4","libfuse3.so.3.18.3"]:
                    raise RuntimeError("unexpected library symlink")
                target.symlink_to(link)
            else:
                shutil.copyfile(source,target)
                target.chmod(0o755 if relative.startswith("lib/libfuse3") else 0o644)
        if sha(stage/"usr/local/lib/libfuse3.so.4")!=frozen.LIBRARY_SHA:
            raise RuntimeError("packaged library differs")
        licenses = stage/"usr/local/share/licenses/fusefs-libs3-3.18.3_1"
        licenses.mkdir(parents=True)
        for name in ["LICENSE","GPL2.txt","LGPL2.txt"]:
            shutil.copyfile(frozen.BUILD/"fuse-3.18.3"/name,licenses/name)
            (licenses/name).chmod(0o644)
        manifest = {k:original[k] for k in ["name","origin","comment","www","abi","arch","prefix","desc","categories","shlibs_required","shlibs_provided"]}
        manifest.update(version="3.18.3_1",maintainer="local DragonFly host qualification",
                        licenselogic="and",licenses=["GPLv2","LGPL21"],
                        annotations={"local_build":"upstream 3.18.3; enable-custom-io=true; no source patches",
                                     "upstream_sha256":"bcd19582c5e30f7fe45dd86a5540e998590aa01903afc7ebcbeea6c8ac5421ee"})
        files = {}
        for path in sorted(stage.rglob("*")):
            if path.is_file():
                files["/"+str(path.relative_to(stage))] = {"uname":"root","gname":"wheel","perm": "0755" if path.name.startswith("libfuse3.so") else "0644"}
        manifest["files"] = files
        metadata = work/"manifest.json"; metadata.write_text(json.dumps(manifest,indent=2)+"\n")
        output = work/"packages"; output.mkdir()
        run(["/usr/local/sbin/pkg","create","-f","txz","-M",metadata,"-r",stage,"-o",output])
        packages = list(output.glob("*.pkg"))
        if len(packages)!=1:
            raise RuntimeError("one external candidate package required")
        package = packages[0]
        with tarfile.open(package,"r:*") as archive:
            actual = json.load(archive.extractfile("+MANIFEST"))
            if actual.get("scripts") or set(actual["files"])!=set(files):
                raise RuntimeError("package scripts or payload differs")
            for name in archive.getnames():
                if name.startswith("+") and name not in ["+MANIFEST","+COMPACT_MANIFEST"]:
                    raise RuntimeError("unexpected package metadata/script")
        record.update(package=str(package),package_sha256=sha(package),manifest=actual,
                      payload={k:sha(stage/k.lstrip("/")) for k in files})
        record["status"] = "prepared-external-fuse3-custom-io-package-not-installed"
    finally:
        (work/"result.json").write_text(json.dumps(record,indent=2)+"\n")
        print(json.dumps({"status":record["status"],"result":str(work/"result.json")}))


if __name__=="__main__":
    main()
