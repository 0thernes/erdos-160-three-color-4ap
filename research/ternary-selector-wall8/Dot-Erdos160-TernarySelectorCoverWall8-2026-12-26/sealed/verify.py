from pathlib import Path
from itertools import product,combinations
from collections import Counter
import json,hashlib
p=Path(__file__).resolve().parent;r=6;n=1<<r;P=lambda b,i:1+b*r+i;Q=lambda b,i:1+n*r+b*r+i
actual_lines=(p/'root.cnf').read_text().splitlines();assert actual_lines[0]=='p cnf 768 1079' and len(actual_lines)==1080;actual=Counter(tuple(sorted(map(int,l.split()[:-1])))for l in actual_lines[1:]);assert all(l.split()[-1]=='0'for l in actual_lines[1:]);E=Counter();emit=lambda *z:E.update([tuple(sorted(z))])
for b in range(n):
 for v,inds in [(P,tuple(i for i in range(r)if b>>i&1==0)),(Q,tuple(i for i in range(r)if b>>i&1))]:
  ids=[v(b,i)for i in inds]
  if ids:emit(*ids)
  for x,y in combinations(ids,2):emit(-x,-y)
cover=0
for state in product(range(3),repeat=r):
 W=[i for i,z in enumerate(state)if z==1]
 if len(W)<2:continue
 b=sum(1<<i for i,z in enumerate(state)if z==2);t=b+sum(1<<i for i in W);emit(*([P(b,i)for i in W]+[Q(t,i)for i in W]));cover+=1
assert E==actual and cover==3**r-2**r-r*2**(r-1)
print('exact selector CNF',len(actual_lines)-1,'cover constraints',cover)
a=json.loads((p/'r5-witness.json').read_text());r=5;n=1<<r;P5,Q5=a['p'],a['q'];assert len(P5)==len(Q5)==n
for b in range(n):
 assert (P5[b]==-1 if b==n-1 else 0<=P5[b]<r and not b>>P5[b]&1);assert(Q5[b]==-1 if b==0 else 0<=Q5[b]<r and b>>Q5[b]&1)
count=0
for b,t in product(range(n),repeat=2):
 if b&~t:continue
 W=b^t
 if W.bit_count()<2:continue
 assert W>>P5[b]&1 or W>>Q5[t]&1;count+=1
print('r5 exact witness cover constraints',count)
# Exact reduction checks with independent signed-sum DP for ternary coefficient column pairs.
def valid(vec):
 sums={(0,0)}
 for x,y in vec:sums={((a+k*x)%3,(b+k*y)%3)for a,b in sums for k in (1,2)}
 return (0,0)not in sums
extreme=0;patterns=[]
for zero in range(-1,8):
 root=tuple(0 if i==zero else 1 for i in range(8))
 for top in product(range(3),repeat=8):
  if top.count(0)>1 or not valid(zip(root,top)):continue
  # If top has zero but root has none, swap via full mask complement. No sign changes needed.
  a,b=(top,root)if top.count(0)>root.count(0)else(root,top)
  common=[i for i in range(8)if a[i] and b[i]]
  G=max(([i for i in common if b[i]*a[i]%3==v]for v in (1,2)),key=len)
  assert len(G)>=6
  if b.count(0):assert a.count(0)==1 and a.index(0)==b.index(0) and len(G)==6
  else:assert len(G)==7
  extreme+=1
print('normalized allowed extreme pairs',extreme)
# Canonical cases after swapping, coordinatewise sign normalization, row scaling and relabeling.
configs=[([1]*8,[2]+[1]*7,list(range(1,8))),([0]+[1]*7,[1]*8,list(range(1,8))),([0]+[1]*7,[0,2]+[1]*6,list(range(2,8)))]
def removable(vals):return len(vals)<=2 or any(len(set(vals[:j]+vals[j+1:]))<=1 for j in range(len(vals)))
ins=outs=0
for root,top,R in configs:
 for k in range(2,len(R)+1):
  for U in combinations(R,k):
   for a in product(range(3),repeat=k):
    if valid(zip((root[j]for j in U),a)):
     assert removable(list(a));ins+=1
   # At b=R\U, compare b?full top; complement includes every outside exceptional coordinate.
   C=list(U)+[i for i in range(8)if i not in R]
   for a in product(range(3),repeat=len(C)):
    if valid(zip(a,(top[j]for j in C))):
     ratio=[a[i]*top[j]%3 for i,j in enumerate(U)];assert removable(ratio);outs+=1
print('inside valid domain controls',ins,'outside valid domain controls',outs,'PASS')

