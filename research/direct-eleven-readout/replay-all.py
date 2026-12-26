from pathlib import Path
import hashlib,sys,subprocess,json,tempfile,shutil
ROOT=Path(__file__).resolve().parent
PINS={
 'Dot-Erdos160-DirectElevenReadoutExtensionCert-2026-12-26/sealed':'7d305a7af5e814a2a8dba23e6da77b74faf8cd70cfcc5dc680fbc18760ae54e5',
 'Dot-Erdos160-DirectElevenReadoutExtensionCert-IndependentReview-2026-12-26':'7c1782d52c6079137d83e36b940b824a7fb7a8a29d1d8f4aad4fff5dbaa7db00',
 'Dot-Erdos160-DirectElevenReadoutExtensionCert-SecondReview-2026-12-26':'ed776895f28c606775d621426ef52c056e4982bb823be02837a0d8a817c47e13',
 'Dot-Erdos160-TernaryAdditiveSignWall-2026-12-26':'ec279389778c39864cd3b0f6c9180d9a648158822e410ab7ae7b1943abe6dfa9',
 'Dot-Erdos160-TernaryAdditiveSignWall-IndependentReview-2026-12-26':'5962d66d097a903a196d4307bd5e01e41df407cf7906f7ff617985452c2add41',
 'Dot-Erdos160-DirectTwoBitEleven-2026-12-26':'357620f80ef9eb7020a666ef7c9ce5b7974a6be2aadb300cf1672ad1aeadad17',
 'Dot-Erdos160-DirectTwoBitEleven-Irreducible-2026-12-26':'070201c9ec0a08bacf4908303a491453026f2ef0ab70d949a1932ecb61412048',
 'Dot-Erdos160-RootConstantArbitraryD5Cert-2026-12-26/sealed':'66ad0e8df97773d614b94dcc06707e524e97562995cc2cdc3390b1e0d3b95912',
 'Dot-Erdos160-RootConstantArbitraryD5Cert-IndependentReview-2026-12-26':'6adf8d1974a776db4989ffd1bfac5c1b9a4b432392af852335410671e330ba4e'}
def verify():
 n=0
 for d,expected in PINS.items():
  p=ROOT/d; m=(p/'SHA256SUMS').read_bytes(); assert hashlib.sha256(m).hexdigest()==expected
  names=set()
  for line in m.decode().splitlines():
   h,f=line.split('  ',1); f=f.replace('\\','/'); path=p/f; assert path.resolve().is_relative_to(p.resolve()) and path.is_file() and f not in names
   assert hashlib.sha256(path.read_bytes()).hexdigest()==h;names.add(f);n+=1
  assert {x.relative_to(p).as_posix() for x in p.rglob('*') if x.is_file()}==names|{'SHA256SUMS'}
 return n
assert sys.version_info >= (3,10),'Python 3.10+ required'
print('Exact original members verified:',verify(),flush=True)
# Some original scripts write JSON receipts with native newline; execute in a disposable copy
# and compare parsed semantics. Never change sealed packet bytes on either OS.
with tempfile.TemporaryDirectory() as td:
 T=Path(td)
 for d in PINS:
  p=ROOT/d; shutil.copytree(p,T/d)
 def run(index,script,expected=None,writes=False):
  d=list(PINS)[index]; print('Replay',d,script,flush=True)
  r=subprocess.check_output([sys.executable,str(T/d/script)],cwd=T/d,text=True); print(r,end='')
  if expected:
   actual=json.loads((T/d/expected).read_text()) if writes else json.loads(r)
   assert actual==json.loads((ROOT/d/expected).read_text()),d
 run(7,'replay.py') # prior root-constant binary certificate, exact RUP
 run(0,'replay.py') # six fixed D11 layer readout RUPs
 run(1,'verify.py','result.json',True)
 run(2,'review.py','result.json',True)
 run(3,'verify.py','RESULT.json') # ternary projective classifications and grouping
print('PASS D12 six fixed scope, two independent full reviews, and ternary D<=9; original bytes still exact:',verify())
