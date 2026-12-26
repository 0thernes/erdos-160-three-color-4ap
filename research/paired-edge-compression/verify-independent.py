"""Portable projection of the separate independent final #160 review algorithm.
Source review seal 312d9579b8704531a935267f375fa400e044bb0f944c287f49111323de0ee188.
Original isolated private path and source-manifest checks are replaced by this
public projection's enclosing manifest and relative directory.
"""
from pathlib import Path
from itertools import combinations
from collections import defaultdict,Counter
import json
R=Path(__file__).resolve().parent
def cand(c):
 g=defaultdict(list)
 for x,v in enumerate(c):g[v].append(x)
 out=set()
 for xs in g.values():
  for x,y in combinations(xs,2):
   for i,j in combinations(range(4),2):
    d,rem=divmod(y-x,j-i)
    if rem:continue
    a=x-i*d
    if a>=0 and a+3*d<len(c):out.add((a,d))
 return out
res=[]
for q in (129,257):
 c=[int(x) for x in (R/f'color-{q}-2.txt').read_text().split()]
 m=[int(x) for x in (R/f'lll-{q}-map.txt').read_text().split()]
 d=[int(x) for x in (R/f'lll-{q}-color.txt').read_text().split()]
 assert len(m)==max(c)+1 and d==[m[x] for x in c]
 assert len(set(d))==(2490 if q==129 else 5026)
 N=len(c);C=cand(c);M=cand(d)
 # Exact mandatory 3-label constraints and 4-label incidence by subtraction.
 # Count each vertex's possible 4APs, then remove every non-four-color AP
 # once per occurrence. Remaining counts equal four-label AP incidences,
 # hence upper bound for deduplicated 4-label sets.
 inc=Counter()
 for x,v in enumerate(c):
  for role in range(4):
   left=x//role if role else N
   right=(N-1-x)//(3-role) if role<3 else N
   inc[v]+=min(left,right)
 edges=set()
 for a,delta in C:
  labels=[c[a+i*delta] for i in range(4)]
  S=set(labels)
  assert len(S)>=3
  if len(S)==3:
   for e in combinations(sorted(S),2):edges.add(e)
   inc.subtract(labels)
 degrees=Counter(v for e in edges for v in e)
 assert max(degrees.values())==(12 if q==129 else 22)
 assert max(inc.values())==(27722 if q==129 else 112767)
 K=2492 if q==129 else 5026
 assert K>=32*max(degrees.values()) and K*K>=224*max(inc.values())
 assert all(len({d[a+i*delta] for i in range(4)})>=3 for a,delta in M)
 res.append({'q':q,'original_palette':len(m),'quotient_palette':len(set(d)),'complete_bad_AP_candidate_count':len(M),'mandatory_pairs':len(edges),'Gamma3':max(degrees.values()),'Gamma4_occurrence_upper':max(inc.values()),'K':K,'map_exact':True,'good':True})
expected=json.loads((R/'independent-reconciliation.json').read_text(encoding='utf8'))
assert expected['status']=='PASS' and res==expected['independent_LLL_witnesses']
print(json.dumps(res,indent=2))
