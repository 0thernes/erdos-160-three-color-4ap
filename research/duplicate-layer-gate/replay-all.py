from pathlib import Path
import hashlib,sys,subprocess,json
ROOT=Path(__file__).resolve().parent
PINS={
 'Dot-Erdos160-HalfGateDuplicateLayerTriangle-2026-12-26':'0fc1df7356147814c0786e4c0fee787afc84d775e7bcd8056d6c2c4f1c79eb04',
 'Dot-Erdos160-HalfGateDuplicateLayerTriangle-IndependentReview-2026-12-26':'191bea89f8b9a26b3c21c0c7430b818c2229c8808717163d1f21ef2912c00b7d',
 'Dot-Erdos160-NonlinearTernaryHalfGate-2026-12-26':'2a9d9728c002bf6437bfde5177c7a363053bd278134c7702cb473fb2da9b8158'}
def verify():
 n=0
 for d,expected in PINS.items():
  p=ROOT/d;m=(p/'SHA256SUMS').read_bytes();assert hashlib.sha256(m).hexdigest()==expected;ns=set()
  for line in m.decode().splitlines():
   h,f=line.split('  ',1);x=p/f;assert x.resolve().is_relative_to(p.resolve()) and f not in ns and x.is_file();assert hashlib.sha256(x.read_bytes()).hexdigest()==h;ns.add(f);n+=1
  assert {x.relative_to(p).as_posix() for x in p.rglob('*') if x.is_file()}==ns|{'SHA256SUMS'}
 return n
assert sys.version_info>=(3,10); print('Exact original members:',verify(),flush=True)
for d in (list(PINS)[2],list(PINS)[0]):
 p=ROOT/d;r=subprocess.check_output([sys.executable,str(p/'verify.py')],cwd=p,text=True);print(r,end='');assert json.loads(r)==json.loads((p/'RESULT.json').read_text())
print('PASS duplicate-layer gate-only obstruction, exact source bytes retained:',verify())
