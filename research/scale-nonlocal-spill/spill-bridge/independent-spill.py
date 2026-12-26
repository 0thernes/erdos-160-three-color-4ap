import csv,json,collections,functools,hashlib
from pathlib import Path
def triple_groups(path):
    d=collections.defaultdict(list)
    for r in csv.DictReader(open(path,newline='')):
        c,x,y,z=[int(r[k]) for k in ('color','x','y','z')];d[c].append((x,y,z))
    return d
def hmin(E):
    # Independent immutable edge-set recursion, splitting disconnected components.
    E=tuple(sorted(tuple(sorted(e)) for e in E))
    @functools.cache
    def f(F):
        if not F:return 0
        # any vertex of first edge must be in hitting set
        a=F[0]
        return 1+min(f(tuple(e for e in F if x not in e)) for x in a)
    # each connected component of edge-intersection graph can be solved separately
    inc=collections.defaultdict(set)
    for i,e in enumerate(E):
        for x in e:inc[x].add(i)
    todo=set(range(len(E)));n=0
    while todo:
        i=todo.pop();stack=[i];I=[]
        while stack:
            j=stack.pop();I.append(j)
            for x in E[j]:
                for k in inc[x]&todo:todo.remove(k);stack.append(k)
        n+=f(tuple(E[j] for j in sorted(I)))
    return n
def read_spill(p):
    m={}
    for r in csv.DictReader(open(p,newline='')):
        x,c=int(r['vertex']),int(r['spill_color']);assert x not in m;m[x]=c
    return m
def verify_spill(path,E,N=None):
    m=read_spill(path);S=set(m)
    assert all(S.intersection(e) for e in E)
    C=collections.defaultdict(set)
    for x,c in m.items():C[c].add(x)
    pairs=0
    for vs in C.values():
        a=sorted(vs)
        for i,x in enumerate(a):
            for z in a[i+1:]:
                pairs+=1
                if N is None:
                    if (x+z)%2==0:assert (x+z)//2 not in vs
                else:
                    y=((x+z+(N if (x+z)%2 else 0))//2)%N;assert y not in vs
    return dict(deleted=len(S),colors=len(C),spill_pairs=pairs)
def endpoint_matching(E):
    A=collections.defaultdict(set)
    for x,y,z in E:A[x].add(z)
    matched={}
    def aug(x,seen):
        for z in sorted(A[x]):
            if z in seen:continue
            seen.add(z)
            if z not in matched or aug(matched[z],seen):matched[z]=x;return True
        return False
    for x in sorted(A):aug(x,set())
    pairs=list(matched.items());assert len({x for z,x in pairs})==len(pairs)
    assert all(z in A[x] for z,x in pairs)
    return len(pairs)
data=json.load(open('spill-result.json'));mod=json.load(open('modular-spill-result.json'));out=[]
for row in data:
    name=row['name'];by=triple_groups(f'triples-{name}.csv');E=[e for v in by.values() for e in v]
    assert len(E)==row['triples']
    mn=sum(hmin(v) for v in by.values());assert mn==row['exact_min_deletion']
    mt=sum(endpoint_matching(v) for v in by.values());assert mt==row['endpoint_only_min_deletion']
    witnesses={}
    for kind in ('original','best','endpoint','sat'):
        p=Path(f'spill-{kind}-{name}.csv')
        if not p.exists():continue
        w=verify_spill(p,E);assert w['deleted']==(mt if kind=='endpoint' else mn)
        if kind=='endpoint':
            S=set(read_spill(p));verts={x for e in E for x in (e[0],e[2])};assert S<=verts
        witnesses[kind]=w
    out.append(dict(name=name,exact_min=mn,endpoint_min=mt,witnesses=witnesses))
for row in mod:
    name=row['name'];by=triple_groups(f'triples-modular-{name}.csv');E=[e for v in by.values() for e in v];N=row['N']
    assert len(E)==row['modular_triples'] and all(len(set(e))==3 and (e[0]+e[2]-2*e[1])%N==0 for e in E)
    mn=sum(hmin(v) for v in by.values());assert mn==row['exact_min_deletion']
    witnesses={}
    for kind in ('best','sat'):
        p=Path(f'spill-modular-{kind}-{name}.csv')
        if p.exists():
            w=verify_spill(p,E,N);assert w['deleted']==mn;witnesses[kind]=w
    out.append(dict(name='modular-'+name,exact_min=mn,witnesses=witnesses))
print(json.dumps(out,sort_keys=True,indent=2))
