"""Scoped v0.3 addendum. Replays run in disposable copies; no executable is shipped."""
from pathlib import Path
import json,hashlib,shutil,subprocess,sys,tempfile,os,csv
root=Path(__file__).resolve().parent
research=root/'research'
slugs=('reflection-syndrome','higher-polynomial-reflection','quotient-degree-barrier','triangle-shadow-degeneracy','projection-gate','atom-surgery')
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def js(p):return json.loads(p.read_text(encoding='utf8'))
def run(args,cwd):return subprocess.run(args,cwd=cwd,check=True,capture_output=True,text=True,encoding='utf8',timeout=180).stdout
def same(text,p):assert json.loads(text)==js(p),p
for slug in slugs:
 p=research/slug; m=dict((n,hv) for hv,n in (line.split('  ',1) for line in (p/'MANIFEST.sha256').read_text(encoding='utf8').splitlines())); assert all(h(p/n)==hv for n,hv in m.items()); assert set(m)=={f.relative_to(p).as_posix() for f in p.rglob('*') if f.is_file() and f.name!='MANIFEST.sha256'}
 print(slug,len(m))
with tempfile.TemporaryDirectory(prefix='160-addendum-') as tmp:
 q=Path(tmp)
 for slug in slugs:shutil.copytree(research/slug,q/slug)
 for slug in ('reflection-syndrome','higher-polynomial-reflection','quotient-degree-barrier'):
  p=q/slug;same(run([sys.executable,'-B','verify.py'],p),p/'result.json')
 p=q/'higher-polynomial-reflection';run([sys.executable,'-B','verify-independent.py'],p)
 p=q/'triangle-shadow-degeneracy';same(run([sys.executable,'-B','verify.py',str(q/'quotient-degree-barrier'/'degree-result.csv')],p),p/'result.json')
 p=q/'quotient-degree-barrier'; paired=research/'paired-edge-compression'
 for x in js(p/'input-normalization.json'):
  f=paired/x['name'];assert h(f)==x['public_lf_sha256'];b=f.read_bytes();assert x['original_sha256'] in (h(f),hashlib.sha256(b.replace(b'\n',b'\r\n')).hexdigest());shutil.copyfile(f,p/x['name'])
 def compile_rust(p,name):
  exe=p/(name+('.exe' if os.name=='nt' else ''));run(['rustc','--edition','2021','-O',str(p/(name+'.rs')),'-o',str(exe)],p);return str(exe)
 exe=compile_rust(p,'verify-degrees-obstruction'); rows=list(csv.DictReader((p/'degree-result.csv').read_text(encoding='utf8').splitlines()))
 for row in rows:
  out=run([exe,row['file']],p).strip();assert dict(zip(row.keys(),out.split(',')))==row,(out,row)
 p=q/'projection-gate';expected={kind:(p/f'witness-{kind}.txt').read_bytes() for kind in ('id','rep')};same(run([sys.executable,'-B','verify.py'],p),p/'result.json');assert all((p/f'witness-{kind}.txt').read_bytes()==v for kind,v in expected.items())
 exe=compile_rust(p,'projection')
 for kind,lines in [('id',13253),('rep',10308)]:
  out=run([exe,'source-color-129-2.txt',kind,'survivors-new.txt'],p);assert f'forbidden1={lines} ' in out;assert (p/'survivors-new.txt').read_bytes()==(p/f'survivors-{kind}.txt').read_bytes()
 p=q/'atom-surgery';same(run([sys.executable,'-B','verify-sequences.py'],p),p/'result.json');exe=compile_rust(p,'verify-full');names=('witness.txt','surgery-witness.txt','witness-257.txt','surgery-witness-257.txt');lines=[run([exe,n],p).strip() for n in names];assert lines==(p/'full-replay.txt').read_text(encoding='utf8').splitlines()
 print('PASS exact new reflection/degree/degeneracy/projection/atom surgery replays, no Lean launch')
