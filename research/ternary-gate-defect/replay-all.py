from pathlib import Path
import hashlib,sys,subprocess,json
ROOT=Path(__file__).resolve().parent
PINS={
 'Dot-Erdos160-TernaryGateDefectCriticalMass-2026-12-26':'5ad150acdf52664ccfc4b2f5e198b84908bdd755960e294e2e9c42d58f254a33',
 'Dot-Erdos160-TernaryGateDefectCriticalMass-SecondReview-2026-12-26':'963ac226087d48c91de193aa944f8c749aff7cd61a210ecab25f79c360194b39',
 'Dot-Erdos160-WeightThreeTernarySix-2026-12-26':'75543094810589f1fc91f05eeffe21e5ca78d7c33d267f66dd427abf84905899',
 'Dot-Erdos160-RootConstantArbitraryD5Cert-2026-12-26/sealed':'66ad0e8df97773d614b94dcc06707e524e97562995cc2cdc3390b1e0d3b95912',
 'Dot-Erdos160-RootConstantArbitraryD5Cert-IndependentReview-2026-12-26':'6adf8d1974a776db4989ffd1bfac5c1b9a4b432392af852335410671e330ba4e'}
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
print('PASS gate/defect critical mass and strengthened D-4 heavy-mask count, exact bytes retained:',verify())
