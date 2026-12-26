from pathlib import Path
from itertools import product
from collections import Counter
import json,random
p=Path(__file__).resolve().parent
par=lambda a,s:(a&s).bit_count()%2
# Normalized rows (a,h,c): h=0 is constant/linear binary; genuine ternary a,h independent.
def normalized(a,h,c):return h==0 or(a!=0 and a!=h)
def F(row,s):
 a,h,c=row
 if h==0:return par(a,s)
 return 0 if par(a,s)==c else 1+par(h,s)
def edge(x,y,W):
 a,h,c=x;b,k,d=y
 return bool(par(a,W)or par(b,W)or(a==b and c!=d and par(h,W)and par(k,W)))
def full(x,y,W,D):return all(F(x,s)!=F(x,s^W)or F(y,s)!=F(y,s^W)for s in range(1<<D))
checks=0;types=Counter()
for D in range(1,4):
 N=1<<D;rows=[(a,h,c)for a,h,c in product(range(N),range(N),range(2))if normalized(a,h,c)]
 for x,y in product(rows,repeat=2):
  for W in range(1,N):assert edge(x,y,W)==full(x,y,W,D);checks+=1
 # Independent cut-type check including degenerate binary rows.
 for x in rows:
  for W in range(1,N):
   a,h,c=x;zeros={s for s in range(N)if F(x,s)==F(x,s^W)}
   expected=set()if par(a,W)else set(range(N))if not par(h,W)else {s for s in range(N)if par(a,s)==c}
   assert zeros==expected;types['always' if not zeros else 'never' if len(zeros)==N else 'conditional']+=1
# finite exact linearization control: arbitrary split-half truth function and all translation directions.
# If a nonempty set of required directions flips every point, it has a linear solution.
lin=0
for D in range(1,4):
 N=1<<D
 for a in range(1,N):
  for c in range(2):
   half=[s for s in range(N)if par(a,s)!=c];K=[w for w in range(1,N)if not par(a,w)];idx={s:i for i,s in enumerate(half)}
   for bits in range(1<<len(half)):
    required=[w for w in K if all(((bits>>idx[s])^(bits>>idx[s^w]))&1 for s in half)]
    assert any(all(par(h,w)for w in required)for h in range(N));lin+=1
# Actual D5 constant-root witness, check all signs and proper physical APs.
A=[tuple(x)for x in json.loads((p/'rows.json').read_text())];D=5;N=1<<D;assert len(A)==N and all(normalized(*x)for x in A)and len({F(A[0],s)for s in range(N)})==1
word=lambda b,s:sum(v*11**(2*j+k)for j in range(D)for k,v in enumerate((3*(s>>j&1)if b>>j&1 else 1+(s>>j&1),3-(3*(s>>j&1)if b>>j&1 else 1+(s>>j&1)))))
aps=0;edges=0;special=0
for b,t in product(range(N),repeat=2):
 if b==t or b&~t:continue
 w=b^t;assert edge(A[b],A[t],w);edges+=1
 if not par(A[b][0],w)and not par(A[t][0],w):special+=1
 for s in range(N):
  x,y,z,u=[word(mask,sign)for mask,sign in ((t,s),(b,s),(b,s^w),(t,s^w))];assert y-x==z-y==u-z!=0;assert F(A[b],s)!=F(A[b],s^w)or F(A[t],s)!=F(A[t],s^w);aps+=1
assert edges==211 and aps==6752 and special>0
nonadd=[]
for b in range(N):
 for i,j in product(range(D),repeat=2):
  if i>=j:continue
  if (F(A[b],(1<<i)|(1<<j))-F(A[b],1<<i)-F(A[b],1<<j)+F(A[b],0))%3:nonadd.append((b,i,j));break
assert nonadd
out={'exact_edge_truth_controls':checks,'cut_type_controls':dict(types),'nonlinear_split_linearization_controls':lin,'mask_rows':N,'proper_edges':edges,'conditional_only_edges':special,'actual_proper_APs':aps,'constant_root_labels':sorted({F(A[0],s)for s in range(N)}),'three_label_rows':sum(len({F(x,s)for s in range(N)})==3 for x in A),'nonadditive_witness':nonadd[0]}
print(json.dumps(out,indent=2,sort_keys=True))
