from pathlib import Path
import hashlib,sys,subprocess,json
ROOT=Path(__file__).resolve().parent
PINS={
 'Dot-Erdos160-DirectTwoBitEleven-2026-12-26':'357620f80ef9eb7020a666ef7c9ce5b7974a6be2aadb300cf1672ad1aeadad17',
 'Dot-Erdos160-DirectTwoBitEleven-IndependentReview-2026-12-26':'f2a7457410d39a887b2e79bca216600270c8d887df753803c38f3052ae773b58',
 'Dot-Erdos160-DirectTwoBitEleven-Irreducible-2026-12-26':'070201c9ec0a08bacf4908303a491453026f2ef0ab70d949a1932ecb61412048',
 'Dot-Erdos160-DirectTwoBitEleven-Irreducible-IndependentReview-2026-12-26':'daa0d052e2de415c86a61adfe97f49105c71fd19c2cdb1e3f03f83c797073de7',
 'Dot-Erdos160-MaskLinearFive-2026-12-26':'ce85e6fc33dae6f7c1065a897f546065369a68acddd987d030ef0c146f92477a'}
def verify():
 n=0
 for d,expected in PINS.items():
  p=ROOT/d; m=(p/'SHA256SUMS').read_bytes(); assert hashlib.sha256(m).hexdigest()==expected
  names=set()
  for line in m.decode().splitlines():
   h,f=line.split('  ',1); path=p/f; assert path.parent==p and path.is_file() and f not in names
   assert hashlib.sha256(path.read_bytes()).hexdigest()==h;names.add(f);n+=1
  assert {x.name for x in p.iterdir() if x.is_file()}==names|{'SHA256SUMS'}
 return n
assert sys.version_info >= (3,10),'Python 3.10+ required'
print('Source members verified:',verify(),flush=True)
for d in [list(PINS)[4],list(PINS)[0],list(PINS)[1],list(PINS)[2],list(PINS)[3]]:
 script='replay.py' if d==list(PINS)[0] else 'verify.py'
 print('Replay',d,flush=True); r=subprocess.check_output([sys.executable,str(ROOT/d/script)],cwd=ROOT/d,text=True); print(r,end='')
 if d==list(PINS)[2]:assert json.loads(r)==json.loads((ROOT/d/'RESULT.json').read_bytes())
print('PASS all five source/review packets; exact member hashes after replay:',verify())
