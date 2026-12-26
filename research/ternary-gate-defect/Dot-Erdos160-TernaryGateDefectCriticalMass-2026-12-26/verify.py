from itertools import product,combinations
from collections import Counter
from pathlib import Path
from math import comb,ceil
import hashlib,csv,json
p=Path(__file__).resolve().parent;par=lambda a,s:(a&s).bit_count()%2
checks=0;two=0
for D in range(1,4):
 n=1<<D
 for E0 in range(1<<n):
  E={s for s in range(n)if E0>>s&1}
  for g in range(n):
   for c in range(2):
    F=lambda s:2 if s in E else par(g,s)^c
    for w in range(1,n):
     J={s^w for s in E};diff={s for s in range(n)if F(s)!=F(s^w)}
     if par(g,w)==0:assert diff==E^J and len(diff)<=2*len(E)
     else:assert set(range(n))-diff==E&J
     checks+=1
# All codim2 affine defect cosets through D4, arbitrary affine parity gates, every nonzero direction.
cos=0;crit=0
for D in range(2,5):
 n=1<<D
 for a,b in combinations(range(1,n),2):
  for c,d in product(range(2),repeat=2):
   E={s for s in range(n)if par(a,s)==c and par(b,s)==d};assert len(E)==n//4
   for w in range(1,n):
    J={s^w for s in E};stable=not par(a,w)and not par(b,w)
    assert (E==J if stable else not E&J)
    if not stable:
     H=E|J;assert len(H)==n//2 and any(H=={s for s in range(n)if par(g,s)==z}for g in range(1,n)for z in range(2));crit+=1
    cos+=1
# Counting heavy masks exact binomial multiplicity over rooted 5-coordinate restrictions.
count=0
for D in range(5,13):
 sets=[sum(1<<j for j in S)for S in combinations(range(D),5)]
 for k in range(1,6):
  for T in combinations(range(D),k):
   v=sum(1<<j for j in T);m=sum(v&w==v for w in sets);assert m==comb(D-k,5-k)<=comb(D-1,4);count+=1
 assert 5*comb(D,5)==D*comb(D-1,4)
# Exact prior D6 weight3 example expresses as parity gate plus affine-codimension<=2 defect.
q=p.parent/'Dot-Erdos160-WeightThreeTernarySix-2026-12-26';m=q/'SHA256SUMS';assert hashlib.sha256(m.read_bytes()).hexdigest()=='75543094810589f1fc91f05eeffe21e5ca78d7c33d267f66dd427abf84905899'
for l in m.read_text().splitlines():
 h,f=l.split('  ',1);assert hashlib.sha256((q/f).read_bytes()).hexdigest()==h
A=[tuple(map(int,l))for l in csv.reader((q/'rows.csv').open())];n=len(A);E=[];G=[]
for a,b,c,z in A:
 D={s for s in range(n)if par(a,s)^(z&1)==par(b,s)^(z>>1&1)==par(c,s)^(z>>2&1)};E.append(D);G.append(a^b^c)
# Check original labels relabeled 0?2,1?1,2?0 and exact gate failures critical mass.
for b,(a,c,d,z)in enumerate(A):
 for s in range(n):
  u=[par(v,s)^(z>>j&1)for j,v in enumerate((a,c,d))];old=sum(u)%3;new=2 if s in E[b]else sum(u)%2;assert new==2-old
miss=0;edge=0;minmass=n*2
for b,t in product(range(n),repeat=2):
 if b==t or b&~t:continue
 w=b^t;edge+=1
 if not par(G[b],w)and not par(G[t],w):
  miss+=1;assert len(E[b])+len(E[t])>=n//2;minmass=min(minmass,len(E[b])+len(E[t]));assert (E[b]^{s^w for s in E[b]})|(E[t]^{s^w for s in E[t]})==set(range(n))
print(json.dumps({'gate_defect_identity_controls':checks,'affine_codim2_coset_direction_controls':cos,'critical_hyperplane_controls':crit,'heavy_mask_multiplicity_controls':count,'weight3six_defect_size_histogram':dict(sorted(Counter(map(len,E)).items())),'weight3six_gate_missed_edges':miss,'weight3six_minimum_sum_defect_sizes_on_miss':minmass,'weight3six_edges':edge},indent=2,sort_keys=True))
