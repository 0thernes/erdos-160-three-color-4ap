from fractions import Fraction as F
from math import comb
from itertools import product,combinations
from pathlib import Path
import hashlib,random
D=45;delta=F(1,2);rows=[]
for m in [4,4,6,10]:
 q=2**m;k=int(q*delta);h=q*delta-k;delta=(comb(k,2)+k*h)/comb(q,2);rows.append((k,h,delta))
assert rows==[(8,F(0),F(7,30)),(3,F(11,15),F(13,300)),(2,F(58,75),F(191,151200)),(1,F(1387,4725),F(1387,2474841600))]
assert delta*2**21==F(5681152,4833675)>1;print('density rows',rows,'suffix count lower',delta*2**21)
checks=0
for q in range(2,65):
 for k,n in product(range(q+1),repeat=2):assert comb(n,2)>=comb(k,2)+k*(n-k);checks+=1
# independently choose actual common suffix pairs for random dense small sets.
rng=random.Random(142160);box=0
for q,M in [(4,9),(8,13),(16,31)]:
 for _ in range(80):
  S={(x,y)for x in range(q)for y in range(M)if rng.randrange(2)};delta=F(len(S),q*M);k=int(q*delta);h=q*delta-k;lb=(comb(k,2)+k*h)/comb(q,2)
  best=max(sum((a,y)in S and (b,y)in S for y in range(M))for a,b in combinations(range(q),2));assert F(best,M)>=lb;box+=1
# Actual 5-group pullbacks with fixed sign offsets (nonzero arbitrary common x0 and mixed directions).
G=[3,4,24,32,192];n=32;d=9
phi=lambda c:sum(G[i]for i in range(5)if c>>i&1)
def word(b,s):
 t=[3*((s>>i)&1)if b>>i&1 else 1+((s>>i)&1)for i in range(d)]
 dig=[x for w in t for x in(w,3-w)];return sum(x*11**i for i,x in enumerate(dig)),sum(x*x for x in dig)
count=0
for x0 in [0,17,123,255,341,511]:
 for c,t in product(range(n),repeat=2):
  if c==t or c&~t:continue
  b,bp=phi(c),phi(t);W=phi(c^t);assert bp^b==W and b&~bp==0
  for s in range(n):
   S=x0^phi(s);q=[word(v,z)for v,z in ((bp,S),(b,S),(b,S^W),(bp,S^W))]
   assert q[0][0]!=q[1][0] and q[1][0]-q[0][0]==q[2][0]-q[1][0]==q[3][0]-q[2][0];assert q[0][1]==q[3][1]>q[1][1]==q[2][1];count+=1
assert count==40512
src=Path(__file__).resolve().parent.parent/'Dot-Erdos160-RootConstantArbitraryD5Cert-2026-12-26'/'sealed'/'SHA256SUMS'
if src.exists():
 assert hashlib.sha256(src.read_bytes()).hexdigest()=='66ad0e8df97773d614b94dcc06707e524e97562995cc2cdc3390b1e0d3b95912'
 for line in src.read_text().splitlines():
  sha,name=line.split('  ',1);assert hashlib.sha256((src.parent/name).read_bytes()).hexdigest()==sha
 print('source manifest and all source bytes exact')
else:print('source certificate not adjacent; separately verify pinned artifact')
print('convex integer controls',checks,'box averaging',box,'actual affine-offset five-group APs',count,'PASS')
