from pathlib import Path
from itertools import combinations,product
from collections import Counter
from math import comb,ceil
import hashlib,json,csv,subprocess,sys,random
P=Path(__file__).resolve().parent;R=P.parent;S=R/'Dot-Erdos160-TernaryGateDefectCriticalMass-2026-12-26';W=R/'Dot-Erdos160-WeightThreeTernarySix-2026-12-26'
def check(p,h):
 f=p/'SHA256SUMS';assert hashlib.sha256(f.read_bytes()).hexdigest()==h
 L=f.read_text().splitlines()
 for l in L:
  x,y=l.split(maxsplit=1);assert hashlib.sha256((p/y.strip()).read_bytes()).hexdigest()==x
 return len(L)
M=[check(S,'5ad150acdf52664ccfc4b2f5e198b84908bdd755960e294e2e9c42d58f254a33'),check(W,'75543094810589f1fc91f05eeffe21e5ca78d7c33d267f66dd427abf84905899'),check(R/'Dot-Erdos160-RootConstantArbitraryD5Cert-2026-12-26'/'sealed','66ad0e8df97773d614b94dcc06707e524e97562995cc2cdc3390b1e0d3b95912'),check(R/'Dot-Erdos160-RootConstantArbitraryD5Cert-IndependentReview-2026-12-26','6adf8d1974a776db4989ffd1bfac5c1b9a4b432392af852335410671e330ba4e')]
assert json.loads(subprocess.check_output([sys.executable,str(S/'verify.py')]))==json.loads((S/'RESULT.json').read_text())
par=lambda a,s:(a&s).bit_count()&1
rng=random.Random(36045)
def cut_actual(E,g,o,w,n):
 lab=[2 if E>>s&1 else par(g,s)^o for s in range(n)]
 return sum((lab[s]!=lab[s^w])<<s for s in range(n))
def translate(E,w,n):return sum(((E>>s)&1)<<(s^w) for s in range(n))
checks=0;miss=0;boundary=0;small_reject=0
for d in range(1,6):
 n=1<<d;full=(1<<n)-1
 defects=list(range(1<<n)) if d<=3 else [rng.getrandbits(n) for i in range(800)]
 for E in defects:
  for w in range(1,n):
   J=translate(E,w,n)
   for g in range(n):
    # both parity offsets, actual label values.
    for o in (0,1):
     expected=(full^(E&J)) if par(g,w) else E^J
     assert cut_actual(E,g,o,w,n)==expected
     checks+=1
 if d>=2:
  # Independent quarter or subquarter gate-even pairs, actual label cuts.
  for w in range(1,n):
   for _ in range(100):
    a,b=rng.choice([g for g in range(n) if not par(g,w)]),rng.choice([g for g in range(n) if not par(g,w)])
    k,l=rng.randrange(n//4+1),rng.randrange(n//4+1)
    E=sum(1<<s for s in rng.sample(range(n),k));G=sum(1<<s for s in rng.sample(range(n),l))
    U=cut_actual(E,a,0,w,n);V=cut_actual(G,b,1,w,n);ok=U|V==full
    if k+l<n//2:assert not ok;small_reject+=1
    if k==l==n//4:
     crit=(U.bit_count()==V.bit_count()==n//2 and not U&V and not E&translate(E,w,n) and not G&translate(G,w,n));assert crit==ok;boundary+=1
     if ok:miss+=1
# Exact boundary local example at D2, zero gates, w=1, distinct quarter cosets supporting complementary halves.
assert cut_actual(1,0,0,1,4)==3 and cut_actual(4,0,0,1,4)==12
# Independent codim2 quotient: normal for nonstable must lie in span(a,b) and annihilate w.
cos=0;complements=0;distinct=0
for d in range(2,6):
 n=1<<d;full=(1<<n)-1
 for a,b in combinations(range(1,n),2):
  for c,e in product(range(2),repeat=2):
   E=sum(1<<s for s in range(n) if (par(a,s),par(b,s))==(c,e));assert E.bit_count()==n//4
   for w in range(1,n):
    J=translate(E,w,n);v=(par(a,w),par(b,w))
    if v==(0,0):assert E==J
    else:
     m,z=(a,c) if v[0]==0 else (b,e) if v[1]==0 else (a^b,c^e)
     H=sum(1<<s for s in range(n) if par(m,s)==z);assert E|J==H and not E&J and H.bit_count()==n//2
     opp=sum(1<<s for s in range(n) if par(m,s)!=z);assert H|opp==full and H&opp==0;complements+=1
    cos+=1
 for a,b in combinations(range(1,n),2):
  for c,e in product(range(2),repeat=2):
   H={s for s in range(n) if par(a,s)==c};I={s for s in range(n) if par(b,s)==e};assert len(H&I)==n//4 and len(H|I)==3*n//4;distinct+=1
# Full actual D6 data: independent relabel, all sign pairs, actual parity misses and mass.
A=[tuple(map(int,r)) for r in csv.reader((W/'rows.csv').open())];E=[];G=[];L=[]
for a,b,c,z in A:
 labs=[];defect=0
 for s in range(64):
  u=(par(a,s),par(b,s),par(c,s));bits=[x^(z>>i&1) for i,x in enumerate(u)];old=sum(bits)%3
  g=par(a^b^c,s)^(z.bit_count()&1);new=2 if bits[0]==bits[1]==bits[2] else g
  assert new==2-old;labs.append(new);defect|=(new==2)<<s
 E.append(defect);G.append(a^b^c);L.append(labs)
actual=Counter();allpairs=0
for b,t in product(range(64),repeat=2):
 if b==t or b&t!=b:continue
 w=b^t
 for s in range(64):assert L[b][s]!=L[b][s^w] or L[t][s]!=L[t][s^w];allpairs+=1
 if not par(G[b],w) and not par(G[t],w):
  e,f=E[b],E[t];u=e^translate(e,w,64);v=f^translate(f,w,64);assert u|v==(1<<64)-1 and e.bit_count()+f.bit_count()>=32
  actual[(e.bit_count(),f.bit_count(),(u&v).bit_count())]+=1
assert sum(actual.values())==30 and min(a+b for a,b,_ in actual)==32 and allpairs==42560
# Stronger pure incidence lower bound D-4: any heavy set family must cover every 5-subset by containment.
# Independent controls establish sharpness only at abstract set-cover layer, not mathematical table realization.
rep_checks=0;sharp=[]
for D in range(5,15):
 sets=[sum(1<<j for j in S) for S in combinations(range(D),5)]
 # D-4 singleton family hits all 5-subsets; deleting one makes a missing 5-set.
 heavy=[1<<i for i in range(D-4)];assert all(any(b&u==b for b in heavy) for u in sets);assert any(not any(b&u==b for b in heavy[:-1]) for u in sets);sharp.append(D-4)
 for _ in range(100):
  H=[]
  for _ in range(rng.randrange(max(1,D-4))):
   b=sum(1<<i for i in rng.sample(range(D),rng.randrange(1,6)));H.append(b)
  T=0
  for b in H:T|=b&-b
  available=[i for i in range(D) if not T>>i&1];assert len(available)>=5
  missing=sum(1<<i for i in available[:5]);assert all(b&missing!=b for b in H);rep_checks+=1
print(json.dumps({'source_manifest_members':M,'original_replay':'exact','arbitrary_defect_truth_controls':checks,'strict_subquarter_rejections':small_reject,'quarter_pair_controls':boundary,'quarter_valid_pairs':miss,'codim2_coset_direction_controls':cos,'nonstable_complement_controls':complements,'distinct_normal_intersections':distinct,'actual_D6_defect_histogram':dict(Counter(e.bit_count()for e in E)),'actual_D6_miss_mass_and_cut_overlap':{str(k):v for k,v in sorted(actual.items())},'actual_D6_sign_orientations':allpairs,'stronger_heavy_mask_representative_controls':rep_checks,'abstract_cover_sharp_D5_D14':sharp},indent=2))
