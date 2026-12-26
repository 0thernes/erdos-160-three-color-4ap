from pathlib import Path
from itertools import product,combinations
from collections import Counter
import hashlib,json,csv,subprocess,sys,random
P=Path(__file__).resolve().parent;R=P.parent;S=R/'Dot-Erdos160-TernaryRichRowReduction-2026-12-26'
def check(p,h):
 m=p/'SHA256SUMS';assert hashlib.sha256(m.read_bytes()).hexdigest()==h
 L=m.read_text().splitlines()
 for l in L:
  x,y=l.split(maxsplit=1);assert hashlib.sha256((p/y.strip()).read_bytes()).hexdigest()==x
 return len(L)
pins={'Dot-Erdos160-TernaryRichRowReduction-2026-12-26':'8d128a0d4a10695723be0dbabaec319c5401a4601094da2f4350b54f5a07c7ef','Dot-Erdos160-TernaryAlwaysCutCayleyShadow-2026-12-26':'a24626a52882ab45a9778aff5fb5798a6d05d921c299bdd4aa818e24881c1979','Dot-Erdos160-NonlinearTernaryHalfGate-2026-12-26':'2a9d9728c002bf6437bfde5177c7a363053bd278134c7702cb473fb2da9b8158','Dot-Erdos160-TernaryGateDefectCriticalMass-2026-12-26':'5ad150acdf52664ccfc4b2f5e198b84908bdd755960e294e2e9c42d58f254a33','Dot-Erdos160-WeightThreeTernarySix-2026-12-26':'75543094810589f1fc91f05eeffe21e5ca78d7c33d267f66dd427abf84905899','Dot-Erdos160-MaskLinearFive-2026-12-26':'ce85e6fc33dae6f7c1065a897f546065369a68acddd987d030ef0c146f92477a'}
M={n:check(R/n,h)for n,h in pins.items()};assert json.loads(subprocess.check_output([sys.executable,str(S/'verify.py')]))==json.loads((S/'RESULT.json').read_text())
par=lambda g,s:(g&s).bit_count()&1
C=Counter();rng=random.Random(745)
def row(F):
 n=len(F);eq={w:sum((F[s]==F[s^w])<<s for s in range(n)) for w in range(1,n)};A={w for w in eq if not eq[w]};C['rows']+=1
 if len(A)*4<=n:return
 G=[g for g in range(n)if all(par(g,w)for w in A)];assert len(G)==1;g=G[0];C['unique_rich']+=1
 for w in eq:
  if par(g,w):continue
  t=A.intersection({u^w for u in A});assert t;E=eq[w];assert E.bit_count()>=n//2;C['even_mass']+=1
  for u in t:
   # Four-point cosets of span{u,w}, independent check at each canonical coset representative.
   for s in range(n):
    if s!=min(s,s^u,s^w,s^u^w):continue
    diagonal=[F[s]==F[s^w],F[s^u]==F[s^u^w]];assert any(diagonal);C['K4_cosets']+=1
    if E.bit_count()==n//2:assert sum(diagonal)==1
   if E.bit_count()==n//2:assert all(((E>>s)^(E>>(s^u)))&1 for s in range(n));C['saturation_anti_period_controls']+=1
  if E.bit_count()==n//2 and 8*len(A)>3*n:
   assert E in [sum((par(g,s)==v)<<s for s in range(n))for v in (0,1)];C['affine_saturated']+=1
 if 8*len(A)<=3*n:return
 H=[{F[s]for s in range(n)if par(g,s)==z}for z in (0,1)];assert H[0]-H[1] and H[1]-H[0]
 if H[0]&H[1]:
  sh=H[0]&H[1];assert len(sh)==1 and len(H[0]-sh)==len(H[1]-sh)==1
  D={s for s in range(n) if F[s] in sh};assert 4*len(D)<n
  for w in eq:
   if not par(g,w):assert n-eq[w].bit_count()<n//2
  C['defect_reducible']+=1
 else:assert min(map(len,H))==1;C['affine_half']+=1
for d in range(1,4):
 for F in product(range(3),repeat=1<<d):row(F)
for d in range(4,7):
 n=1<<d
 for _ in range(60):
  g=rng.randrange(1,n);H=[[s for s in range(n)if par(g,s)==z]for z in (0,1)];E=set(rng.sample(H[0],1)+rng.sample(H[1],1));row([2 if s in E else par(g,s)for s in range(n)])
  row([0 if not par(g,s)else 1+rng.randrange(2)for s in range(n)])
# Sharp boundary examples for two richness conclusions.
F=[s.bit_count()%3 for s in range(8)];A={w for w in range(1,8) if all(F[s]!=F[s^w]for s in range(8))};assert A=={1,2,4};E={s for s in range(8) if F[s]==F[s^3]};assert E=={1,2,5,6} and E not in [{s for s in range(8) if par(7,s)==v}for v in (0,1)]
F=[0,0,0,1,1,1,2,2];A={w for w in range(1,8)if all(F[s]!=F[s^w]for s in range(8))};assert A=={4,5} and sum(F[s]==F[s^2]for s in range(8))==2 and par(4,2)==0
# Actual rich table with shared defects and valid replacement: use known free D5 one-bit coefficients.
G=[19,30,30,29,20,21,31,10,12,5,11,22,9,10,23,24,24,9,11,6,7,6,5,18,19,18,17,10,29,28,14,15]
# Verify literal coefficient list from existing D5 source rather than only relying on README.
prev=R/'Dot-Erdos160-MaskLinearFive-2026-12-26';files=list(prev.glob('*'));assert any('19,30,30,29' in x.read_text(errors='ignore').replace(' ','')for x in files if x.suffix in ('.py','.md','.json','.csv'))
N=32;table=[];modified=0
for b,g in enumerate(G):
 W=next((w for w in range(1,N) if par(g,w) and w&b and w&~b),None)
 if W is not None:
  # Defect pair on opposite halves removes only odd direction W; W crosses b and its complement so cannot be comparable at b.
  table.append([2 if s in (0,W) else par(g,s)for s in range(N)]);modified+=1
 else:table.append([par(g,s)for s in range(N)])
for b in range(N):
 A={w for w in range(1,N)if all(table[b][s]!=table[b][s^w]for s in range(N))};assert len(A)*8>3*N;row(table[b])
checks=0
for b,t in product(range(N),repeat=2):
 if b==t or b&t!=b:continue
 w=b^t
 for s in range(N):
  assert table[b][s]!=table[b][s^w] or table[t][s]!=table[t][s^w]
  assert par(G[b],s)!=par(G[b],s^w) or par(G[t],s)!=par(G[t],s^w);checks+=1
assert modified>0 and checks==6752
# Actual model stats (original D5 half-gate, D6 weight3).
stat={}
for name in ('Dot-Erdos160-NonlinearTernaryHalfGate-2026-12-26','Dot-Erdos160-WeightThreeTernarySix-2026-12-26'):
 q=R/name
 if 'HalfGate' in name:
  A=json.loads((q/'rows.json').read_text());f=lambda a,s:par(a[0],s)if a[1]==0 else 0 if par(a[0],s)==a[2]else 1+par(a[1],s)
 else:
  A=[tuple(map(int,l))for l in csv.reader((q/'rows.csv').open())];f=lambda a,s:sum(par(a[j],s)^(a[3]>>j&1) for j in range(3))%3
 n=len(A);H=Counter()
 for a in A:
  vals=[f(a,s)for s in range(n)];m=sum(all(vals[s]!=vals[s^w]for s in range(n))for w in range(1,n));H[m]+=1;row(vals)
 stat[name]=dict(H)
print(json.dumps({'source_manifest_members':M,'primary_replay':'exact','independent_controls':dict(C),'modified_valid_rich_table_shared_rows':modified,'actual_replacement_orientations':checks,'actual_model_stats':stat,'boundary_3_8_equality_set':[1,2,5,6],'boundary_1_4_outside_even_e':'1/4'},indent=2))
