from itertools import product,combinations
from collections import Counter
from pathlib import Path
import random,json,hashlib
p=Path(__file__).resolve().parent;q=p.parent/'Dot-Erdos160-TernaryQuantitativeShadowInteraction-2026-12-26';m=q/'SHA256SUMS';assert hashlib.sha256(m.read_bytes()).hexdigest()=='62586b8aaf69d6fd2def9fad3dde2508819c9443f7b607dce395005c38ff4059'
for l in m.read_text().splitlines():h,f=l.split('  ',1);assert hashlib.sha256((q/f).read_bytes()).hexdigest()==h
rng=random.Random(142160)
def diagram(W):
 k=len(W);assert k>=3 and k%2;first={};ar=[];order=list(range(k));x=0
 for j in order:first[j]=x;ar.append((x,j));x^=W[j]
 assert x==0;last={}
 for i in range(k):
  for j in range(k-1,i,-1):
   u,v=order[j-1:j+1];off=0
   for z in order[:j-1]:off^=W[z]
   last[v]=len(ar);ar.append((off,v));last[u]=len(ar);ar.append((off^W[v],u));order[j-1],order[j]=v,u
 assert order==list(reversed(range(k))) and len(last)==k
 # Final occurrence of each label comes from last swap; it has the reversed initial endpoints.
 x=0
 for j in order:
  assert ar[last[j]]==(x,j) and x==first[j]^W[j];x^=W[j]
 assert x==0 and len(set(last.values()))==k
 reduced=[v for i,v in enumerate(ar)if i not in set(last.values())];assert Counter(j for x,j in reduced)=={j:k-1 for j in range(k)};assert len(reduced)==k*(k-1)
 # Every dropped occurrence's monochromatic event is covered by its initial reversed edge.
 assert all((first[j],j)in reduced for j in range(k))
 return reduced
checks=diags=0
for D in (2,3):
 N=1<<D;W0=[W for W in combinations(range(1,N),3)if W[0]^W[1]^W[2]==0];ds=[diagram(W)for W in W0]
 for F in product(range(3),repeat=N):
  e=[sum(F[s]==F[s^w]for s in range(N))for w in range(N)]
  for W,ar in zip(W0,ds):assert 2*sum(e[w]for w in W)>=N;checks+=1
for D in range(2,9):
 n=1<<D
 for _ in range(64):
  u,v=rng.sample(range(1,n),2);W=[u,v,u^v]
  for i in range(rng.randrange(5)):w=rng.randrange(1,n);W.extend((w,w))
  rng.shuffle(W);ar=diagram(W);F=[rng.randrange(3)for _ in range(n)];e={w:sum(F[s]==F[s^w]for s in range(n))for w in W};assert (len(W)-1)*sum(e[w]for w in W)>=n
  for x in range(n):assert any(F[x^v]==F[x^v^W[j]]for v,j in ar);diags+=1
# Strict improved approximate shadow controls, including nonzero equality low directions.
robust=nonzero=0
for D in range(6,11):
 n=1<<D;K=D+1 if D%2==0 else D
 for _ in range(48):
  g=rng.randrange(1,n);F=[(g&s).bit_count()%2 for s in range(n)]
  for s in rng.sample(range(n),2):F[s]=2
  S=[]
  for w in range(1,n):
   e=sum(F[s]==F[s^w]for s in range(n))
   if e*K*(K-1)<n:S.append(w);nonzero+=e>0
  assert any(all((h&w).bit_count()%2 for w in S)for h in range(n));robust+=1
# Even-span mass corollary, exhaustive ternary tables through D3 and rich actual models.
spanchecks=0

def span_ctl(F):
 global spanchecks
 n=len(F);S=[w for w in range(1,n)if all(F[s]!=F[s^w]for s in range(n))];cur={0:0}
 # shortest length using distinct directions, BFS distance.
 frontier=[0]
 while frontier:
  x=frontier.pop(0)
  for w in S:
   y=x^w
   if y not in cur:cur[y]=cur[x]+1;frontier.append(y)
 for w,k in cur.items():
  if w and k%2==0:
   assert k>=2 and k*sum(F[s]==F[s^w]for s in range(n))>=n;spanchecks+=1
for D in range(1,4):
 for F in product(range(3),repeat=1<<D):span_ctl(F)
print(json.dumps({'triangle_all_function_checks':checks,'reduced_repeated_diagram_starts':diags,'robust_shadow_controls':robust,'nonzero_low_density_dirs':nonzero,'even_span_mass_controls':spanchecks},indent=2,sort_keys=True))
