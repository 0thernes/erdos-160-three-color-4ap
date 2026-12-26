"""Portable exact replay; builds temporary verifier binaries, not source search."""
from pathlib import Path
import subprocess, tempfile, json, hashlib, sys
ROOT=Path(__file__).resolve().parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def run(args,cwd):return subprocess.check_output(list(map(str,args)),cwd=cwd,text=True,encoding='utf-8',stderr=subprocess.STDOUT)
def text(p):return p.read_text(encoding='utf-8-sig').splitlines()
def compile(src,out):subprocess.run(['rustc','-O',str(src),'-o',str(out)],check=True,capture_output=True)
U=ROOT/'uniform-mobility';M=ROOT/'multiclass-support'
rows=[]
for row in json.loads((ROOT/'SOURCE-PROVENANCE.json').read_text()):
    for f,h in row['copied_members'].items():
        assert sha(ROOT/row['packet']/f)==h
rows.append({'provenance_members':sum(len(r['copied_members']) for r in json.loads((ROOT/'SOURCE-PROVENANCE.json').read_text()))})
with tempfile.TemporaryDirectory(prefix='erdos160-replay-') as tmp:
    T=Path(tmp)
    def exe(name):return T/(name+('.exe' if sys.platform=='win32' else ''))
    for cwd,name,result in [(U,'verify.py','result.json'),(M,'verify-support.py','support-result.json')]:
        v=json.loads(run([sys.executable,name],cwd))
        assert v==json.loads((cwd/result).read_text(encoding='utf-8-sig'))
        rows.append({'packet':cwd.name,'python':name,'result_sha256':sha(cwd/result),'matches':True})
    f=exe('frozen');b=exe('blockers')
    compile(U/'frozen.rs',f);compile(U/'blockers.rs',b)
    for q in (129,257):
        selected=T/f'selected-{q}.txt'
        z=run([f,f'base-{q}.txt',f'final-{q}.txt',selected],U)
        assert z.splitlines()==text(U/f'frozen-{q}.txt') and sha(selected)==sha(U/f'selected-{q}.txt')
        blockers=T/f'blockers-{q}.csv'
        z2=run([b,f'base-{q}.txt',f'final-{q}.txt',selected,blockers],U)
        assert sha(blockers)==sha(U/f'blockers-{q}.csv')
        rows.append({'q':q,'frozen_census':z.splitlines()[0],'blocker_result':z2.strip(),'certificate_sha256':sha(blockers)})
    l=exe('verify-log');v=exe('verify-full')
    compile(M/'verify-log.rs',l);compile(M/'verify-full.rs',v)
    cases=[('base-129.txt','initial-129.txt','log-129.txt','multi-129.txt','essential-129.csv'),('base-257.txt','initial-257.txt','log-257.txt','multi-257.txt','essential-257.csv'),('base-257.txt','initial-257.txt','frozen-swap-log.txt','frozen-swap-257.txt','essential-frozen-swap.csv')]
    logs=[];full=[]
    for base,initial,log,final,essential in cases:
        out=T/essential
        z=run([l,base,initial,log,final,out],M)
        assert sha(out)==sha(M/essential)
        logs.extend(z.splitlines())
        full.extend(run([v,final],M).splitlines())
    assert logs==text(M/'log-replay.txt') and full==text(M/'full-replay.txt')
    rows.append({'accepted_operation_replays':logs,'full_and_role_replays':full})
print(json.dumps({'python':sys.version.split()[0],'rustc':run(['rustc','--version'],ROOT).strip(),'results':rows},indent=2,sort_keys=True))
