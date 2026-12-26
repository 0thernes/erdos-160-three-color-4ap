from itertools import product,combinations
from math import comb,ceil
from pathlib import Path
from collections import Counter
import hashlib,json,csv,random
p=Path(__file__).resolve().parent
# All proper square colorings (including opposite vertices equal) have integer circulation zero.
def inc(a,b):
 q=(b-a)%3;assert q in(1,2);return 1 if q==1 else -1
sq=0
for z in product(range(3),repeat=4):
 if all(z[i]!=z[(i+1)%4]for i in range(4)):
  assert sum(inc(z[i],z[(i+1)%4])for i in range(4))==0;sq+=1
# Every ternary truth function through dimension3; compare all realizable generator subsets to exact linear shadows.
functions=0;sets=0
for D in range(1,4):
 N=1<<D;realizable=set()
 for F in product(range(3),repeat=N):
  S=[w for w in range(1,N)if all(F[s]!=F[s^w]for s in range(N))];gs=[g for g in range(N)if all((g&w).bit_count()%2 for w in S)];assert gs;functions+=1
  for mask in range(1<<len(S)):realizable.add(sum(1<<(w-1)for i,w in enumerate(S)if mask>>i&1))
 for mask in range(1<<(N-1)):
  S=[w for w in range(1,N)if mask>>(w-1)&1];lin=any(all((g&w).bit_count()%2 for w in S)for g in range(N));assert (mask in realizable)==lin;sets+=1
# Explicit adjacent transposition/reversal walk controls in realizable affine direction row functions.
rng=random.Random(142160);walks=0
for D in range(2,8):
 N=1<<D
 for _ in range(200):
  g=rng.randrange(1,N);F=[rng.randrange(3)for _ in range(N)]
  # bipartition into one side label0 and other arbitrarily labels1/2 makes all g-odd dirs always cut.
  F=[0 if not(g&s).bit_count()%2 else 1+(v%2)for s,v in enumerate(F)];S=[w for w in range(1,N)if(g&w).bit_count()%2];seq=[rng.choice(S)for _ in range(rng.randrange(1,12))];seq+=seq[:];rng.shuffle(seq);start=rng.randrange(N)
  def circ(seq):
   X=start;v=0
   for w in seq:v+=inc(F[X],F[X^w]);X^=w
   return X,v
  assert circ(seq)==(start,0);i=rng.randrange(len(seq)-1);swap=seq[:];swap[i],swap[i+1]=swap[i+1],swap[i];assert circ(swap)==circ(seq)and circ(seq[::-1])==(start,0);walks+=1
# Exact combinatorial upper-edge multiplicity counting independently for all masks 5..12.
counts={};controls=0
for D in range(5,13):
 choices=[sum(1<<j for j in S)for S in combinations(range(D),5)]
 for k in range(2,6):
  for T in combinations(range(D),k):
   w=sum(1<<j for j in T);m=sum(w&S==w for S in choices);assert m==comb(D-k,5-k)<=comb(D-2,3);controls+=1
 assert comb(D,5)*20==comb(D-2,3)*D*(D-1);counts[D]=ceil(comb(D,5)/comb(D-2,3))
# Exact source manifests and realized shadows in two actual ternary constructions.
sources={'Dot-Erdos160-NonlinearTernaryHalfGate-2026-12-26':'2a9d9728c002bf6437bfde5177c7a363053bd278134c7702cb473fb2da9b8158','Dot-Erdos160-WeightThreeTernarySix-2026-12-26':'75543094810589f1fc91f05eeffe21e5ca78d7c33d267f66dd427abf84905899','Dot-Erdos160-RootConstantArbitraryD5Cert-2026-12-26/sealed':'66ad0e8df97773d614b94dcc06707e524e97562995cc2cdc3390b1e0d3b95912'}
for name,h in sources.items():
 q=p.parent/name;m=q/'SHA256SUMS';assert hashlib.sha256(m.read_bytes()).hexdigest()==h
 for l in m.read_text().splitlines():
  z,f=l.split('  ',1);assert hashlib.sha256((q/f).read_bytes()).hexdigest()==z
H=json.loads((p.parent/'Dot-Erdos160-NonlinearTernaryHalfGate-2026-12-26'/'rows.json').read_text());W=[tuple(map(int,z))for z in csv.reader((p.parent/'Dot-Erdos160-WeightThreeTernarySix-2026-12-26'/'rows.csv').open())]
par=lambda a,s:(a&s).bit_count()%2
Fh=lambda q,s:par(q[0],s)if q[1]==0 else 0 if par(q[0],s)==q[2] else 1+par(q[1],s)
Fw=lambda q,s:sum(par(q[j],s)^(q[3]>>j&1)for j in range(3))%3
out={}
for name,A,F in [('halfgate5',H,Fh),('weight3six',W,Fw)]:
 N=len(A);T=[[F(q,s)for s in range(N)]for q in A];S=[{w for w in range(1,N)if all(row[s]!=row[s^w]for s in range(N))}for row in T];g=[next(g for g in range(N)if all(par(g,w)for w in R))for R in S];edge=conditional=shadowmiss=0
 for b,t in product(range(N),repeat=2):
  if b==t or b&~t:continue
  w=b^t;edge+=1;assert all(T[b][s]!=T[b][s^w]or T[t][s]!=T[t][s^w]for s in range(N));cc=w not in S[b]and w not in S[t];conditional+=cc
  if not(par(g[b],w)or par(g[t],w)):assert cc;shadowmiss+=1
 if name=='halfgate5':assert g[0]==0 and shadowmiss>=1 and conditional>=1
 out[name]={'edges':edge,'joint_conditional_edges':conditional,'chosen_shadow_failed_edges':shadowmiss}
print(json.dumps({'proper_square_colorings':sq,'all_ternary_functions_through_D3':functions,'all_generator_sets_through_D3':sets,'closed_walk_reordering_controls':walks,'count_multiplicity_controls':controls,'lower_conditional_bound_D5_to12':counts,'actual_models':out},indent=2,sort_keys=True))
