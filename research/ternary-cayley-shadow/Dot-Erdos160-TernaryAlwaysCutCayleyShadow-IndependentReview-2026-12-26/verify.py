from pathlib import Path
from itertools import product,combinations
from collections import deque
from math import comb
import random,hashlib,json,csv
P=Path(__file__).parent; base=P.parent
pins={'Dot-Erdos160-TernaryAlwaysCutCayleyShadow-2026-12-26':'a24626a52882ab45a9778aff5fb5798a6d05d921c299bdd4aa818e24881c1979','Dot-Erdos160-NonlinearTernaryHalfGate-2026-12-26':'2a9d9728c002bf6437bfde5177c7a363053bd278134c7702cb473fb2da9b8158','Dot-Erdos160-WeightThreeTernarySix-2026-12-26':'75543094810589f1fc91f05eeffe21e5ca78d7c33d267f66dd427abf84905899','Dot-Erdos160-RootConstantArbitraryD5Cert-2026-12-26/sealed':'66ad0e8df97773d614b94dcc06707e524e97562995cc2cdc3390b1e0d3b95912','Dot-Erdos160-RootConstantArbitraryD5Cert-IndependentReview-2026-12-26':'6adf8d1974a776db4989ffd1bfac5c1b9a4b432392af852335410671e330ba4e'}
counts=[]
for d,pin in pins.items():
 p=base/d;m=(p/'SHA256SUMS').read_bytes();assert hashlib.sha256(m).hexdigest()==pin;n=0
 for ln in m.decode().splitlines():h,f=ln.split('  ',1);assert hashlib.sha256((p/f).read_bytes()).hexdigest()==h;n+=1
 counts.append(n)
def par(x):return bin(x).count('1')%2
def inc(a,b):assert a!=b;return 1 if (b-a)%3==1 else -1
sq=0
for z in product(range(3),repeat=4):
 if all(z[i]!=z[(i+1)%4] for i in range(4)):
  assert sum(inc(z[i],z[(i+1)%4]) for i in range(4))==0;sq+=1
funcs=sets=0
for d in range(1,4):
 n=1<<d; observed=set()
 for F in product(range(3),repeat=n):
  S=[w for w in range(1,n) if all(F[s]!=F[s^w] for s in range(n))]
  # direct augmented GF2 span, odd dependency iff (0,1) reachable.
  span={0}
  for w in S:span|={x^(w|n) for x in span}
  assert n not in span
  mask=sum(1<<(w-1) for w in S); sub=mask
  while True:
   observed.add(sub)
   if sub==0:break
   sub=(sub-1)&mask
  funcs+=1
 for mask in range(1<<(n-1)):
  S=[w for w in range(1,n) if mask>>(w-1)&1];color={};ok=True
  for x in range(n):
   if x in color:continue
   color[x]=0;q=deque([x])
   while q:
    v=q.popleft()
    for w in S:
     u=v^w
     if u not in color:color[u]=1-color[v];q.append(u)
     elif color[u]==color[v]:ok=False
  assert ok==(mask in observed)==any(all(par(g&w) for w in S) for g in range(n));sets+=1
rng=random.Random(14216001);walks=0;square_swaps=0;odd_lists=0
for d in range(2,8):
 n=1<<d
 for _ in range(200):
  g=rng.randrange(1,n);S=[w for w in range(1,n) if par(g&w)];F=[0 if not par(g&s) else rng.randrange(1,3) for s in range(n)]
  # arbitrary closed generator lists, not only duplicate-pair construction.
  seq=[rng.choice(S) for _ in range(2*rng.randrange(1,12)-1)];last=0
  for w in seq:last^=w
  assert last in S;seq.append(last);x0=rng.randrange(n)
  def circulation(word):
   x=x0;v=0
   for w in word:v+=inc(F[x],F[x^w]);x^=w
   return x,v
  assert circulation(seq)==(x0,0) and circulation(seq[::-1])==(x0,0);walks+=1
  for i in range(len(seq)-1):
   z=seq.copy();z[i],z[i+1]=z[i+1],z[i];assert circulation(z)==(x0,0);square_swaps+=1
 # exhibit actual odd xor dependencies for arbitrary generating sets, certify no coloring via odd span in d<=3.
 if d<=3:
  for k in range(3,n,2):
   for S in combinations(range(1,n),k):
    x=0
    for w in S:x^=w
    if x==0:
     assert not any(all(par(g&w) for w in S) for g in range(n));odd_lists+=1
mult=0; lower={}
for d in range(5,13):
 U=list(combinations(range(d),5));setU=[set(v) for v in U];maxm=comb(d-2,3)
 for k in range(2,6):
  for t in combinations(range(d),k):
   num=sum(set(t)<=u for u in setU);assert num==comb(d-k,5-k)<=maxm;mult+=1
 lower[d]=(d*(d-1)+19)//20;assert (len(U)+maxm-1)//maxm==lower[d]
H=json.loads((base/'Dot-Erdos160-NonlinearTernaryHalfGate-2026-12-26'/'rows.json').read_text());W=[tuple(map(int,z)) for z in csv.reader((base/'Dot-Erdos160-WeightThreeTernarySix-2026-12-26'/'rows.csv').open())]
def hf(q,s):a,h,c=q;return par(a&s) if h==0 else 0 if par(a&s)==c else 1+par(h&s)
def wf(q,s):return sum(par(q[j]&s)^(q[3]>>j&1) for j in range(3))%3
models={}
for name,A,F in [('halfgate5',H,hf),('weight3six',W,wf)]:
 n=len(A);T=[[F(row,s) for s in range(n)] for row in A];allways=[];g=[]
 for row in T:
  S={w for w in range(1,n) if all(row[s]!=row[s^w] for s in range(n))};allways.append(S);g.append(min(q for q in range(n) if all(par(q&w) for w in S)))
 edges=conditionals=miss=0;upper=[]
 for w in range(1,n):
  for b in range(n):
   if b&w:continue
   t=b|w;edges+=1
   eb={s for s in range(n) if T[b][s]==T[b][s^w]};et={s for s in range(n) if T[t][s]==T[t][s^w]};assert not eb&et
   if eb and et: assert len(eb)<n and len(et)<n;conditionals+=1
   if not(par(g[b]&w) or par(g[t]&w)):
    assert eb and et;miss+=1;upper.append(bin(t).count('1'))
 if name=='halfgate5':assert not allways[0] and g[0]==0 and all(2<=k<=5 for k in upper)
 models[name]={'edges':edges,'joint_conditional_edges':conditionals,'chosen_shadow_failed_edges':miss}
actual=json.loads((base/'Dot-Erdos160-TernaryAlwaysCutCayleyShadow-2026-12-26'/'RESULT.json').read_text());assert models==actual['actual_models'] and funcs==actual['all_ternary_functions_through_D3'] and sets==actual['all_generator_sets_through_D3'] and sq==actual['proper_square_colorings'] and mult==actual['count_multiplicity_controls'] and {str(k):v for k,v in lower.items()}==actual['lower_conditional_bound_D5_to12']
out={'pins':pins,'manifest_members':counts,'square_colorings':sq,'truth_functions':funcs,'generator_sets':sets,'arbitrary_closed_walks':walks,'adjacent_swap_controls':square_swaps,'odd_dependency_sets_D2_D3':odd_lists,'multiplicity_controls':mult,'conditional_lower':lower,'models':models,'status':'PASS analytic all-D Cayley shadow and conditional-edge count; not general ternary capacity'}
(P/'result.json').write_bytes((json.dumps(out,indent=2)+'\n').encode());print(out)
