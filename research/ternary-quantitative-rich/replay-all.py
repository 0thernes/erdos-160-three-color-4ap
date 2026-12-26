from pathlib import Path
import hashlib,json,subprocess,sys,tempfile,shutil
P=Path(__file__).resolve().parent;R=P.parent.parent;H=lambda b:hashlib.sha256(b).hexdigest();z=json.loads((P/'source-pins.json').read_bytes());pri=z['primary'];deps=z['already_public_dependencies']
def verify(src,mf,hash):
    manifest=src/mf;assert H(manifest.read_bytes())==hash;files=set()
    for line in manifest.read_text(encoding='utf-8-sig').splitlines():
        h,n=line.split(maxsplit=1);q=src/n;assert n not in files and q.resolve().is_relative_to(src.resolve()) and H(q.read_bytes())==h;files.add(n)
    return files
with tempfile.TemporaryDirectory() as td:
    T=Path(td)
    for d,(rel,m,h) in deps.items():
        src=R/rel;files=verify(src,m,h);dst=T/d;dst.mkdir(parents=True)
        for n in files:
            f=dst/n;f.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(src/n,f)
        shutil.copyfile(src/m,dst/'SHA256SUMS')
    for n,row in pri.items():
        src=P/n;files=verify(src,'SHA256SUMS',row['manifest']);assert len(files)==row['members'] and files=={q.relative_to(src).as_posix() for q in src.rglob('*') if q.is_file() and q.name!='SHA256SUMS'};shutil.copytree(src,T/n)
    for n,row in pri.items():
        d=T/n;print(n,flush=True);result=json.loads(subprocess.check_output([sys.executable,'-B',str(d/row['replay'])],cwd=d));assert result==json.loads((P/n/row['result']).read_bytes());print('PASS exact JSON replay',flush=True)
print('PASS all three primary and independent second-review packets; previous exact dependencies verified without duplicating archive or mutating source.')
