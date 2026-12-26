from pathlib import Path
import hashlib,sys,subprocess,json
ROOT=Path(__file__).resolve().parent
PINS={
 'Dot-Erdos160-WeightThreeTernarySix-2026-12-26':'75543094810589f1fc91f05eeffe21e5ca78d7c33d267f66dd427abf84905899',
 'Dot-Erdos160-WeightThreeTernarySix-SecondReview-2026-12-26':'44306ea6f50e2ac6795bbaf45302df09c7480baa10c03217d3e18ade41ac0626',
 'Dot-Erdos160-DirectTwoBitEleven-2026-12-26':'357620f80ef9eb7020a666ef7c9ce5b7974a6be2aadb300cf1672ad1aeadad17'}
def verify():
 n=0
 for d,expected in PINS.items():
  p=ROOT/d;m=(p/'SHA256SUMS').read_bytes();assert hashlib.sha256(m).hexdigest()==expected;ns=set()
  for line in m.decode().splitlines():
   h,f=line.split('  ',1);x=p/f;assert x.resolve().is_relative_to(p.resolve()) and f not in ns and x.is_file();assert hashlib.sha256(x.read_bytes()).hexdigest()==h;ns.add(f);n+=1
  assert {x.relative_to(p).as_posix() for x in p.rglob('*') if x.is_file()}==ns|{'SHA256SUMS'}
 return n
assert sys.version_info>=(3,10);print('Exact original members:',verify(),flush=True)
for d,script,result in [(list(PINS)[0],'verify.py','RESULT.json'),(list(PINS)[1],'review.py','result.json')]:
 p=ROOT/d;r=subprocess.check_output([sys.executable,str(p/script)],cwd=p,text=True);print(r,end='');assert json.loads(r)==json.loads((p/result).read_text())
print('PASS D6 weight-mod-three construction and review, exact bytes retained:',verify())
