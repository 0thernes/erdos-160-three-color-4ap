from itertools import product,combinations
from collections import Counter,defaultdict
from fractions import Fraction as F
rect=[(0,3,9),(0,7,10),(0,11,2),(0,15,2),(1,3,8),(1,7,10),(1,11,2),(1,15,2),(2,3,8),(2,7,8),(2,11,0),(2,15,0),(3,7,8),(3,11,0),(3,15,0)]
corn=Counter()
for b,bp,s in rect:
 w=b^bp;assert b&~bp==0 and w
 corn.update(((b,s),(b,s^w),(bp,s),(bp,s^w)))
assert sorted(b^bp for b,bp,s in rect)==list(range(1,16))and all(x%2==0 for x in corn.values())
# scalar row homogeneous classification D=3. Each a_i independent of own bit,
# encode arbitrary table on remaining two bits, 4 entries x3.
d=3;n=1<<d
def a_eval(rows,i,b):
 idx=sum(((b>>j)&1)<<k for k,j in enumerate(x for x in range(d)if x!=i))
 return (rows[i]>>idx)&1
valid=0
for rows in product(range(16),repeat=d):
 if any(sum(a_eval(rows,i,b)^a_eval(rows,i,bp)for i in range(d)if ((b^bp)>>i)&1)%2 for b,bp in product(range(n),repeat=2)if b&~bp==0):continue
 valid+=1
 vals=[[a_eval(rows,i,b)for b in range(n)]for i in range(d)]
 for row in vals:
  for j in range(d):
   for b in range(n):
    if b>>j&1:row[b]^=row[b^(1<<j)]
  assert all(not row[b]for b in range(n)if b.bit_count()>1)
 assert all(vals[i][1<<i]==0 for i in range(d))
 assert all(vals[i][1<<j]==vals[j][1<<i]for i,j in product(range(d),repeat=2))
assert valid==2**(d+d*(d-1)//2)==64
# cubic cancellation and alternating polar generation on D=4
d=4;n=1<<d;tri=list(combinations(range(d),3))
cub=0
for code in range(1<<len(tri)):
 active=[set(T)for j,T in enumerate(tri)if code>>j&1]
 def B(b,i,j):
  return 0 if i==j else sum((b>>next(iter(T-{i,j})))&1 for T in active if {i,j}<=T)%2
 def Q(b,w):return sum(B(b,i,j)*((w>>i)&1)*((w>>j)&1)for i,j in combinations(range(d),2))%2
 for b,w in product(range(n),repeat=2):
  assert all((sum((B(b,i,j)^B(b^w,i,j))*((w>>j)&1)for j in range(d))%2)==0 for i in range(d))
  assert Q(b,w)^Q(b^w,w)==sum(all(w>>i&1 for i in T)for T in active)%2
  cub+=1
 assert sum(sum(all(w>>i&1 for i in T)for T in active)%2 for w in range(n))%2==0
# exact all small iid category conditionals, edges separately.
cond=0;d=3
for l,u,s in rect:
 low=defaultdict(Counter);high=defaultdict(Counter);W=l^u
 for cats in product(range(6),repeat=d):
  b=bp=w=0
  for i,c in enumerate(cats): # 0=A,1=C,2..5=U
   if c==0 or (c>=2 and (l>>(c-2))&1):b|=1<<i
   if c==0 or (c>=2 and (u>>(c-2))&1):bp|=1<<i
   if c>=2 and (W>>(c-2))&1:w|=1<<i
  low[b][w]+=1;high[bp][w]+=1
 for counts,side,p in ((low,0,F(W.bit_count(),5-l.bit_count())),(high,1,F(W.bit_count(),1+u.bit_count()))):
  assert F(1,5)<=p<=F(4,5)
  for b,C in counts.items():
   allowed=b if side else ((1<<d)-1)^b;h=allowed.bit_count();N=sum(C.values())
   w=allowed
   while True:
    assert F(C[w],N)==p**w.bit_count()*(1-p)**(h-w.bit_count())
    cond+=1
    if not w:break
    w=(w-1)&allowed
# all alternating matrices D=3 and 4, restricted ranks and null probability
def rank(cols):
 basis={}
 for x in cols:
  while x:
   k=x.bit_length()-1
   if k not in basis:basis[k]=x;break
   x^=basis[k]
 return len(basis)
rc=0
for d in (3,4):
 for code in range(1<<(d*(d-1)//2)):
  cols=[0]*d
  for j,(a,b)in enumerate(combinations(range(d),2)):
   if code>>j&1:cols[a]|=1<<b;cols[b]|=1<<a
  assert rank(cols)%2==0
  for mask in range(1<<d):
   cols2=[cols[i]for i in range(d)if mask>>i&1];rr=rank(cols2)
   for p in (F(1,5),F(1,2),F(4,5)):
    z=F(0)
    for w in range(1<<len(cols2)):
     x=0
     for j,c in enumerate(cols2):
      if w>>j&1:x^=c
     if x==0:z+=p**w.bit_count()*(1-p)**(len(cols2)-w.bit_count())
    assert z<=F(4,5)**rr;rc+=1
assert 1-4*F(5,6)**32-30*F(4,5)**20>F(16,25)
print(dict(scalar_compatible_rows=valid,rectangle_corners=len(corn),cubic_checks=cub,conditional_counts=cond,rank_probability_cases=rc))
print('PASS exact controls; no arbitrary label bound')
