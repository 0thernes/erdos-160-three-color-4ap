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
T={6:[(7,7),(11,4),(15,4),(19,4),(23,4)],8:[(9,9),(15,6),(21,6),(25,4),(29,4)],9:[(10,10),(16,6),(22,6),(28,6),(32,4)],12:[(13,13),(21,8),(29,8),(35,6),(41,6)],13:[(14,14),(22,8),(30,8),(37,6),(43,6)]}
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
def check_budget(D,x,y,rows):
 assert 2*x+4*y==1
 hist=Counter()
 for l,u,s in rect:
  w=(l^u).bit_count()*y
  for p in (x+(4-l.bit_count())*y,x+u.bit_count()*y):hist[max(w/p,1-w/p),p]+=1
 assert hist==Counter({(a,p):mult for a,p,mult,R in rows})
 budget=4*(1-y)**D
 for a,p,mult,R in rows:
  hi=a**(R+1);budget+=mult*(hi+(1-hi)*bin_tail(D,T[R][-1][0],p))
 assert budget<1
 print('D',D,'exact union upper',budget,'positive slack',1-budget,'decimal',float(budget))
rows=[(F(25,41),F(41,50),2,12),(F(16,25),F(1,2),2,6),(F(24,41),F(41,50),4,12),(F(8,11),F(33,50),4,9),(F(32,41),F(41,50),2,13),(F(25,33),F(33,50),4,9),(F(17,25),F(1,2),4,6),(F(17,33),F(33,50),8,8)]
check_budget(63,F(9,50),F(4,25),rows)
check_budget(64,F(1,6),F(1,6),[(F(3,4),F(2,3),8,9),(F(1,2),F(2,3),8,8),(F(3,5),F(5,6),6,13),(F(2,3),F(1,2),6,6),(F(4,5),F(5,6),2,13)])
# Exhaust all pairs of affine Boolean derivatives in up to six signs; check key stronger event.
controls=0
for d in range(1,7):
 vals=range(1<<d)
 for A,B,a,b in product(vals,vals,range(2),range(2)):
  f=lambda s: ((A&s).bit_count()%2)^a
  g=lambda s: ((B&s).bit_count()%2)^b
  if all(f(s)or g(s)for s in vals) and any(f(s)==g(s)for s in vals):assert (A==0 and a==1)or(B==0 and b==1)
  controls+=1
print('affine pair controls',controls)
# actual pullback verification lower/upper complement for a small disjoint group partition.
# group maps may differ in cardinalities; ABBA and exact lifted AP are invariant.
G=[3,4,24,32,192];n=32;D=9;total=sum(G)
def lift(x):return sum(G[i]for i in range(5)if x>>i&1)
def word(b,s):
 t=[3*((s>>i)&1)if b>>i&1 else 1+((s>>i)&1)for i in range(D)]
 dig=[x for w in t for x in(w,3-w)]
 return sum(x*8**i for i,x in enumerate(dig)),sum(x*x for x in dig)
checks=0
for side in (0,1):
 base=256 if side==0 else total|256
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
src=Path(__file__).resolve().parent.parent/'Dot-Erdos160-RootConstantQuadraticD5Cert-2026-12-26'/'sealed'/'SHA256SUMS'
if src.exists():
 assert hashlib.sha256(src.read_bytes()).hexdigest()=='c7b086709b528993717133a090f379d5fbd66389f2ecc4ce44b620e24fa29427'
 for line in src.read_text().splitlines():
  sha,name=line.split('  ',1);assert hashlib.sha256((src.parent/name).read_bytes()).hexdigest()==sha
 print('root-constant source manifest and all ten source members exact')
else:print('source certificate not locally adjacent; separately verify pinned artifact')
print('group pullbacks',checks,'D63/D64 thresholds exact')
print('PASS exact arithmetic checks; theorem scope requires certified root-constant D5 premise')
