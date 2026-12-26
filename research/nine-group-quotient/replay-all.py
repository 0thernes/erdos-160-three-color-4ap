from pathlib import Path
import hashlib,sys,subprocess,json,tempfile
ROOT=Path(__file__).resolve().parent
PINS={
 'Dot-Erdos160-D11NineGroupQuotientObstruction-2026-12-26':'89c264e2ff89eab3c2ad362a6dc285f6e750035edba583f01d920c3d1cb9016a',
 'Dot-Erdos160-D11NineGroupQuotientObstruction-SecondReview-2026-12-26':'aeee6438cd02ff569ba3492ec94f1f4e115b258192b6e51ce47b6482d67636cc',
 'Dot-Erdos160-DirectTwoBitEleven-2026-12-26':'357620f80ef9eb7020a666ef7c9ce5b7974a6be2aadb300cf1672ad1aeadad17'}
def verify():
 n=0
 for d,expected in PINS.items():
  p=ROOT/d; m=(p/'SHA256SUMS').read_bytes();assert hashlib.sha256(m).hexdigest()==expected; names=set()
  for line in m.decode().splitlines():
   h,f=line.split('  ',1);path=p/f;assert path.resolve().is_relative_to(p.resolve()) and f not in names and path.is_file();assert hashlib.sha256(path.read_bytes()).hexdigest()==h;names.add(f);n+=1
  assert {x.relative_to(p).as_posix() for x in p.rglob('*') if x.is_file()}==names|{'SHA256SUMS'}
 return n
assert sys.version_info>=(3,10);print('Exact original members:',verify(),flush=True)
primary=ROOT/list(PINS)[0];review=ROOT/list(PINS)[1]
subprocess.run([sys.executable,str(primary/'replay.py')],cwd=primary,check=True)
r=subprocess.check_output([sys.executable,str(review/'review.py')],cwd=review,text=True);print(r,end='');assert json.loads(r)==json.loads((review/'review.json').read_text())
with tempfile.TemporaryDirectory() as td:
 exe=Path(td)/'census.exe';subprocess.run(['rustc','-O',str(review/'independent-census.rs'),'-o',str(exe)],check=True)
 r=subprocess.check_output([str(exe),str(primary/'rows.csv'),str(primary/'witnesses.csv')],text=True);print(r,end='');assert r.splitlines()==(review/'census.txt').read_text().splitlines()
print('PASS fixed-table nine-group quotient scope, original bytes still exact:',verify())
