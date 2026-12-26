"""Exact standalone reverse-refinement checks. No solver discovery, no Lean."""
from pathlib import Path
import hashlib,json,sys,subprocess,shutil,tempfile,os
P=Path(__file__).resolve().parent
h=lambda b:hashlib.sha256(b).hexdigest()
source=json.loads((P/'source-provenance.json').read_text(encoding='utf8'))
for row,slug in zip(source,['source','independent-review']):
 q=P/slug;m=q/'MANIFEST.sha256'
 assert h(m.read_bytes())==row['manifest_sha256']
 for n,a in row['members'].items():assert h((q/n).read_bytes())==a,n
 assert set(row['members'])=={f.name for f in q.iterdir() if f.is_file() and f!=m}
with tempfile.TemporaryDirectory(prefix='160-reverse-') as temp:
 T=Path(temp);shutil.copytree(P/'source',T/'src');q=T/'src'
 def run(a):return subprocess.check_output([str(x) for x in a],cwd=q,text=True,encoding='utf8')
 def compare(a,n):assert a.splitlines()==(q/n).read_text(encoding='utf8').splitlines(),n
 exe=[]
 for n in ['replay','independent']:
  x=T/(n+('.exe' if os.name=='nt' else ''))
  subprocess.run(['rustc','-O',str(q/(n+'.rs')),'-o',str(x)],cwd=q,check=True,capture_output=True)
  exe.append(x)
 logs=[[],[]]
 for n in ['129','257']:
  f='refined-'+n+'.txt';old=(q/f).read_bytes()
  logs[0].append(run([exe[0],'final-'+n+'.txt','source-'+n+'.txt',f]))
  assert (q/f).read_bytes()==old,f
  logs[1].append(run([exe[1],'final-'+n+'.txt','source-'+n+'.txt',f]))
 compare(''.join(logs[0]),'replay-result.txt')
 compare(''.join(logs[1]),'independent-result.txt')
 compare(run([sys.executable,'-B','small-controls.py']),'small-result.txt')
print('PASS exact reverse-refinement source bytes, both full independent ordinary scans, exact emitted refinements and small controls; no optimum or new global bound')
