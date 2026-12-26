from pathlib import Path
from fractions import Fraction as F
from math import comb,ceil
from itertools import combinations,product
from collections import Counter
from functools import reduce
from operator import xor
import hashlib,json,subprocess,sys,random
P=Path(__file__).resolve().parent;R=P.parent;S=R/'Dot-Erdos160-TernaryQuantitativeShadowInteraction-2026-12-26'
def check(p,h):
 m=p/'SHA256SUMS';assert hashlib.sha256(m.read_bytes()).hexdigest()==h
 L=m.read_text().splitlines()
 for l in L:
  x,y=l.split(maxsplit=1);assert hashlib.sha256((p/y.strip()).read_bytes()).hexdigest()==x
 return len(L)
M=[check(S,'62586b8aaf69d6fd2def9fad3dde2508819c9443f7b607dce395005c38ff4059'),check(R/'Dot-Erdos160-TernaryAlwaysCutCayleyShadow-2026-12-26','a24626a52882ab45a9778aff5fb5798a6d05d921c299bdd4aa818e24881c1979'),check(R/'Dot-Erdos160-RootConstantArbitraryD5Cert-2026-12-26'/'sealed','66ad0e8df97773d614b94dcc06707e524e97562995cc2cdc3390b1e0d3b95912'),check(R/'Dot-Erdos160-RootConstantArbitraryD5Cert-IndependentReview-2026-12-26','6adf8d1974a776db4989ffd1bfac5c1b9a4b432392af852335410671e330ba4e'),check(R/'Dot-Erdos160-NonlinearTernaryHalfGate-2026-12-26','2a9d9728c002bf6437bfde5177c7a363053bd278134c7702cb473fb2da9b8158')]
assert json.loads(subprocess.check_output([sys.executable,str(S/'verify.py')]))==json.loads((S/'RESULT.json').read_text())
rng=random.Random(9602)
# Alternate adjacent reversal: move the FIRST occurrence to end, next to penultimate, etc.
def diagram(w):
 k=len(w);assert k%2==1 and reduce(xor,w,0)==0 and all(w)
 order=list(range(k));x=0;ar=[];swaps=[]
 for j in order:ar.append((x,j));x^=w[j]
 for stop in range(k-1,0,-1):
  for j in range(stop):
   x=reduce(xor,(w[z] for z in order[:j]),0);a,b=order[j:j+2];ar.extend([(x,b),(x^w[b],a)]);swaps.append(tuple(sorted([a,b])));order[j],order[j+1]=b,a
 assert order==list(reversed(range(k))) and len(set(swaps))==len(swaps)==comb(k,2) and len(ar)==k*k and Counter(j for _,j in ar)=={j:k for j in range(k)}
 return ar
count=0;starts=0;repeated=0;triple_stronger=0
for D in range(2,8):
 N=1<<D
 triple=[(u,v,u^v) for u,v in combinations(range(1,N),2) if v<u^v]
 for _ in range(100):
  base=list(rng.choice(triple));w=base[:]
  for j in range(rng.randrange(4)):
   x=rng.randrange(1,N);w.extend([x,x])
  rng.shuffle(w);ar=diagram(w);F0=[rng.randrange(3)for i in range(N)]
  e=lambda w:sum(F0[s]==F0[s^w] for s in range(N))
  assert len(w)*sum(e(v) for v in w)>=N
  # K4 stronger local check: all four vertices under triple span, >=one monochromatic pair per coset.
  assert 2*sum(e(v) for v in base)>=N;triple_stronger+=1
  for x in range(N):assert any(F0[x^v]==F0[x^v^w[j]] for v,j in ar);starts+=1
  repeated+=len(w)>3;count+=1
# Strict threshold shadow with arbitrary colorings and sparse perturbations, exact finite linear solvability.
shadow=0;positive=0
for D in range(1,10):
 N=1<<D;K=D+1 if D%2==0 else D
 for i in range(60):
  if i<30:
   F0=[rng.randrange(3) for _ in range(N)]
  else:
   g=rng.randrange(N);F0=[(g&s).bit_count()%2 for s in range(N)]
   for s in rng.sample(range(N),min(2,N)):F0[s]=2
  S0=[]
  for w in range(1,N):
   e=sum(a==F0[s^w] for s,a in enumerate(F0))
   if e*K*K<N:S0.append(w);positive+=e>0
  assert any(all((g&w).bit_count()%2 for w in S0) for g in range(N));shadow+=1
# Independent exact actual D5 model mass and all proper sign repairs.
A=json.loads((R/'Dot-Erdos160-NonlinearTernaryHalfGate-2026-12-26'/'rows.json').read_text());n=32
par=lambda a,s:(a&s).bit_count()&1
V=lambda row,s:par(row[0],s)if row[1]==0 else 0 if par(row[0],s)==row[2]else 1+par(row[1],s)
E=[];mass=F(0);joint=0;allap=0
for t in range(n):
 b=t
 while b:
  b=(b-1)&t
  w=t^b;assert w
  X={s for s in range(n) if V(A[b],s)==V(A[b],s^w)};Y={s for s in range(n) if V(A[t],s)==V(A[t],s^w)};assert not X&Y
  allap+=n;assert len(X)%2==len(Y)%2==0
  if b:
   E.append((b,t,w));mass+=F(min(len(X),len(Y)),n);joint+=bool(X and Y)
assert mass==6 and allap==6752
# Abstract combinatorial refinement: graph pair representatives must hit each 5-set.
def bound(D):
 q,r=divmod(D,4);return r*comb(q+1,2)+(4-r)*comb(q,2)
sharp={};graphs=0
for D in range(5,21):
 b=bound(D);assert b>=ceil(F(D*(D-1),20))
 # Balanced four clique graph witnesses sharp abstract pair coverage condition only.
 classes=[];q,r=divmod(D,4);idx=0
 for i in range(4):
  size=q+(i<r);classes.append(tuple(range(idx,idx+size)));idx+=size
 assert idx==D
 g={frozenset(pair)for cls in classes for pair in combinations(cls,2)};assert len(g)==b
 assert all(any(frozenset(pair) in g for pair in combinations(U,2)) for U in combinations(range(D),5))
 sharp[D]=b
 if D<=6:
  pairs=list(combinations(range(D),2));U=[sum(1<<pairs.index(x) for x in combinations(t,2)) for t in combinations(range(D),5)];least=len(pairs)
  for edges in range(1<<len(pairs)):
   if all(edges&u for u in U):least=min(least,edges.bit_count())
   graphs+=1
  assert least==b
# For each possible k (clique deletion proof of exact Turan), arithmetic identity verified.
T=lambda D,k:comb(D,2)-sum(comb(D//k+(i<D%k),2) for i in range(k))
rec=0
for D in range(1,100):
 for k in range(1,min(D,4)+1):
  assert T(D,k)==T(D-k,k)+comb(k,2)+(k-1)*(D-k)
  assert T(D,k)<=T(D,4);rec+=1
# Exact Jensen and binomial multiplicity, including varying chosen local edge across offsets.
jensen=0;mult=0
for _ in range(2000):
 a=[(F(rng.randrange(17),16),F(rng.randrange(17),16)) for j in range(8)];assert min(sum(x for x,y in a),sum(y for x,y in a))>=sum(min(x,y)for x,y in a);jensen+=1
for D in range(5,15):
 for k in range(2,6):
  assert comb(D-k,5-k)<=comb(D-2,3);mult+=1
 assert F(comb(D,5),16*comb(D-2,3))==F(D*(D-1),320)
print(json.dumps({'source_manifest_members':M,'source_replay':'exact','alternate_diagram_controls':count,'repeated_occurrence_lists':repeated,'actual_diagram_starts':starts,'triple_K4_mass_checks':triple_stronger,'strict_shadow_controls':shadow,'positive_low_directions':positive,'actual_D5_orientations':allap,'actual_D5_joint_conditional_edge_count':joint,'actual_D5_min_sum':str(mass),'jensen_controls':jensen,'multiplicity_by_size_controls':mult,'balanced_four_clique_sharp_abstract_counts':sharp,'all_graphs_D5_D6':graphs,'Turan_arithmetic_controls':rec},indent=2))
