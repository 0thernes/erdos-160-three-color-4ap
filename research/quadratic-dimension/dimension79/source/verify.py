from itertools import product
from fractions import Fraction as F
from math import comb
from collections import Counter
from pathlib import Path
import hashlib
rect=[(0,3,9),(0,7,10),(0,11,2),(0,15,2),(1,3,8),(1,7,10),(1,11,2),(1,15,2),(2,3,8),(2,7,8),(2,11,0),(2,15,0),(3,7,8),(3,11,0),(3,15,0)]
corn=Counter();pairs=Counter()
for l,u,s in rect:
 w=l^u;assert l&~u==0 and w
 corn.update(((l,s),(l,s^w),(u,s),(u,s^w)))
 for denom in (5-l.bit_count(),1+u.bit_count()):
  pcut=F(w.bit_count(),denom);psize=F(denom,6)
  pairs[max(pcut,1-pcut),psize]+=1
assert all(x%2==0 for x in corn.values())
T={
7:[(8,8),(14,6),(18,4),(22,4),(26,4),(30,4)],
9:[(10,10),(16,6),(22,6),(28,6),(32,4),(36,4)],
11:[(12,12),(20,8),(26,6),(32,6),(38,6),(44,6)],
14:[(15,15),(25,10),(33,8),(41,8),(47,6),(53,6)],
15:[(16,16),(26,10),(34,8),(42,8),(50,8),(58,8)]}
rows=[(F(3,4),F(2,3),8,11),(F(1,2),F(2,3),8,9),(F(3,5),F(5,6),6,14),(F(2,3),F(1,2),6,7),(F(4,5),F(5,6),2,15)]
assert pairs==Counter({(a,p):mult for a,p,mult,R in rows})
for R,seq in T.items():
 prev=0
 for j,(m,g)in enumerate(seq):
  assert m-g>=prev
  if j==0:assert m>=R+1 and g>=R+1
  else:assert g%2==0 and sum(comb(m,k)for k in range(g//2+1))>2**R
  prev=m
def bin_tail(D,m,p):
 a,b=p.numerator,p.denominator
 return F(sum(comb(D,k)*a**k*(b-a)**(D-k)for k in range(min(m,D+1))),b**D)
budget=4*F(5,6)**79
for a,p,mult,R in rows:budget+=mult*(a**R+bin_tail(79,T[R][-1][0],p))
assert budget<1
print('D79 exact union upper',budget,'positive slack',1-budget,'decimal',float(budget))
# simpler endpoint-specific rank+1-only table at D121
rows121=[(F(3,4),F(2,3),8,10),(F(1,2),F(2,3),8,9),(F(3,5),F(5,6),6,13),(F(2,3),F(1,2),6,7),(F(4,5),F(5,6),2,14)]
assert 4*F(5,6)**121+sum(mult*(a**R+bin_tail(121,6*(R+1),p))for a,p,mult,R in rows121)<1
assert 4*F(5,6)**163+sum(mult*a**10 for a,p,mult,R in rows)+30*bin_tail(163,66,F(1,2))<1
assert 1-4*F(5,6)**1000-30*F(4,5)**20>F(16,25)
assert bin_tail(1000,126,F(1,6))<F(8,375)
# actual pullback verification lower/upper complement for a small disjoint group partition.
# group maps may differ in cardinalities; ABBA and exact lifted AP are invariant.
G=[3,4,24];n=8;D=6;total=sum(G)
def lift(x):return sum(G[i]for i in range(3)if x>>i&1)
def word(b,s):
 t=[3*((s>>i)&1)if b>>i&1 else 1+((s>>i)&1)for i in range(D)]
 dig=[x for w in t for x in(w,3-w)]
 return sum(x*8**i for i,x in enumerate(dig)),sum(x*x for x in dig)
checks=0
for side in (0,1):
 base=32 if side==0 else total|32
 for b,bp in product(range(n),repeat=2):
  if b==bp or b&~bp:continue
  lo=base^lift(b);hi=base^lift(bp)
  if side:lo,hi=hi,lo
  W=lo^hi;assert W and lo&~hi==0 and W==lift(b^bp)
  for s in range(n):
   S=lift(s);p=[word(x,y)for x,y in ((hi,S),(lo,S),(lo,S^W),(hi,S^W))]
   assert p[0][0]!=p[1][0] and p[1][0]-p[0][0]==p[2][0]-p[1][0]==p[3][0]-p[2][0]
   assert p[0][1]==p[3][1]>p[1][1]==p[2][1];checks+=1
# Source certificate manifest exact byte pin in local workspace (portable proof note can run without source by explicit flag).
src=Path(__file__).resolve().parent.parent/'Dot-Erdos160-RootConstantQuadraticCert-2026-12-26'/'sealed'/'SHA256SUMS'
if src.exists():
 assert hashlib.sha256(src.read_bytes()).hexdigest()=='e7c5f40149670094aaf95b0fff268fef0376e8c222f9fe1708a37f35ef83bfa0'
 print('root-constant source manifest exact')
else:print('source certificate not locally adjacent; separately verify pinned artifact')
print('group pullbacks',checks,'all four thresholds exact')
print('PASS exact arithmetic checks; theorem scope requires certified root-constant D6 premise')
