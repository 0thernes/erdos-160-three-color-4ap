from pathlib import Path
from itertools import product
from collections import Counter
p=Path(__file__).resolve().parent
n=32;D=5
lines=(p/'root.cnf').read_text().splitlines();assert lines[0]=='p cnf 1024 13567'
actual=Counter(tuple(sorted(map(int,x.split()[:-1])))for x in lines[1:] if x);assert all(x.split()[-1]=='0'for x in lines[1:]if x)
# Truth table gauge independent: complement each mask so F_b(0)=0; root row constant then zero.
x=lambda b,s:b*n+s+1
expect=Counter((-x(b,0),)for b in range(n));expect.update((-x(0,s),)for s in range(1,n))
def word(b,s,d,B=11):
 t=[(3 if b>>i&1 else 1)*((s>>i)&1)+(0 if b>>i&1 else 1)for i in range(d)]
 ds=[z for v in t for z in(v,3-v)];return sum(z*B**i for i,z in enumerate(ds)),sum(z*z for z in ds)
physical=0;edges=0;orbits=0
for low,high in product(range(n),repeat=2):
 if low==high or low&~high:continue
 edges+=1;w=low^high
 for s in range(n):
  corners=((high,s),(low,s),(low,s^w),(high,s^w))
  q=[word(b,t,D)for b,t in corners];assert q[0][0]!=q[1][0] and q[1][0]-q[0][0]==q[2][0]-q[1][0]==q[3][0]-q[2][0] and q[0][1]==q[3][1]>q[1][1]==q[2][1];physical+=1
  if s>s^w:continue
  orbits+=1;v=[x(*z)for z in corners]
  for bits in product(range(2),repeat=4):
   if bits[0]==bits[3]and bits[1]==bits[2]:expect[tuple(sorted(-a if b else a for a,b in zip(v,bits)))]+=1
assert actual==expect and edges==211 and orbits==3376 and physical==6752
# D4 sign-linear witness independent exact actual APs.
A=[0,15,6,13,12,9,3,10,10,3,9,12,5,6,15,8];count=0
for b,t in product(range(16),repeat=2):
 if b==t or b&~t:continue
 w=b^t
 for s in range(16):
  corners=((t,s),(b,s),(b,s^w),(t,s^w));q=[word(v,z,4)for v,z in corners]
  assert q[1][0]-q[0][0]==q[2][0]-q[1][0]==q[3][0]-q[2][0]!=0
  labels=[(a[1],(A[v]&z).bit_count()%2)for a,(v,z)in zip(q,corners)];assert len(set(labels))>=3;count+=1
assert count==1040 and A[0]==0
print('PASS direct semantic CNF multiset',len(lines)-1,'edges',edges,'orbits',orbits,'physical checks',physical,'D4 exact',count)
