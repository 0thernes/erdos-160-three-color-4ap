from pathlib import Path
from itertools import combinations
from collections import Counter
import csv,hashlib,json
p=Path(__file__).resolve().parent;assert hashlib.sha256((p/'rows.csv').read_bytes()).hexdigest()=='fb0275dca95a41fd47f46e261edc4978d79118a1d43a537e9cdf76b96b7da6fa';A=[(int(z['a0']),int(z['a1']))for z in csv.DictReader((p/'rows.csv').open())];assert len(A)==2048
lab=lambda b,s:((A[b][0]&s).bit_count()%2)|(((A[b][1]&s).bit_count()%2)<<1)
# Enumerate independently by choosing used subset and repeatedly merging any two singleton groups.
expected=set()
for m in (9,10,11):
 for U in combinations(range(11),m):
  single=tuple(1<<j for j in U);parts={single}
  for _ in range(m-9):
   new=set()
   for G in parts:
    for i,j in combinations(range(len(G)),2):new.add(tuple(sorted([g for k,g in enumerate(G)if k not in(i,j)]+[G[i]|G[j]])))
   parts=new
  omit=2047^sum(single);fixed=omit
  while True:
   expected.update((G,fixed)for G in parts)
   if not fixed:break
   fixed=(fixed-1)&omit
assert len(expected)==2365
seen=set();actual=0;types=Counter();mins={};global_min=512

def word(b,s):
 v=0;norm=0;pw=1
 for i in range(11):
  t=3*(s>>i&1)if b>>i&1 else 1+(s>>i&1);v+=(t+11*(3-t))*pw;norm+=t*t+(3-t)*(3-t);pw*=121
 return v,norm
for r in csv.DictReader((p/'witnesses.csv').open()):
 G=tuple(int(r[f'g{i}'])for i in range(9));f=int(r['fixed']);b=int(r['witness_mask']);hard=int(r['hard_count']);assert 0<=b<512 and 1<=hard<=512 and (tuple(sorted(G)),f)in expected and (tuple(sorted(G)),f)not in seen;seen.add((tuple(sorted(G)),f))
 used=sum(G);assert used<=2047 and all(g>0 for g in G)and all(not x&y for x,y in combinations(G,2))and not used&f
 kind=(used.bit_count(),tuple(sorted(g.bit_count()for g in G)));types[kind]+=1;mins[kind]=min(hard,mins.get(kind,512));global_min=min(global_min,hard)
 lift=lambda v:sum(G[j]for j in range(9)if v>>j&1)
 oldb=f|lift(b);signs={lab(oldb,lift(s)):s for s in range(512)};assert set(signs)==set(range(4))
 for d in (1,2,3):
  t=int(r[f't{d}']);w=int(r[f'w{d}']);assert b!=t and (b&t)in(b,t) and w==b^t;oldt=f|lift(t);W=lift(w);assert (oldb&oldt)in(oldb,oldt)and oldb^oldt==W and lab(oldb,W)==d and lab(oldt,W)==0
  lo,hi=sorted((oldb,oldt))
  for k in range(4):
   if k>k^d:continue
   s=lift(signs[k]);Q=[word(m,z)for m,z in ((hi,s),(lo,s),(lo,s^W),(hi,s^W))];x,y,z,v=[u[0]for u in Q];assert y-x==z-y==v-z!=0 and Q[0][1]==Q[3][1]>Q[1][1]==Q[2][1];assert lab(oldb,s)==k and lab(oldb,s^W)==k^d and lab(oldt,s)==lab(oldt,s^W);actual+=1
assert seen==expected and actual==2365*6 and global_min==452
print(json.dumps({'layouts':len(seen),'actual_merge_AP_controls':actual,'minimum_hard_rows_from_census':global_min,'category_counts':{str(k):v for k,v in sorted(types.items())},'category_min_hard_from_census':{str(k):v for k,v in sorted(mins.items())}},indent=2,sort_keys=True))
