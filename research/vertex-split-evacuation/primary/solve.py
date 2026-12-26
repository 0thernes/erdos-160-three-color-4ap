from pathlib import Path
from itertools import combinations,product
from pysat.solvers import Minisat22
import argparse,json
pa=argparse.ArgumentParser();pa.add_argument('source');pa.add_argument('lists');pa.add_argument('out');pa.add_argument('--target',type=int,required=True)
args=pa.parse_args();p=Path(args.out);c=list(map(int,Path(args.source).read_text().split()));n=len(c);k=max(c)+1;target=args.target
S=[i for i,v in enumerate(c) if v==target]
rows=[line.split() for line in Path(args.lists).read_text().splitlines()];assert len(rows)==n
L={}
for x in S:
 row=rows[x];assert (int(row[0]),int(row[1]))==(x+1,target)
 bl=[int(z,16) for z in row[3:]]
 L[x]=[v for v in range(k) if v!=target and not((bl[v//64]>>(v%64))&1)]
 assert len(L[x])==int(row[2]) and L[x]
# Pair-role enumeration independently of whole scan: any AP containing
# exactly two S vertices gives the 2-color product forbidden.
binary=set();aps=set()
for x,y in combinations(S,2):
 for i,j in combinations(range(4),2):
    if (y-x)%(j-i):continue
    d=(y-x)//(j-i);a=x-i*d
    if a<0 or a+3*d>=n:continue
    z=[a+l*d for l in range(4)]
    other=[c[z[l]] for l in range(4) if l not in (i,j)]
    assert len(set(other))==2 and target not in other
    aps.add((a,d));binary.add((x,y,*sorted(other)))
ids={(x,v):i+1 for i,(x,v) in enumerate((x,v)for x in S for v in L[x])}
clauses=[]
for x in S:
    vs=[ids[x,v] for v in L[x]]
    clauses.append(vs);clauses.extend([-a,-b] for a,b in combinations(vs,2))
m=0
for x,y,a,b in sorted(binary):
 for u,v in product((a,b),repeat=2):
    if (x,u) in ids and (y,v) in ids:clauses.append([-ids[x,u],-ids[y,v]]);m+=1
with Minisat22(bootstrap_with=clauses) as solver:
 ok=solver.solve();stats=solver.accum_stats();model=solver.get_model() if ok else None
result={'n':n,'k':k,'target':target,'vertices':len(S),'pair_APs':len(aps),'distinct_binary_products':len(binary),'variables':len(ids),'clauses':len(clauses),'active_binary_clauses':m,'sat':ok,'solver_stats':stats}
print(json.dumps(result))
if ok:
 yes=set(i for i in model if i>0);moves=[]
 for x in S:
    vs=[v for v in L[x] if ids[x,v] in yes];assert len(vs)==1
    c[x]=vs[0];moves.append((x+1,vs[0]))
 assert len(set(c))==k-1
 p.write_text(' '.join(map(str,c))+'\n',encoding='utf-8',newline='\n')
 p.with_suffix('.moves.json').write_text(json.dumps(moves)+'\n',encoding='utf-8')
p.with_suffix('.solver.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
