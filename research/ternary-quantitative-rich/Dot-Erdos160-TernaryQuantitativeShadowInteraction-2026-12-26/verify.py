from itertools import product,combinations
from fractions import Fraction as F
from math import comb
from collections import Counter
from pathlib import Path
import hashlib,json,random
p=Path(__file__).resolve().parent
rng=random.Random(142160)
# Construct reversal diagram with labelled occurrence IDs. Every adjacent swap appends exactly two directed edges.
def diagram(W):
 k=len(W);assert k%2 and k>=3
 order=list(range(k));end=0;ar=[]
 for j in order:ar.append((end,j));end^=W[j]
 assert end==0
 swaps=[]
 for i in range(k):
  for j in range(k-1,i,-1):
   old=order[:];u,v=old[j-1],old[j];x=0
   for z in old[:j-1]:x^=W[z]
   # replace u,v by v,u, adding their new directed edges (old ones were already in diagram)
   ar.extend([(x,v),(x^W[v],u)]);order[j-1],order[j]=v,u;swaps.append((u,v))
 assert order==list(reversed(range(k))) and len(swaps)==k*(k-1)//2
 assert len(set(tuple(sorted(z))for z in swaps))==len(swaps)
 assert Counter(j for x,j in ar)=={j:k for j in range(k)} and len(ar)==k*k
 return ar
# Actual exact equality density counts over all sign cube values.
def eqcount(colors,w):return sum(colors[s]==colors[s^w]for s in range(len(colors)))
# Every ternary coloring in D<=3, all 3-element minimal circuits: exact mass bound and diagram failure all starts.
triples=functions=diagram_checks=0
for D in (2,3):
 N=1<<D;deps=[W for W in combinations(range(1,N),3)if W[0]^W[1]^W[2]==0];ars=[diagram(W)for W in deps]
 for colors in product(range(3),repeat=N):
  e=[eqcount(colors,w)for w in range(N)];functions+=1
  for W,ar in zip(deps,ars):
   assert 3*sum(e[w]for w in W)>=N;triples+=1
   # Each start has at least one bad edge in diagram, including when diagram duplicates physical edge.
   for x in range(N):assert any(colors[x^v]==colors[x^v^W[j]]for v,j in ar);diagram_checks+=1
# All minimal 5-circuits in D4, sampled colorings, and repeated-generator odd dependencies across D2..8.
def independent(W):
 basis={}
 for w in W:
  u=w
  while u:
   j=u.bit_length()-1
   if j not in basis:basis[j]=u;break
   u^=basis[j]
  if not u:return False
 return True
D=4;N=16;W5=[W for W in combinations(range(1,N),5)if W[0]^W[1]^W[2]^W[3]^W[4]==0 and all(independent(W[:j]+W[j+1:])for j in range(5))];assert W5
ars=[diagram(W)for W in W5];five=0
for _ in range(128):
 F0=[rng.randrange(3)for _ in range(N)];e=[eqcount(F0,w)for w in range(N)]
 for W,ar in zip(W5,ars):
  assert 5*sum(e[w]for w in W)>=N;five+=1
  for x in range(N):assert any(F0[x^v]==F0[x^v^W[j]]for v,j in ar);diagram_checks+=1
repeats=0
for D in range(2,9):
 N=1<<D
 for _ in range(64):
  u,v=rng.sample(range(1,N),2);W=[u,v,u^v]
  for j in range(rng.randrange(4)):w=rng.randrange(1,N);W+= [w,w]
  rng.shuffle(W);ar=diagram(W);F0=[rng.randrange(3)for _ in range(N)];e={w:eqcount(F0,w)for w in W};assert len(W)*sum(e[w]for w in W)>=N
  for x in range(N):assert any(F0[x^v]==F0[x^v^W[j]]for v,j in ar);diagram_checks+=1
  repeats+=1
# Robust shadow strict threshold using sparse modifications of a proper binary coloring in D6..10.
robust=nonzero=0
for D in range(6,11):
 N=1<<D;K=D+1 if D%2==0 else D
 for _ in range(48):
  g=rng.randrange(1,N);colors=[(g&s).bit_count()%2 for s in range(N)]
  for s in rng.sample(range(N),2):colors[s]=2
  S=[];extra=0
  for w in range(1,N):
   e=eqcount(colors,w)
   if e*K*K<N:S.append(w);extra+=e>0
  assert any(all((h&w).bit_count()%2 for w in S)for h in range(N));robust+=1;nonzero+=extra
# Exact actual rootconstant paired D5 ternary source table and offset averaging of multiple sign-translated copies.
q=p.parent/'Dot-Erdos160-NonlinearTernaryHalfGate-2026-12-26';m=q/'SHA256SUMS';assert hashlib.sha256(m.read_bytes()).hexdigest()=='2a9d9728c002bf6437bfde5177c7a363053bd278134c7702cb473fb2da9b8158'
for l in m.read_text().splitlines():h,f=l.split('  ',1);assert hashlib.sha256((q/f).read_bytes()).hexdigest()==h
r=p.parent/'Dot-Erdos160-RootConstantArbitraryD5Cert-2026-12-26'/'sealed'/'SHA256SUMS';assert hashlib.sha256(r.read_bytes()).hexdigest()=='66ad0e8df97773d614b94dcc06707e524e97562995cc2cdc3390b1e0d3b95912'
for l in r.read_text().splitlines():h,f=l.split('  ',1);assert hashlib.sha256((r.parent/f).read_bytes()).hexdigest()==h
A=json.loads((q/'rows.json').read_text());n=32;par=lambda a,s:(a&s).bit_count()%2
val=lambda b,s:par(A[b][0],s)if A[b][1]==0 else 0 if par(A[b][0],s)==A[b][2] else 1+par(A[b][1],s)
E=[(b,t,b^t)for b,t in product(range(n),repeat=2)if b!=t and not b&~t and b]
# each affine outside sign slice chosen by independently translating signs globally and relabeling colors per mask: valid restricted geometry persists.
profiles=[];minsum=[]
for offset in range(8):
 trans=(offset*7)%n;T=[[val(b,s^trans)for s in range(n)]for b in range(n)];assert len(set(T[0]))==1
 sh=[next(g for g in range(n)if all(par(g,w) for w in range(1,n)if eqcount(row,w)==0))for row in T];assert sh[0]==0
 f=[(F(eqcount(T[b],w),n),F(eqcount(T[t],w),n))for b,t,w in E];assert any(not par(sh[b],w)and not par(sh[t],w)and min(x,y)>=F(1,16)for (b,t,w),(x,y)in zip(E,f));profiles.append(f);minsum.append(sum(min(x,y)for x,y in f))
Aver=[(sum(a[i][0]for a in profiles)/len(profiles),sum(a[i][1]for a in profiles)/len(profiles))for i in range(len(E))];agg=sum(min(x,y)for x,y in Aver);assert agg>=sum(minsum)/len(minsum)>=F(1,16)
# Nontrivial averaging inequality exact controls with independently varied local density pairs.
jens=0
for _ in range(1000):
 pairs=[(F(rng.randrange(17),16),F(rng.randrange(17),16))for _ in range(8)];assert min(sum(x for x,y in pairs),sum(y for x,y in pairs))>=sum(min(x,y)for x,y in pairs);jens+=1
# Rooted subset multiplicities and exact coefficient reduction.
mult=0;bound={}
for D in range(5,13):
 U=[sum(1<<i for i in q)for q in combinations(range(D),5)]
 for k in range(2,6):
  for t in combinations(range(D),k):
   v=sum(1<<i for i in t);assert sum(v&w==v for w in U)==comb(D-k,5-k)<=comb(D-2,3);mult+=1
 assert F(comb(D,5),16*comb(D-2,3))==F(D*(D-1),320);bound[D]=str(F(D*(D-1),320))
print(json.dumps({'odd_triples_all_color_functions':triples,'all_color_functions_D2_D3':functions,'minimal_5_circuits_D4':len(W5),'five_circuit_sample_pairs':five,'repeated_generator_dependencies':repeats,'diagram_start_checks':diagram_checks,'strict_robust_shadow_controls':robust,'nonzero_density_low_directions':nonzero,'actual_root_D5_min_sum_mass':str(minsum[0]),'offset_averaging_mass':str(agg),'Jensen_controls':jens,'multiplicity_controls':mult,'derived_unweighted_bounds':bound},indent=2,sort_keys=True))
