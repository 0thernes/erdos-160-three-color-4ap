from itertools import product,combinations
from pathlib import Path
from collections import Counter,defaultdict
r=Path(__file__).parent
A=[19,30,30,29,20,21,31,10,12,5,11,22,9,10,23,24,24,9,11,6,7,6,5,18,19,18,17,10,29,28,14,15]
base={(u,v,(A[u]&(u^v)).bit_count()%2,(A[v]&(u^v)).bit_count()%2)for u,v in product(range(32),repeat=2)if u&~v==0}
assert len(base)==243
# independent synchronous deletion (not FIFO algorithm of generation)
L=set(range(32));R=set(range(32));K=base.copy()
while True:
 ca=defaultdict(set);cb=defaultdict(set)
 for u,v,a,b in K:ca[u].add(a);cb[v].add(b)
 X={u for u in L if ca[u]=={0,1}};Y={v for v in R if cb[v]=={0,1}}
 if X==L and Y==R:break
 L,R=X,Y;K={e for e in K if e[0]in L and e[1]in R}
assert (len(L),len(R),len(K))==(27,30,231)
XL={u+32*v for u,v in product(L,repeat=2)}
YR={u+32*v for u,v in product(R,repeat=2)}
E={(u+32*U,v+32*V,a+2*AA,b+2*BB)for (u,v,a,b),(U,V,AA,BB)in product(K,repeat=2)}
def V(side,b,a):return 4*(side*1024+b)+a+1
D=[]
for side,S in ((0,XL),(1,YR)):
 for b in S:
  D.append(tuple(V(side,b,a)for a in range(4)))
  D.extend(tuple(-V(side,b,a)for a in c)for c in combinations(range(4),2))
D.extend((-V(0,u,a),-V(1,v,b))for u,v,a,b in E)
assert 0 in XL
D.append((-V(0,0,2),))
expected=Counter(tuple(sorted(c))for c in D)
p=r/'gluing.cnf';lines=p.read_text().splitlines()
assert lines[0]=='p cnf 8192 64765'
actual=Counter()
for line in lines[1:]:
 c=list(map(int,line.split()));assert c.pop()==0
 assert all(0<abs(a)<=8192 for a in c)
 actual[tuple(sorted(c))]+=1
assert expected==actual
assert len(E)==53361 and len(XL)==729 and len(YR)==900
# block swap symmetry exact on full core constraint edges
def sw(b):return ((b&31)<<5)|(b>>5)
def sb(a):return ((a&1)<<1)|(a>>1)
assert {sw(b)for b in XL}==XL and {sw(b)for b in YR}==YR
assert {(sw(u),sw(v),sb(a),sb(b))for u,v,a,b in E}==E
assert sw(0)==0 and sb(2)==1
print('PASS independent synchronous source/core regeneration, exact clause multiset, block-swap anchor symmetry')
print(dict(clauses=sum(actual.values()),left=len(XL),right=len(YR),edges=len(E),variables=8192))
