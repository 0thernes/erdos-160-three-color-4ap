from pathlib import Path
from itertools import combinations
from collections import defaultdict
import json,hashlib
source=Path('source-color-129-2.txt')
x=list(map(int,source.read_text().split()))
N=len(x)
P=max(x)+1
assert set(x)==set(range(P))
reps={}
for i,a in enumerate(x): reps.setdefault(a,i)
rows=[]
for kind,basis in [('id',[29201,6840,13896]),('rep',[32002,20155])]:
    space={0}
    for v in basis:
        assert v not in space
        space |= {w^v for w in space}
    assert len(space)==2**len(basis)
    y=[min((a if kind=='id' else reps[a])^w for w in space) for a in x]
    classes=defaultdict(list)
    for i,c in enumerate(y): classes[c].append(i)
    pairs=sum(len(v)*(len(v)-1)//2 for v in classes.values())
    # Independently examine every progression with >=1 equal-color pair.
    # Two selected actual vertices, in their natural ordering, have only 6
    # possible pairs of roles; each gives at most one proper integer AP.
    candidates=set();roles=0
    for v in classes.values():
        for a,b in combinations(v,2):
            for i,j in combinations(range(4),2):
                roles+=1
                if (b-a)%(j-i): continue
                d=(b-a)//(j-i); s=a-i*d
                if d>0 and s>=0 and s+3*d<N:candidates.add((s,d))
    for s,d in candidates:
        assert len({y[s+i*d] for i in range(4)})>=3
    rows.append(dict(embedding=kind,basis=basis,palette=len(classes),equal_pairs=pairs,role_tests=roles,candidate_APs=len(candidates),all_checked=True))
    Path('witness-'+kind+'.txt').write_text(' '.join(map(str,y))+'\n',encoding='ascii',newline='\n')
# Exhaustive tiny embedding gate over F2^3: for all sets of 3 or4 distinct
# labels and each possible linear map to F2^2, exact kernel test agrees.
def dot(a,b):return (a&b).bit_count()%2
checks=0
for size in (3,4):
    for S in combinations(range(8),size):
        for u,v in __import__('itertools').product(range(8),repeat=2):
            def image(a):return dot(u,a)+2*dot(v,a)
            if size==3:
                bad=any(image(a^b)==0 for a,b in combinations(S,2))
            else:
                # 4 singleton sets have seven unordered two-block partitions.
                bad=False
                for mask in range(1,8):
                    a=[S[i] for i in range(4) if (mask>>i)&1]
                    b=[S[i] for i in range(4) if not ((mask>>i)&1)]
                    assert a and b
                    if all(image(a[0]^z)==0 for z in a[1:]) and all(image(b[0]^z)==0 for z in b[1:]):bad=True
            assert bad==(len({image(z) for z in S})<3)
            checks+=1
print(json.dumps(dict(source_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),N=N,source_palette=P,source_APs=sum(N-3*d for d in range(1,(N-1)//3+1)),finite_gate_checks=checks,witnesses=rows),sort_keys=True,indent=2))
