from itertools import product
from collections import Counter
from pathlib import Path
import random,json,hashlib,csv
p=Path(__file__).resolve().parent;rng=random.Random(142160);par=lambda g,s:(g&s).bit_count()%2
cnt=Counter()
def check(F):
 n=len(F);S={w for w in range(1,n)if all(F[s]!=F[s^w]for s in range(n))};cnt['functions']+=1
 if 4*len(S)<=n:return
 gs=[g for g in range(1,n)if all(par(g,w)for w in S)];assert len(gs)==1;g=gs[0];cnt['rich_over_quarter']+=1
 for w in range(1,n):
  if par(g,w):continue
  T=S&{u^w for u in S};assert T
  E={s for s in range(n)if F[s]==F[s^w]};assert 2*len(E)>=n;cnt['even_density']+=1
  if len(E)*2==n:
   for u in T:assert all((s in E)!=((s^u)in E)for s in range(n))
   cnt['saturated_toggle']+=1
   if 8*len(S)>3*n:
    assert E in [{s for s in range(n)if par(g,s)==z}for z in range(2)];cnt['strict_affine_normal']+=1
 if 8*len(S)<=3*n:return
 cnt['rich_over_3_8']+=1
 H=[{s for s in range(n)if par(g,s)==z}for z in range(2)];P=[{F[s]for s in h}for h in H];assert P[0]-P[1] and P[1]-P[0]
 shared=P[0]&P[1]
 if not shared:assert min(map(len,P))==1;cnt['affine_half_or_binary']+=1
 else:
  assert len(shared)==1 and len(P[0]-shared)==len(P[1]-shared)==1;E={s for s in range(n)if F[s]in shared};assert 4*len(E)<n;cnt['shared_strict_subquarter']+=1
for D in range(1,4):
 for F in product(range(3),repeat=1<<D):check(F)
# Deliberately produce nonaffine shared-defect rows with almost-full always cut sets D4..6.
for D in range(4,7):
 n=1<<D
 for _ in range(220):
  g=rng.randrange(1,n);H=[[s for s in range(n)if par(g,s)==z]for z in range(2)];m=rng.randrange(1,max(2,n//8));E=set(rng.sample(H[0],m)+rng.sample(H[1],m));check([2 if s in E else par(g,s)for s in range(n)])
 # Rich affine-half arbitrary split rows.
 for _ in range(80):
  g=rng.randrange(1,n);c=rng.randrange(2);check([0 if par(g,s)==c else rng.randrange(1,3)for s in range(n)])
# Boundary counterexample rank3 identity weight mod3, S=three coordinate directions exactly3/8.
F=[s.bit_count()%3 for s in range(8)];S={w for w in range(1,8)if all(F[s]!=F[s^w]for s in range(8))};assert S=={1,2,4};g=7;w=3;E={s for s in range(8)if F[s]==F[s^w]};assert len(E)==4 and E not in [{s for s in range(8)if par(g,s)==z}for z in(0,1)];check(F)
# Source model stats and direct affine-half conditions for 14 nonaffine threshold rows.
models={}
for name,sha in [('Dot-Erdos160-NonlinearTernaryHalfGate-2026-12-26','2a9d9728c002bf6437bfde5177c7a363053bd278134c7702cb473fb2da9b8158'),('Dot-Erdos160-WeightThreeTernarySix-2026-12-26','75543094810589f1fc91f05eeffe21e5ca78d7c33d267f66dd427abf84905899')]:
 q=p.parent/name;m=q/'SHA256SUMS';assert hashlib.sha256(m.read_bytes()).hexdigest()==sha
 for l in m.read_text().splitlines():h,f=l.split('  ',1);assert hashlib.sha256((q/f).read_bytes()).hexdigest()==h
 if 'HalfGate'in name:
  A=json.loads((q/'rows.json').read_text());fun=lambda v,s:par(v[0],s)if v[1]==0 else 0 if par(v[0],s)==v[2]else 1+par(v[1],s)
 else:
  A=[tuple(map(int,l))for l in csv.reader((q/'rows.csv').open())];fun=lambda v,s:sum(par(v[j],s)^(v[3]>>j&1)for j in range(3))%3
 n=len(A);h=Counter()
 for v in A:
  F=[fun(v,s)for s in range(n)];S={w for w in range(1,n)if all(F[s]!=F[s^w]for s in range(n))};h[len(S)]+=1;check(F)
 models[name]=dict(sorted(h.items()))
print(json.dumps({'controls':dict(cnt),'actual_model_always_counts':models,'boundary_example_S':sorted(S)if False else [1,2,4],'boundary_equality_set':sorted(E)},indent=2,sort_keys=True))
