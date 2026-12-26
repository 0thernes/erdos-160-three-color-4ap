from itertools import product
from pathlib import Path
from collections import Counter
import hashlib,json
p=Path(__file__).resolve().parent
m=p.parent/'Dot-Erdos160-RootConstantArbitraryD5Cert-2026-12-26'/'sealed'/'SHA256SUMS';assert hashlib.sha256(m.read_bytes()).hexdigest()=='66ad0e8df97773d614b94dcc06707e524e97562995cc2cdc3390b1e0d3b95912'
for l in m.read_text().splitlines():
 h,f=l.split('  ',1);assert hashlib.sha256((m.parent/f).read_bytes()).hexdigest()==h
reps=[(1,0),(0,1),(1,1),(1,2)]
def classify(vec):
 c=Counter();
 for a,b in vec:
  if a==b==0:continue
  k=0 if b==0 else 1 if a==0 else 2 if a==b else 3;c[k]+=1
 N=sum(c.values());M=max(c.values(),default=0)
 return N in(1,2,4)if M<=1 else N-M==1
def exact(vec):
 S={(0,0)}
 for a,b in vec:S={((x+z*a)%3,(y+z*b)%3)for x,y in S for z in(1,2)}
 return (0,0)not in S
# Every possible multiset of zero and 4 projective types through length12; scalar sign absorbs orientation.
def compositions(N,k):
 if k==1:yield(N,);return
 for a in range(N+1):
  for t in compositions(N-a,k-1):yield(a,)+t
mult=0
for N in range(13):
 for cnt in compositions(N,5):
  v=[(0,0)]*cnt[0]+[r for r,c in zip(reps,cnt[1:])for _ in range(c)];assert classify(v)==exact(v);mult+=1
# Check arbitrary scalar choices explicitly over short ordered sequences.
seq=0
allvec=list(product(range(3),repeat=2))
for N in range(5):
 for v in product(allvec,repeat=N):assert classify(v)==exact(v);seq+=1
# Root-constant dimension4 explicit support witness, exact physical APs.
A=[0,5,11,6,14,9,13,10,9,10,7,12,5,6,2,1];assert all((A[b]&b).bit_count()==1 for b in range(1,16));assert A[0]==0
lab=lambda b,s:(A[b]&s).bit_count()%3
word=lambda b,s,d:sum(v*11**(2*j+k)for j in range(d)for k,v in enumerate((3*(s>>j&1)if b>>j&1 else 1+(s>>j&1),3-(3*(s>>j&1)if b>>j&1 else 1+(s>>j&1)))))
aps=0;edges=0
for b,t in product(range(16),repeat=2):
 if b==t or b&~t:continue
 W=b^t;assert (A[b]&W).bit_count()==1 or (A[t]&W).bit_count()==1;edges+=1
 for s in range(16):
  x,y,z,r=[word(v,u,4)for v,u in ((t,s),(b,s),(b,s^W),(t,s^W))];assert y-x==z-y==r-z!=0;assert lab(b,s)!=lab(b,s^W)or lab(t,s)!=lab(t,s^W);aps+=1
assert edges==65 and aps==1040
# All root coefficient vectors at D10 (59049), construct 5 disjoint groups with offset, check cancellation and rank-free pullback.
groups=0;min_groups=10
for a in product(range(3),repeat=10):
 z=[i for i,c in enumerate(a)if c==0];nz=[i for i,c in enumerate(a)if c];G=[(j,)for j in z]+[tuple(nz[j:j+2])for j in range(0,len(nz)-1,2)];assert len(G)>=5;min_groups=min(min_groups,len(G));offset=0
 for g in G:
  if len(g)==2 and a[g[0]]==a[g[1]]:offset|=1<<g[1]
  assert sum((1-2*(offset>>j&1))*a[j]for j in g)%3==0
 assert len(set(j for g in G for j in g))==sum(map(len,G));groups+=1
# Every pattern with nonzero fixed reference coefficients: classification iff constant except outlier for length>=3.
ref=0
for N in range(1,10):
 for a in product(range(3),repeat=N):
  m=max(Counter(a).values());want=True if N==1 else len(set(a))==2 if N==2 else m==N-1
  assert classify([(1,z)for z in a])==want;ref+=1
print(json.dumps({'projective_multisets_through12':mult,'actual_scalar_ordered_sequences_through4':seq,'root_constant_D4_mask_edges':edges,'D4_actual_APs':aps,'all_D10_root_coeff_vectors':groups,'min_disjoint_root_constant_groups':min_groups,'fixed_reference_line_cases':ref,'root_constant_capacity':4,'arbitrary_sign_additive_dimension_upper':9},indent=2,sort_keys=True))
