import json,collections,itertools,hashlib,math
from pathlib import Path
def read(p):return [tuple(map(int,l.split(','))) for l in Path(p).read_text().splitlines() if l]
E=read('cyclic-missing-D4.csv');S=set(E);V={v for e in E for v in e}
assert len(E)==len(S)==4008 and len(V)==1372
assert all(0<=a<b<18**4 for a,b in E)
adj=collections.defaultdict(set)
for a,b in E:adj[a].add(b);adj[b].add(a)
assert all(not adj[a]&adj[b] for a,b in E)
M=read('candidate2.csv');assert len(M)==333 and set(M)<=S and len({v for e in M for v in e})==666
# Independent residual AP verifier certifies these 55,278 selected pair-pairs
# and two specified branch conflicts. The upper certificates require only
# these two conflict facts, not enumeration of all conflict graph edges.
U=json.load(open('D4-upper-attempt.json'));f,g,e=map(tuple,U['branch_edges'])
assert (f,g,e)==((337,40999),(338,41000),(5238,81765))
assert {f,g,e}<=S
bounds=[]
for row,removed in zip(U['branches'],[{e},{f,g}]):
    assert set(map(tuple,row['removed']))==removed
    B=set(row['barrier']);assert B<=V
    A={v:set() for v in V-B}
    for x,y in E:
        if (x,y) not in removed and x in A and y in A:A[x].add(y);A[y].add(x)
    todo=set(A);sizes=[]
    while todo:
        x=todo.pop();stack=[x];n=0
        while stack:
            y=stack.pop();n+=1
            for z in A[y]&todo:todo.remove(z);stack.append(z)
        sizes.append(n)
    bound=len(B)+sum(x//2 for x in sizes)
    assert bound==row['bound']<=333 and sorted(sizes)==row['sizes']
    bounds.append(dict(removed=sorted(removed),barrier_size=len(B),component_count=len(sizes),bound=bound))
# Exact cyclic prefix blow-up lower and newly missing count.
old=read('cyclic-missing-D3.csv')
inherited={tuple(sorted((a+18**3*x,b+18**3*y))) for a,b in old for x in range(18) for y in range(18)}
assert len(inherited)==6*18**2==1944 and inherited<=S
# Map codes to merged representatives and canonical quotient labels.
n=18**4;c=list(range(n))
for a,b in M:assert c[a]==a and c[b]==b;c[b]=a
d={};out=[d.setdefault(x,len(d)) for x in c];assert len(set(out))==104643
Path('cyclic-D4-map.txt').write_text(' '.join(map(str,out))+'\n',encoding='ascii')
print(json.dumps(dict(pairs=n*(n-1)//2,missing=len(E),missing_vertices=len(V),triangle_free=True,selected=len(M),exact_palette=len(set(out)),branch_bounds=bounds,selected_pair_pairs=len(M)*(len(M)-1)//2,inherited_missing=len(inherited),newly_missing=len(S-inherited),map_sha256=hashlib.sha256(Path('cyclic-D4-map.txt').read_bytes()).hexdigest(),fixed_power_exponent=math.log(len(set(out)))/math.log(127**4)),sort_keys=True,indent=2))
