from pysat.solvers import Minisat22
from pathlib import Path
import time
p=Path(__file__).parent;t=time.monotonic()
def lines(path):
    for line in path.open():
        if line.startswith(('p','c')):continue
        yield [int(x)for x in line.split()[:-1]]
cs=list(lines(p/'gluing.cnf'));s=Minisat22(bootstrap_with=cs)
added=deleted=0;empty=False
for lineno,raw in enumerate((p/'gluing.drup').open(),1):
    a=raw.split()
    if a[0]=='d':deleted+=1;continue
    c=list(map(int,a[:-1]));assert a[-1]=='0'
    assert all(0<abs(x)<=8192 for x in c)
    status,_=s.propagate(assumptions=[-x for x in c])
    if status:raise RuntimeError(('not RUP',lineno,c))
    s.add_clause(c);added+=1
    if not c:empty=True;print('empty clause verified',lineno,flush=True);break
    if added%10000==0:print(added,lineno,time.monotonic()-t,flush=True)
assert empty
print('PASS independent Minisat22 unit propagation only',added,deleted,time.monotonic()-t,flush=True)
