from itertools import product
from collections import Counter
from pathlib import Path
# Count all multiplicity vectors of coordinate membership in nonempty masks of three blocks.
def compositions(n,k):
 if k==1:yield (n,);return
 for i in range(n+1):
  for t in compositions(n-i,k-1):yield(i,)+t
layout=Counter();star=Counter()
for counts in compositions(11,7):
 widths=[sum(counts[m-1]for m in range(1,8)if m>>i&1)for i in range(3)]
 if not all(1<=w<=5 for w in widths):continue
 ex=[counts[(1<<i)-1]for i in range(3)];layout['eligible']+=1
 if min(ex)>=2:layout['exclusive-obstruction']+=1;continue
 i=min(range(3),key=lambda j:ex[j]);others=[j for j in range(3)if j!=i]
 assert ex[i]==1 and all(widths[j]==5 for j in others) and not counts[6] and not counts[((1<<others[0])|(1<<others[1]))-1]
 a,b=sorted(counts[((1<<i)|(1<<j))-1]for j in others);s=a+b;assert widths[i]==s+1
 if b<2:layout['perfect-leaf-impossible']+=1;continue
 star[s,a]+=1;layout['certificate-cases']+=1
assert set(star)=={(2,0),(3,0),(3,1),(4,0),(4,1),(4,2)};print('membership counts',dict(layout),'case multiplicities',sorted(star.items()))
# Independently verify exact 15-rectangle incidence in abstract 4 private bits and actual cut-type consequence.
rect=[(0,3,9),(0,7,10),(0,11,2),(0,15,2),(1,3,8),(1,7,10),(1,11,2),(1,15,2),(2,3,8),(2,7,8),(2,11,0),(2,15,0),(3,7,8),(3,11,0),(3,15,0)]
cc=Counter()
for l,u,z in rect:
 assert l&~u==0 and l!=u;W=l^u;cc.update(((l,z),(l,z^W),(u,z),(u,z^W)))
assert all(x%2==0 for x in cc.values()) and len(rect)%2==1
# In 2 private dims, all 3 nonzero direction cuts at a fixed root or top cannot be odd for every sign.
for row in product(range(2),repeat=4):assert any(row[s]==row[s^w]for s in range(4)for w in range(1,4))
print('rectangle and two-bit endpoint controls PASS')
