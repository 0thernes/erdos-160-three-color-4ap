"""Verify pinned public checkouts and permitted axioms; no fresh claim without actual checker exit."""
from pathlib import Path
import json, hashlib, subprocess, sys, re

def git(root,*args):
    return subprocess.check_output(["git","-C",str(root),*args])
def check(root,path,blob,sha):
    raw=(root/path).read_bytes()
    assert hashlib.sha256(raw).hexdigest()==sha,path
    assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==blob,path
    assert git(root,"cat-file","blob","HEAD:"+path)==raw,path
def main():
    cmd=sys.argv[1]
    if cmd=="axioms":
        path=Path(sys.argv[2]);target=sys.argv[3]
        text=path.read_text(encoding="utf8")
        m=re.findall(r"'([^']+)'\s+(?:depends on axioms:\s*\[([^\]]*)\]|(does not depend on any axioms))",text,re.S)
        hits=[x for x in m if x[0]==target]
        assert len(hits)==1,(target,hits)
        a=set(x.strip() for x in hits[0][1].split(",") if x.strip())
        assert a<={"propext","Quot.sound","Classical.choice"},a
        print("AXIOM PASS",target,sorted(a))
        return
    root=Path(sys.argv[2]).resolve()
    index=json.loads(Path(sys.argv[3]).read_text(encoding="utf8"))
    if cmd=="external":
        data=index["external"]
        assert git(root,"rev-parse","HEAD").decode().strip()==data["commit"]
        for r in data["rows"]:check(root,r["path"],r["git_blob"],r["sha256"])
        print("ARCHIVE SOURCE PASS",len(data["rows"]))
    elif cmd=="external-dependencies":
        # Recheck every source file, including the unchanged upstream lock manifest.
        data=index["external"]
        assert git(root,"rev-parse","HEAD").decode().strip()==data["commit"]
        for r in data["rows"]:check(root,r["path"],r["git_blob"],r["sha256"])
        project=root/"erdos160-upper"
        mf=json.loads((project/"lake-manifest.json").read_text(encoding="utf8"))
        for pkg in mf["packages"]:
            assert pkg["type"]=="git"
            repo=project/mf["packagesDir"]/pkg["name"]
            assert git(repo,"rev-parse","HEAD").decode().strip()==pkg["rev"],pkg["name"]
        print("DEPENDENCY PIN PASS",len(mf["packages"]))
    elif cmd=="own":
        data=index["own"]
        assert git(root,"rev-parse","HEAD").decode().strip()==data["commit"]
        check(root,data["path"],data["git_blob"],data["sha256"])
        for path,blob,sha in [
            ("lakefile.toml","4ac359821b81b87111734910a64303adb2eb28c4","d1d855047b9705c7451408e11828dd8c34416f6fcb1ac66294d3783eb6b7f8ac"),
            ("lean-toolchain","00f848359b1cdaf7c12cd6b7acc5b4364752e154","582a63f8f9c5128067b688778c1051cf1464c3ca9d57b9325025c051c29b774a"),
            ("lake-manifest.json","77b91a0bafc8020b829681c0a916ff5b9340fdd7","1b4f9d4500c99978a86d03fe5cb3c5a0e58e4326328401571c78db3427785475")
        ]:check(root,path,blob,sha)
        assert not json.loads((root/"lake-manifest.json").read_text(encoding="utf8"))["packages"]
        print("OWN SOURCE AND CONFIG PASS")
    else:raise ValueError(cmd)
if __name__=="__main__":main()
