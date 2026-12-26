from pathlib import Path
from collections import Counter
from itertools import product,combinations
import csv,json,hashlib
p=Path(__file__).resolve().parent;n=2048;D=11
assert hashlib.sha256((p/'rows.csv').read_bytes()).hexdigest()=='fb0275dca95a41fd47f46e261edc4978d79118a1d43a537e9cdf76b96b7da6fa';assert hashlib.sha256((p/'witnesses.csv').read_bytes()).hexdigest()=='0083bc0676544989a0558d3133d86964bc737facd7bbf1a0254ec5cc2f77d8be'
A=[(int(r['a0']),int(r['a1']))for r in csv.DictReader((p/'rows.csv').open())];assert len(A)==n and all(a and b and a!=b and a<n and b<n for a,b in A)
lab=lambda b,w:((A[b][0]&w).bit_count()%2)|(((A[b][1]&w).bit_count()%2)<<1)
seen=set()
for r in csv.DictReader((p/'witnesses.csv').open()):
 b,d,t,w,l,h,s=(int(r[k])for k in ('mask','difference','other_mask','W','label_first','label_second','sign'));assert b!=t and b&t in (b,t) and w==b^t and l<h and l^h==d and lab(b,s)==l and lab(b,s^w)==h and lab(t,s)==lab(t,s^w);k=(b,l,h);assert k not in seen;seen.add(k)
assert seen=={(b,l,h)for b in range(n)for l,h in combinations(range(4),2)}
print('all12288 mask-wise pair distinctions checked; within any fixed new mask/sign layer readout injective')
expected_mode={'identity':(tuple(range(D)),False),'reverse':(tuple(reversed(range(D))),False),'rotate':(tuple(range(1,D))+(0,),False),'random':((9,4,0,10,5,7,8,2,1,6,3),False),'complement':(tuple(range(D)),True),'revcomp':(tuple(reversed(range(D))),True)}
var=lambda e,b,k:1+4*(n*e+b)+k
units=Counter()
for e,b in product(range(2),range(n)):
 vs=[var(e,b,k)for k in range(4)];units[tuple(vs)]+=1
 for x,y in combinations(vs,2):units[tuple(sorted((-x,-y)))]+=1
states=[]
def word(b,s):
 v=0;norm=0;pw=1
 for i in range(12):
  t=3*(s>>i&1)if b>>i&1 else 1+(s>>i&1);v+=(t+11*(3-t))*pw;norm+=t*t+(3-t)*(3-t);pw*=121
 return v,norm
for state in product(range(3),repeat=D):
 b=sum(1<<i for i,v in enumerate(state)if v==2);w=sum(1<<i for i,v in enumerate(state)if v==1);t=b|w;states.append((b,t,w))
 # Lower mask new bit0, upper new bit1; s_old=0 & extra sign0, opposite W including new bit1.
 upper=t|n;W=w|n;Q=[word(v,z)for v,z in ((upper,0),(b,0),(b,W),(upper,W))];x,y,z,r=[v[0]for v in Q];assert y-x==z-y==r-z!=0 and Q[0][1]==Q[3][1]>Q[1][1]==Q[2][1]
assert len(states)==3**D
print('all',len(states),'actual cross-mask paired APs at old sign zero exact')
for mode,(perm,comp)in expected_mode.items():
 q=p/mode;meta=json.loads((q/'receipt.json').read_text());assert tuple(meta['perm'])==perm and meta['complement']==comp
 m=[sum((v>>j&1)<<perm[j]for j in range(D))for v in range(n)];E=units.copy()
 for b,t,w in states:
  lo=lab(b,w);hi=lab(m[t]^((n-1)if comp else 0),m[w]);E[tuple(sorted((-var(0,b,lo),-var(1,t,hi))))]+=1
 lines=(q/'root.cnf').read_text().splitlines();assert lines[0]=='p cnf 16384 205819' and len(lines)==205820 and all(l.split()[-1]=='0'for l in lines[1:]);C=Counter(tuple(sorted(map(int,l.split()[:-1])))for l in lines[1:]);assert C==E
 print(mode,'exact CNF multiset',len(lines)-1,'one-hot clauses',sum(units.values()),'cross',len(states))
