from pathlib import Path
import hashlib,sys,subprocess,json
ROOT=Path(__file__).resolve().parent
PINS={
 'Dot-Erdos160-NonlinearTernaryHalfGate-2026-12-26':'2a9d9728c002bf6437bfde5177c7a363053bd278134c7702cb473fb2da9b8158',
 'Dot-Erdos160-NonlinearTernaryHalfGate-SecondReview-2026-12-26':'12e5e9f848cecea37a939e13a1d1d7513876db080780bbedcc9402b7a34311ff',
 'Dot-Erdos160-TernaryAdditiveSignWall-2026-12-26':'ec279389778c39864cd3b0f6c9180d9a648158822e410ab7ae7b1943abe6dfa9',
 'Dot-Erdos160-RootConstantArbitraryD5Cert-2026-12-26/sealed':'66ad0e8df97773d614b94dcc06707e524e97562995cc2cdc3390b1e0d3b95912',
 'Dot-Erdos160-RootConstantArbitraryD5Cert-IndependentReview-2026-12-26':'6adf8d1974a776db4989ffd1bfac5c1b9a4b432392af852335410671e330ba4e'}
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
for p,script,result in [(primary,'verify.py','RESULT.json'),(review,'review.py','review.json')]:
 r=subprocess.check_output([sys.executable,str(p/script)],cwd=p,text=True);print(r,end='');assert json.loads(r)==json.loads((p/result).read_text())
print('PASS nonlinear ternary affine-half D5 scope, original bytes still exact:',verify())
