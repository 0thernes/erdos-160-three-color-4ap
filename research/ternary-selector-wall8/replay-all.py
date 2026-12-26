from pathlib import Path
import hashlib,sys,subprocess,json,tempfile,shutil
ROOT=Path(__file__).resolve().parent
PINS={
 'Dot-Erdos160-TernarySelectorCoverWall8-2026-12-26/sealed':'a169fdb2d28299b14b15365788030c378117f01ba1743aad62fee035b39858c1',
 'Dot-Erdos160-TernarySelectorCoverWall8-SecondReview-2026-12-26':'9f3983d5e843db8558dce6e361a0ce7f2b30660f66cbc52741dcb0a65b70876a',
 'Dot-Erdos160-TernaryAdditiveSignWall-2026-12-26':'ec279389778c39864cd3b0f6c9180d9a648158822e410ab7ae7b1943abe6dfa9',
 'Dot-Erdos160-RootConstantArbitraryD5Cert-2026-12-26/sealed':'66ad0e8df97773d614b94dcc06707e524e97562995cc2cdc3390b1e0d3b95912',
 'Dot-Erdos160-RootConstantArbitraryD5Cert-IndependentReview-2026-12-26':'6adf8d1974a776db4989ffd1bfac5c1b9a4b432392af852335410671e330ba4e',
 'Dot-Erdos160-DirectElevenReadoutExtensionCert-SecondReview-2026-12-26':'ed776895f28c606775d621426ef52c056e4982bb823be02837a0d8a817c47e13'}
def verify():
 n=0
 for d,expected in PINS.items():
  p=ROOT/d; m=(p/'SHA256SUMS').read_bytes(); assert hashlib.sha256(m).hexdigest()==expected
  names=set()
  for line in m.decode().splitlines():
   h,f=line.split('  ',1);f=f.replace('\\','/'); path=p/f;assert path.resolve().is_relative_to(p.resolve()) and path.is_file() and f not in names
   assert hashlib.sha256(path.read_bytes()).hexdigest()==h;names.add(f);n+=1
  assert {x.relative_to(p).as_posix() for x in p.rglob('*') if x.is_file()}==names|{'SHA256SUMS'}
 return n
assert sys.version_info >= (3,10),'Python 3.10+ required'
print('Exact original members verified:',verify(),flush=True)
with tempfile.TemporaryDirectory() as td:
 T=Path(td)
 for d in PINS:shutil.copytree(ROOT/d,T/d)
 def run(index,script,expected=None,writes=False):
  d=list(PINS)[index]; print('Replay',d,script,flush=True)
  r=subprocess.check_output([sys.executable,str(T/d/script)],cwd=T/d,text=True);print(r,end='')
  if expected:
   actual=json.loads((T/d/expected).read_text()) if writes else json.loads(r)
   assert actual==json.loads((ROOT/d/expected).read_text()),d
 # The D5 and D9 proof dependencies are rechecked; D12 review retained only as
 # exact source of the reused independent checker and is fully replayed in companion bundle.
 run(3,'replay.py');run(2,'verify.py','RESULT.json'); run(0,'replay.py');run(1,'review.py','result.json',True)
print('PASS selector capacity5 and ternary sign-additive D<=7, original bytes still exact:',verify())
