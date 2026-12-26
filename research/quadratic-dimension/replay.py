from pathlib import Path
import hashlib,json,subprocess,sys,tempfile,shutil
P=Path(__file__).resolve().parent
H=lambda x:hashlib.sha256(x.read_bytes()).hexdigest()
rows=json.loads((P/'source-provenance.json').read_text(encoding='utf8'));assert len(rows)==12
for row in rows:
 q=P/row['dir'];m=q/'MANIFEST.sha256';assert q.resolve().is_relative_to(P) and H(m)==row['manifest_sha256'];parsed={}
 for line in m.read_text(encoding='utf-8-sig').splitlines():
  a,f=line.split(maxsplit=1);assert f not in parsed and H(q/f)==a;parsed[f]=a
 assert parsed==row['members'] and set(parsed)=={f.name for f in q.iterdir() if f.is_file() and f!=m}
 if q.name=='independent-review':assert json.loads((q/'result.json').read_text(encoding='utf8'))
def replay(q,f,expected):
 out=subprocess.check_output([sys.executable,'-B',str(q/f)],cwd=q,text=True,encoding='utf8')
 print(out,end='')
 assert out.splitlines()==expected.splitlines()
q=P/'gauge-screen'/'source';replay(q,'verify.py',(q/'RESULT.txt').read_text(encoding='utf-8-sig'))
for short in ('root-d6','root-d5-cap4'):
 q=P/short/'source';replay(q,'replay.py',(q/'REPLAY.txt').read_text(encoding='utf-8-sig'))
with tempfile.TemporaryDirectory() as d:
 T=Path(d)
 for sl,old in [('root-d6','Dot-Erdos160-RootConstantQuadraticCert-2026-12-26'),('root-d5-cap4','Dot-Erdos160-RootConstantQuadraticD5Cert-2026-12-26')]:
  q=T/old/'sealed';shutil.copytree(P/sl/'source',q);shutil.copyfile(q/'MANIFEST.sha256',q/'SHA256SUMS')
 for sl in ('dimension79','dimension70','dimension63'):
  src=P/sl/'source';q=T/sl;shutil.copytree(src,q)
  replay(q,'verify.py',(src/'RESULT.txt').read_text(encoding='utf-8-sig'))
for l in (P/'MANIFEST.sha256').read_text(encoding='utf8').splitlines():
 a,f=l.split('  ',1);assert H(P/f)==a
print('PASS six reviewed binary sign-quadratic exact dimension packets; scoped full paired-family only')
