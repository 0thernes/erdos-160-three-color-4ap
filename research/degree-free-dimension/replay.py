from pathlib import Path
import hashlib,json,subprocess,sys,tempfile,shutil
P=Path(__file__).resolve().parent;H=lambda x:hashlib.sha256(x.read_bytes()).hexdigest()
rows=json.loads((P/'source-provenance.json').read_text(encoding='utf8'));assert len(rows)==4
for row in rows:
 q=P/row['dir'];m=q/'MANIFEST.sha256';assert q.resolve().is_relative_to(P) and H(m)==row['manifest_sha256'];parsed={}
 for line in m.read_text(encoding='utf-8-sig').splitlines():
  a,f=line.split(maxsplit=1);assert f not in parsed and H(q/f)==a;parsed[f]=a
 assert parsed==row['members'] and set(parsed)=={f.name for f in q.iterdir() if f.is_file() and f!=m}
 if q.name=='independent-review':assert json.loads((q/'result.json').read_text(encoding='utf8'))
q=P/'root-arbitrary-d5'/'source';out=subprocess.check_output([sys.executable,'-B',str(q/'replay.py')],cwd=q,text=True,encoding='utf8');print(out,end='');assert out.splitlines()==(q/'REPLAY.txt').read_text(encoding='utf-8-sig').splitlines()
with tempfile.TemporaryDirectory() as d:
 T=Path(d);dest=T/'Dot-Erdos160-RootConstantArbitraryD5Cert-2026-12-26'/'sealed';shutil.copytree(q,dest);shutil.copyfile(dest/'MANIFEST.sha256',dest/'SHA256SUMS')
 src=P/'density-box-d45'/'source';q=T/'box';shutil.copytree(src,q);out=subprocess.check_output([sys.executable,'-B',str(q/'verify.py')],cwd=q,text=True,encoding='utf8');print(out,end='');assert out.splitlines()==(src/'RESULT.txt').read_text(encoding='utf-8-sig').splitlines()
for l in (P/'MANIFEST.sha256').read_text(encoding='utf8').splitlines():
 a,f=l.split('  ',1);assert H(P/f)==a
print('PASS two reviewed degree-free binary dimension packets; full paired-family scope only')
