from pathlib import Path
from itertools import product
from collections import Counter,deque
from functools import reduce
from operator import xor
from math import comb
from fractions import Fraction as F
import hashlib,json,subprocess,sys,random
P=Path(__file__).resolve().parent;R=P.parent;S=R/'Dot-Erdos160-TernaryReducedDiagramSpanMass-2026-12-26'
def check(p,h):
 m=p/'SHA256SUMS';assert hashlib.sha256(m.read_bytes()).hexdigest()==h
 L=m.read_text().splitlines()
 for l in L:
  x,y=l.split(maxsplit=1);assert hashlib.sha256((p/y.strip()).read_bytes()).hexdigest()==x
 return len(L)
M=[check(S,'bfe1c809b7052f9125b8ff4fe7de15439d4cea624a995517bf1383c1807d3b70'),check(R/'Dot-Erdos160-TernaryQuantitativeShadowInteraction-2026-12-26','62586b8aaf69d6fd2def9fad3dde2508819c9443f7b607dce395005c38ff4059'),check(R/'Dot-Erdos160-TernaryAlwaysCutCayleyShadow-2026-12-26','a24626a52882ab45a9778aff5fb5798a6d05d921c299bdd4aa818e24881c1979')];assert json.loads(subprocess.check_output([sys.executable,str(S/'verify.py')]))==json.loads((S/'RESULT.json').read_text())
rng=random.Random(472)
def diagram(w):
 k=len(w);assert k%2==1 and k>=3 and all(w) and reduce(xor,w,0)==0
 order=list(range(k));edges=[];current={};initial={};last={};swaps=[]
 def offsets(order):
  a=0;out={}
  for j in order:out[j]=a;a^=w[j]
  assert a==0;return out
 initial=offsets(order);edges=[(initial[j],j)for j in order];current=initial.copy()
 # Alternative reversal pushes first through to last then repeats prefix.
 for stop in range(k-1,0,-1):
  for i in range(stop):
   a,b=order[i:i+2];old=current.copy();order[i],order[i+1]=b,a;current=offsets(order);assert all(old[j]==current[j]for j in current if j not in (a,b))
   swaps.append((a,b))
   for j in (a,b):last[j]=len(edges);edges.append((current[j],j))
 assert order==list(reversed(range(k))) and len(edges)==k*k and len(set(tuple(sorted(a))for a in swaps))==comb(k,2)
 assert all(current[j]==initial[j]^w[j] and edges[last[j]]==(current[j],j) for j in order)
 retained=[a for i,a in enumerate(edges)if i not in set(last.values())];assert len(retained)==k*(k-1) and Counter(j for x,j in retained)=={j:k-1 for j in order}
 return retained
lists=0;starts=0;repeat=0
for D in range(2,9):
 N=1<<D
 for i in range(80):
  u,v=rng.sample(range(1,N),2);w=[u,v,u^v]
  for _ in range(rng.randrange(6)):
   a=rng.randrange(1,N);w.extend([a,a])
  rng.shuffle(w);ar=diagram(w);F0=[rng.randrange(3)for s in range(N)];e={d:sum(F0[s]==F0[s^d]for s in range(N))for d in set(w)};assert (len(w)-1)*sum(e[d]for d in w)>=N
  for x in range(N):assert any(F0[x^a]==F0[x^a^w[j]]for a,j in ar);starts+=1
  lists+=1;repeat+=len(w)>3
# Exact span BFS (shortest representation), equality parity and strengthened finite rounding.
span=0;fns=0;robust=0;positive=0
for D in range(1,9):
 N=1<<D;K=D+1 if D%2==0 else D
 Fs=product(range(3),repeat=N)if D<=3 else ([rng.randrange(3) if i%2 else ((g&s).bit_count()%2 if s not in defect else 2) for s in range(N)] for i in range(40) for g,defect in [(rng.randrange(1,N),set(rng.sample(range(N),2)))])
 for A in Fs:
  e={w:sum(A[s]==A[s^w]for s in range(N))for w in range(1,N)};S0=[w for w in e if not e[w]];dist={0:0};q=deque([0]);fns+=1
  while q:
   x=q.popleft()
   for w in S0:
    j=x^w
    if j not in dist:dist[j]=dist[x]+1;q.append(j)
    else:assert (dist[j]-dist[x])%2==1
  r=len(dist).bit_length()-1
  for w,k in dist.items():
   if w and not k%2:
    assert k<=r and k*e[w]>=N and e[w]%2==0
    assert e[w]>=2*((N+2*k-1)//(2*k));span+=1
  if K>=3:
   assert all(e[w]*K*(K-1)!=N and e[w]*K*K!=N for w in e)
   L=[w for w in e if e[w]*K*(K-1)<=N];assert any(all((g&w).bit_count()%2 for w in L)for g in range(N));robust+=1;positive+=sum(e[w]>0 for w in L)
# Explicit counterexample to extending span inequality beyond span, including even chosen shadow extension.
A=(0,0,0,1,1,1,2,2);S0=[w for w in range(1,8)if all(A[s]!=A[s^w]for s in range(8))];assert S0==[4,5]
V={0,4,5,1};w=2;assert w not in V and not (4&w).bit_count()%2 and sum(A[s]==A[s^w]for s in range(8))==2
# Equality to relaxed threshold is arithmetically excluded for dyadic densities, not general real variables.
for D in range(2,1001):
 K=D+1 if D%2==0 else D
 assert K>=3 and K%2 and (1<<D)%(K*(K-1))!=0 and (1<<D)%(K*K)!=0
print(json.dumps({'source_manifest_members':M,'primary_replay':'exact','alternate_reduced_diagrams':lists,'repeated_generator_lists':repeat,'actual_start_checks':starts,'shortest_even_span_mass_checks':span,'rows_checked':fns,'robust_weak_equivalent_finite_checks':robust,'positive_low_dirs':positive,'threshold_dyadic_nonattainment_dimensions':999,'outside_span_counterexample':{'row':list(A),'S':S0,'span':sorted(V),'g':4,'w':w,'e':'1/4','rank':2}},indent=2))
