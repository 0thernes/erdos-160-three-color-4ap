from pathlib import Path
import hashlib,sys,subprocess,json,tempfile,shutil
ROOT=Path(__file__).resolve().parent
PINS={
 'Dot-Erdos160-TernaryAlwaysCutCayleyShadow-2026-12-26':'a24626a52882ab45a9778aff5fb5798a6d05d921c299bdd4aa818e24881c1979',
 'Dot-Erdos160-TernaryAlwaysCutCayleyShadow-IndependentReview-2026-12-26':'23ad4377ac15f83fc7a9afffc5e41a3aacc63b1cec6f31392d6e7ec0da1811ed',
 'Dot-Erdos160-NonlinearTernaryHalfGate-2026-12-26':'2a9d9728c002bf6437bfde5177c7a363053bd278134c7702cb473fb2da9b8158',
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
with tempfile.TemporaryDirectory() as td:
 T=Path(td)
 for d in PINS:shutil.copytree(ROOT/d,T/d)
 for i,result,writes in [(0,'RESULT.json',False),(1,'result.json',True)]:
  d=list(PINS)[i];p=T/d;r=subprocess.check_output([sys.executable,str(p/'verify.py')],cwd=p,text=True);print(r,end='');actual=json.loads((p/result).read_text()) if writes else json.loads(r);assert actual==json.loads((ROOT/d/result).read_text())
print('PASS Cayley shadow and joint-conditional lower count, exact bytes retained:',verify())
