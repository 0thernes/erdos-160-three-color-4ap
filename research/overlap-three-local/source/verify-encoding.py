from pathlib import Path
from itertools import product
from collections import Counter
import json,sys
p=Path(sys.argv[1]);net=json.loads((p/'netlist.json').read_text());s,a=net['s'],net['a'];d=(s+1,5,5);n=tuple(1<<v for v in d);offs=(0,n[0]**2,n[0]**2+n[1]**2);base=sum(v*v for v in n)
assert (s,a)in {(2,0),(3,0),(3,1),(4,0),(4,1),(4,2)} and list(d)==net['dims'] and list(offs)==net['offs']
core=(tuple(range(s)),tuple(range(a)),tuple(range(a,s)));assert [list(z)for z in core]==net['cores']
cut={(i,b,w,t):v for i,b,w,t,v in net['cut']};Z={(i,tuple(g),z,tuple(typ)):v for i,g,z,typ,v in net['Z']};assert len(cut)==len(net['cut'])and len(Z)==len(net['Z'])
ids=list(cut.values())+list(Z.values());assert len(ids)==len(set(ids)) and sorted(ids)==list(range(base+1,base+1+len(ids)))
lines=(p/'root.cnf').read_text().splitlines();assert lines[0]==f'p cnf {base+len(ids)} {len(lines)-1}';assert all(x.split()[-1]=='0'for x in lines[1:]);actual=Counter(tuple(sorted(map(int,x.split()[:-1])))for x in lines[1:]);expected=Counter();emit=lambda *x:expected.update([tuple(sorted(x))])
var=lambda i,b,t:offs[i]+b*n[i]+t+1
uc=set();uz=set();ap=0;imp=0;glob=0

def physical(b,t,d):
 vals=[(3*((t>>j)&1)if b>>j&1 else 1+((t>>j)&1))for j in range(d)];digits=[v for k in vals for v in(k,3-k)];return (sum(v*11**j for j,v in enumerate(digits)),sum(v*v for v in digits))
# Validate each local cut gate as a fresh variable equivalent to XOR of two truth entries, truth table derivation.
for (i,b,w,t),v in cut.items():
 assert 0<=i<3 and 0<=b<n[i] and 0<w<n[i] and 0<=t<n[i] and t<t^w
 assert b&w in (0,w)
 a0=var(i,b,t);a1=var(i,b,t^w)
 for z0,z1,g in product(range(2),repeat=3):
  if g!=(z0^z1):emit(*((-k if bit else k)for k,bit in zip((a0,a1,v),(z0,z1,g))))
# Local semantic constraints from exhaustive ternary state assignments, not generator pair loop.
for i,di in enumerate(d):
 m=len(core[i]);sm=(1<<m)-1
 for b in range(n[i]):emit(-var(i,b,0))
 for states in product(range(3),repeat=di):
  W=sum(1<<j for j,z in enumerate(states)if z==1)
  if not W:continue
  L=sum(1<<j for j,z in enumerate(states)if z==2);H=L|W
  for sign_tuple in product(range(2),repeat=di):
   sign=sum(v<<j for j,v in enumerate(sign_tuple));opp=sign^W
   keys=((i,L,W,min(sign,opp)),(i,H,W,min(sign,opp)));u,v=(cut[z]for z in keys);uc.update(keys)
   arr=[physical(b,t,di)for b,t in ((H,sign),(L,sign),(L,opp),(H,opp))];assert arr[0][0]!=arr[1][0] and arr[1][0]-arr[0][0]==arr[2][0]-arr[1][0]==arr[3][0]-arr[2][0];assert arr[0][1]==arr[3][1]>arr[1][1]==arr[2][1];ap+=1
   if sign<opp:
    emit(u,v)
    if (s,a)!=(4,0) and i==0 and W==1<<m:emit(u);emit(v)
    if (s,a)!=(4,0) and i==2 and W&sm==0:emit(-u,-v)
   for typ in ((1,0),(0,1),(1,1)):
    key=(i,tuple(states[:m]),sign&sm,typ);z=Z[key];uz.add(key);emit(-u if typ[0]else u,-v if typ[1]else v,z);imp+=1
# Global context compatibility: every core state/sign and each nonzero cut pattern cannot be feasible in all three blocks.
for g in product(range(3),repeat=s):
 for z in product(range(2),repeat=s):
  for typ in ((1,0),(0,1),(1,1)):
   ks=[(i,tuple(g[j]for j in core[i]),sum(z[j]<<k for k,j in enumerate(core[i])),typ)for i in range(3)];uz.update(ks);emit(*(-Z[k]for k in ks));glob+=1
assert uc==set(cut)and uz==set(Z)and actual==expected
print('CASE',s,a,'semantic exact',len(ids),'aux IDs',len(lines)-1,'clauses',ap,'local physical APs',imp,'implications',glob,'global context exclusions')
