#!/usr/bin/env python3
"""Build actual native platform/provider modules; no product admission or mount."""
import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import platform
import shutil
import subprocess
import sys
import time


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def module(name,path):
    spec=importlib.util.spec_from_file_location(name,path)
    loaded=importlib.util.module_from_spec(spec);spec.loader.exec_module(loaded);return loaded


def main(arguments=None):
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--work",type=Path)
    parser.add_argument("--cache",type=Path,default=Path.home()/".cache/lurker/cryptomator-distfiles")
    parser.add_argument("--java-home",type=Path,default=Path("/usr/local/openjdk25"))
    parser.add_argument("--maven",default="mvn")
    parser.add_argument("--kernel-headers",type=Path,default=Path(os.environ.get("LURKER_DRAGONFLY_KERNEL_HEADERS","/usr/src/sys")))
    args=parser.parse_args(arguments)
    if platform.system()!="DragonFly" or not os.getuid() or os.geteuid()!=os.getuid():
        raise RuntimeError("native unprivileged login user required")
    here=Path(__file__).resolve().parent;source=here.parent;root=here.parents[3]
    helpers=module("reviewed_source_helpers",root/"scripts/build-freebsd-cryptomator.py")
    shared=module("reviewed_runtime_builder",root/"scripts/build-cryptomator.py")
    sys.path.insert(0,str(here));import prepare,generate
    work=args.work or Path.home()/".cache/lurker/host-finish-20261128-dragonflybsd"/("cryptomator-platform-"+Path(os.environ["LURKER_TEST_JOB_DIR"]).name)
    work=work.absolute()
    source_commit=os.environ.get("LURKER_TEST_SOURCE_COMMIT") or subprocess.check_output(["git","-C",str(root),"rev-parse","HEAD"],text=True).strip()
    work.mkdir(mode=0o700)
    java=args.java_home.resolve(strict=True)
    maven=shutil.which(args.maven)
    if not maven:raise RuntimeError("Maven build prerequisite missing")
    env=os.environ.copy();env.update(JAVA_HOME=str(java),PATH=str(java/"bin")+os.pathsep+env.get("PATH",""),MAVEN_OPTS="-Xmx768m",PYTHONDONTWRITEBYTECODE="1",LURKER_BUILD_SOURCE_COMMIT=source_commit)
    for name in ["JAVA_TOOL_OPTIONS","JDK_JAVA_OPTIONS","_JAVA_OPTIONS","CLASSPATH","LD_LIBRARY_PATH","LD_PRELOAD"]:env.pop(name,None)
    record={"status":"incomplete","source":source_commit,"commands":[],"started_epoch":time.time(),
            "scope":"native actual provider/platform candidate; no mount/install/product admission"}
    def save():
        (work/"result.json").write_text(json.dumps(record,indent=2)+"\n")
    def run(label,argv,timeout=180):
        if shutil.disk_usage(work).free<2*1024**3:raise RuntimeError("native work storage below2GiB")
        log=work/(label+".log")
        row={"label":label,"argv":list(map(str,argv)),"log":str(log)};record["commands"].append(row);save()
        with log.open("wb") as stream:
            p=subprocess.run(row["argv"],env=env,cwd=work,stdout=stream,stderr=subprocess.STDOUT,timeout=timeout)
        row.update(exit=p.returncode,sha256=sha(log));save()
        if p.returncode:raise RuntimeError("native platform stage failed: "+label)
        return log.read_text()
    def compile_module(label,units,path,destination):
        classes=work/(label+"-classes");classes.mkdir()
        listing=work/(label+"-sources.txt")
        listing.write_text(''.join('"'+str(p)+'"\n' for p in sorted(units.rglob("*.java"))))
        run(label+"-javac",[java/"bin/javac","--release","25","--module-path",os.pathsep.join(map(str,path)),"-d",classes,"@"+str(listing)])
        run(label+"-jar",[java/"bin/jar","--create","--date=2026-11-28T00:00:00Z","--file",destination,"-C",classes,"."])
    try:
        abi=work/"abi"
        run("native-abi-controls",[sys.executable,here/"probe.py","--output",abi,"--cc","/usr/bin/cc","--java-home",java],timeout=420)
        previous=json.loads((abi/"probe-result.json").read_text())
        actual=json.loads((abi/"abi-profile.json").read_text())
        reference=json.loads((here/"qualified-abi.json").read_text())
        signature=lambda profile:{key:value for key,value in profile.items() if key not in ["uid","euid"]}
        if previous["status"]!="passed-native-header-and-ffm" or signature(actual)!=signature(reference):
            raise RuntimeError("native ABI differs from the qualified structure/constant cohort")
        record["abi_gate"]={"receipt":str(abi/"probe-result.json"),"sha256":sha(abi/"probe-result.json"),"controls":previous["memory_tests"]}
        # Rebuild and exercise the bridge from this frozen source. Identity or
        # authority changes must not consume a historical bridge control gate.
        bridge=work/"bridge"
        run("native-bridge-controls",[sys.executable,here/"managed-controls.py","--output",bridge,"--kernel-headers",args.kernel_headers],timeout=300)
        gate=json.loads((bridge/"result.json").read_text())
        if (gate["status"]!="passed-native-managed-fuse3-transport-and-authority-controls"
                or gate["source"]!=source_commit
                or sha(bridge/"libdflyfuse.so")!=gate["bridge_sha256"]
                or any(sha(here/name)!=digest for name,digest in gate["inputs"].items())):
            raise RuntimeError("native bridge gate differs")
        record["bridge_gate"]={"receipt":str(bridge/"result.json"),"sha256":sha(bridge/"result.json"),"source":gate["source"],"binary_sha256":gate["bridge_sha256"]}
        record["source_files"]={str(p.relative_to(root)):sha(p) for p in source.rglob("*") if p.is_file() and "__pycache__" not in p.parts and "target" not in p.parts}
        record["source_files"].update({name:sha(root/name) for name in ["scripts/build-cryptomator.py","scripts/build-freebsd-cryptomator.py"]})
        configuration=json.loads((source/"freebsd/sources.json").read_text())
        cache=args.cache.absolute();cache.mkdir(mode=0o700,parents=True,exist_ok=True)
        inputs={name:helpers.verified_download(item,cache,False) for name,item in configuration["archives"].items()}
        project=work/"helper-source";shutil.copytree(source,project,ignore=shutil.ignore_patterns("target","__pycache__"))
        shutil.copyfile(here/"DragonFlyPilotMain.java",project/"src/main/java/org/lurker/cryptomator/DragonFlyPilotMain.java")
        run("original-helper-and-pilot",[maven,"-B","-q","-f",project/"pom.xml","-DskipTests","package"],timeout=600)
        modules=project/"target/mods";shared.verify_dependencies(modules)
        record["locked_runtime_jars"]={p.name:sha(p) for p in modules.glob("*.jar")}
        image=work/"image";image.mkdir();shutil.copytree(modules,image/"mods")
        shutil.copyfile(project/"target/lurker-cryptomator-1.0.0.jar",image/"mods/lurker-cryptomator-1.0.0.jar")
        originals=image/"source/base-jars";originals.mkdir(parents=True)
        for name in ["jfuse-api-0.7.3.jar","fuse-nio-adapter-5.1.0.jar"]:shutil.move(image/"mods"/name,originals/name)
        derived=image/"source/derived"
        api,platform_source,provider=[derived/n for n in ["jfuse-api","jfuse-dragonfly-amd64","fuse-nio-adapter"]]
        prepare.prepare_api(inputs["jfuse-api"],api)
        prepare.prepare_platform(inputs["jfuse-linux-amd64"],platform_source,here)
        profile=json.loads((abi/"abi-profile.json").read_text());generate.write_bindings(profile,platform_source);generate.write_functions(platform_source)
        prepare.prepare_provider(inputs["fuse-nio-adapter"],provider,here)
        path=[image/"mods",inputs["annotations"]]
        compile_module("jfuse-api",api,path,image/"mods/jfuse-api-0.7.3.jar")
        compile_module("jfuse-dragonfly",platform_source,path,image/"mods/jfuse-dragonfly-amd64-0.7.3.jar")
        compile_module("fuse-nio-dragonfly",provider,path,image/"mods/fuse-nio-adapter-5.1.0.jar")
        shutil.copyfile(bridge/"libdflyfuse.so",image/"libdflyfuse.so")
        run("private-native-runtime",[java/"bin/jlink",*shared.runtime_link_options(java),"--add-modules","java.base,java.compiler,java.naming,java.xml,jdk.unsupported,jdk.net",
            "--no-header-files","--no-man-pages","--strip-debug","--compress","zip-6","--output",image/"runtime"],timeout=300)
        tests=work/"provider-test-classes";tests.mkdir()
        run("compile-registration-control",[java/"bin/javac","--release","25","--module-path",image/"mods","--add-modules","ALL-MODULE-PATH",
            "--add-exports","org.cryptomator.frontend.fuse/org.cryptomator.frontend.fuse=ALL-UNNAMED","-d",tests,here/"ProviderProbe.java"])
        text=run("native-registration-control",[image/"runtime/bin/java","--enable-native-access=org.cryptomator.jfuse.dragonfly.amd64","--module-path",image/"mods","--add-modules","ALL-MODULE-PATH",
            "--add-exports","org.cryptomator.frontend.fuse/org.cryptomator.frontend.fuse=ALL-UNNAMED","-cp",tests,"org.lurker.dragonflyjfuse.tests.ProviderProbe",work])
        record["provider_control"]=json.loads(text)
        sync_tests=work/"directory-sync-test-classes";sync_tests.mkdir()
        sync_options=["--module-path",os.pathsep.join(map(str,[image/"mods",inputs["annotations"]])),
            "--add-modules","org.cryptomator.cryptolib",
            "--add-reads","org.cryptomator.frontend.fuse=org.cryptomator.cryptolib"]
        run("compile-directory-sync-control",[java/"bin/javac","--release","25",*sync_options,
            "--patch-module","org.cryptomator.frontend.fuse="+str(here),"-d",sync_tests,here/"DirectorySyncControl.java"])
        text=run("native-directory-sync-control",[image/"runtime/bin/java",*sync_options,
            "--enable-native-access=org.cryptomator.cryptofs,org.cryptomator.jfuse.dragonfly.amd64",
            "--patch-module","org.cryptomator.frontend.fuse="+str(sync_tests),
            "-m","org.cryptomator.frontend.fuse/org.cryptomator.frontend.fuse.mount.DirectorySyncControl",work])
        record["directory_sync_control"]=json.loads(text)
        run("native-pilot-version",[image/"runtime/bin/java","--module-path",image/"mods","-m","org.lurker.cryptomator/org.lurker.cryptomator.DragonFlyPilotMain","--version"])
        shutil.copytree(here,image/"source/dragonfly-port",ignore=shutil.ignore_patterns("__pycache__"))
        helpers.preserve_build_sources(root,record["source_files"],image/"source/build-inputs")
        upstream=image/"source/upstream";upstream.mkdir()
        for archive in inputs.values():shutil.copyfile(archive,upstream/archive.name)
        shutil.copyfile(abi/"abi-profile.json",image/"source/abi-profile.json")
        licenses=image/"licenses";licenses.mkdir()
        for name in ["GPL-3.0.txt","LGPL-3.0.txt"]:shutil.copyfile(source/"freebsd"/name,licenses/name)
        shutil.copyfile(source/"LICENSE.txt",licenses/"LURKER-CRYPTOMATOR-AGPL-3.0.txt")
        record["image"]=str(image)
        record["image_files"]={str(p.relative_to(image)):sha(p) for p in image.rglob("*") if p.is_file()}
        record["status"]="built-native-dragonfly-cryptomator-platform-no-mount"
    finally:
        record["finished_epoch"]=time.time();save()
        print(json.dumps({"status":record["status"],"result":str(work/"result.json")}))
    return work


if __name__=="__main__":
    main()
