from pathlib import Path
from collections import Counter
from itertools import product
import csv,json
p=Path(__file__).resolve().parent;rows=list(csv.DictReader((p/'rows.csv').open()));D=11;N=1<<D
assert len(rows)==N and [int(z['mask'])for z in rows]==list(range(N));A=[(int(z['a0']),int(z['a1']))for z in rows];assert all(0<=a<N and 0<=b<N for a,b in A)
def label(b,s):return ((A[b][0]&s).bit_count()%2)|(((A[b][1]&s).bit_count()%2)<<1)
h=Counter();cnt=0
# Independent comparable enumeration via ternary-state tuples (not heuristic adjacency).
for states in product(range(3),repeat=D):
 b=sum(1<<i for i,v in enumerate(states)if v==2);w=sum(1<<i for i,v in enumerate(states)if v==1)
 if not w:continue
 t=b|w;lo,hi=label(b,w),label(t,w);assert lo or hi,(b,t,w);h[lo,hi]+=1;cnt+=1
assert cnt==3**D-N and h[0,0]==0
# Per-coordinate actual digit equation for every mask-state and orientation, radix arbitrary via componentwise AP.
for state,z in product(range(3),range(2)):
 b=int(state==2);t=int(state!=0);w=b^t
 digit=lambda m,s:(1+s,2-s)if not m else(3*s,3-3*s)
 v=[digit(m,s)for m,s in ((t,z),(b,z),(b,z^w),(t,z^w))]
 # if unchanged both t=b and signs unchanged; if changed, both coordinates strict linear AP.
 for j in range(2):assert v[1][j]-v[0][j]==v[2][j]-v[1][j]==v[3][j]-v[2][j]
 assert (v[0]!=v[1])==bool(w)
assert (3**D-N)*N==358602752
out={'D':D,'mask_rows':N,'proper_comparable_edges':cnt,'physical_orientations_implied':cnt*N,'failed_edges':0,'cut_types':{f'{a},{b}':k for(a,b),k in sorted(h.items())},'coordinate_cases':6,'construction_bits':2}
assert all(a and b and a!=b for a,b in A)  # all rows rank two
coef=[a|(b<<D)for a,b in A]
for j in range(D):
 for b in range(N):
  if b>>j&1:coef[b]^=coef[b^(1<<j)]
deg=[max(b.bit_count()for b in range(N)if coef[b]>>j&1)for j in range(2*D)]
assert Counter(deg)=={10:7,11:15}
out.update({'rank_two_rows':N,'mask_coefficient_degrees':deg,'mask_anf_nonzero':sum(z.bit_count()for z in coef)})
A5=[19,30,30,29,20,21,31,10,12,5,11,22,9,10,23,24,24,9,11,6,7,6,5,18,19,18,17,10,29,28,14,15]
assert all((A5[b]&w).bit_count()%2 or (A5[t]&w).bit_count()%2 for b,t in product(range(32),repeat=2)if b!=t and not b&~t for w in [b^t])
out['remainder_D5_edges']=3**5-2**5
print(json.dumps(out,sort_keys=True,indent=2))
