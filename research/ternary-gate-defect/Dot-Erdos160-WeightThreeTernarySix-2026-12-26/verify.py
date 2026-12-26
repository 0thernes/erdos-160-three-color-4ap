from pathlib import Path
from itertools import product
from collections import Counter
import csv,json,random
p=Path(__file__).resolve().parent
par=lambda a,s:(a&s).bit_count()%2
F=lambda q,s:sum(par(q[i],s)^(q[3]>>i&1)for i in range(3))%3

def eq(q,W):
 a=q[:3];z=q[3];idx=[i for i in range(3)if par(a[i],W)]
 if len(idx)==0:return []
 if len(idx)==1:return None
 if len(idx)==2:
  i,j=idx;return [(a[i]^a[j],1^(z>>i&1)^(z>>j&1))]
 return [(a[0]^a[j],(z&1)^(z>>j&1))for j in(1,2)]
def satisfy(E,s):return E is not None and all(par(a,s)==b for a,b in E)
def consistent(E):
 piv={}
 for a,b in E:
  while a:
   i=a.bit_length()-1
   if i not in piv:piv[i]=(a,b);break
   c,d=piv[i];a^=c;b^=d
  if not a and b:return False
 return True
def valid(q,t,w):
 E=eq(q,w);G=eq(t,w);return E is None or G is None or not consistent(E+G)
# Exhaust single-row equality truth conditions with arbitrary dependent/degenerate forms and affine offsets.
controls=0;pair=0;rng=random.Random(142160)
for D in range(1,4):
 N=1<<D;rows=list(product(range(N),range(N),range(N),range(8)))
 for q in rows:
  for w in range(1,N):
   E=eq(q,w);assert all(satisfy(E,s)==(F(q,s)==F(q,s^w))for s in range(N));controls+=1
 for _ in range(16000):
  a,b=rng.choice(rows),rng.choice(rows);w=rng.randrange(1,N);assert valid(a,b,w)==all(F(a,s)!=F(a,s^w)or F(b,s)!=F(b,s^w)for s in range(N));pair+=1
A=[tuple(map(int,l))for l in csv.reader((p/'rows.csv').open())];D=6;N=1<<D;assert len(A)==N and all(all(0<=a<N for a in q[:3])and 0<=q[3]<8 for q in A)
def word(b,s):
 t=[3*(s>>j&1)if b>>j&1 else 1+(s>>j&1)for j in range(D)];digits=[z for v in t for z in(v,3-v)];return sum(z*11**j for j,z in enumerate(digits)),sum(z*z for z in digits)
ap=0;edges=0;conditional=0
for b,t in product(range(N),repeat=2):
 if b==t or b&~t:continue
 w=b^t;assert valid(A[b],A[t],w);edges+=1
 if eq(A[b],w)is not None and eq(A[t],w)is not None:conditional+=1
 for s in range(N):
  Q=[word(i,j)for i,j in ((t,s),(b,s),(b,s^w),(t,s^w))];x,y,z,r=[v[0]for v in Q];assert y-x==z-y==r-z!=0 and Q[0][1]==Q[3][1]>Q[1][1]==Q[2][1];assert F(A[b],s)!=F(A[b],s^w)or F(A[t],s)!=F(A[t],s^w);ap+=1
rank=Counter(len({sum(par(q[i],s)<<i for i in range(3))for s in range(N)})for q in A);palette=Counter(len({F(q,s)for s in range(N)})for q in A)
assert ap==42560 and edges==665 and rank=={4:50,8:14} and palette=={3:64}
print(json.dumps({'single_row_direction_truth_controls':controls,'pair_edge_controls':pair,'D':D,'rows':N,'rows_rank2':rank[4],'rows_rank3':rank[8],'rows_three_label_palette':palette[3],'proper_edges':edges,'nonalways_equation_edges':conditional,'actual_AP_orientations':ap,'root_palette':len({F(A[0],s)for s in range(N)})},indent=2,sort_keys=True))
