import csv,json,functools,random,collections,hashlib
from pathlib import Path
def read(p):return list(map(int,Path(p).read_text().split()))
def triples(p):
    by=collections.defaultdict(list)
    for row in csv.DictReader(open(p,newline='')):
        c,x,y,z=[int(row[k]) for k in ('color','x','y','z')]
        assert x<y<z and x+z==2*y
        by[c].append((x,y,z))
    for c,E in by.items():assert E==sorted(set(E),key=lambda w:(w[0],w[2]))
    return by
def build_dp(E):
    inc=collections.defaultdict(int)
    for i,e in enumerate(E):
        for x in e:inc[x]|=1<<i
    @functools.cache
    def T(mask):
        if not mask:return 0
        i=(mask&-mask).bit_length()-1
        return 1+min(T(mask&~inc[x]) for x in E[i])
    full=(1<<len(E))-1;opt=T(full)
    def choose(rng=None):
        m=full;D=[]
        while m:
            i=(m&-m).bit_length()-1
            opts=[x for x in E[i] if 1+T(m&~inc[x])==T(m)]
            x=opts[0] if rng is None else rng.choice(opts)
            D.append(x);m &= ~inc[x]
        assert len(D)==opt and all(set(e)&set(D) for e in E)
        return D
    return opt,T.cache_info().currsize-1,choose
def endpoint_cover(E):
    g=collections.defaultdict(set)
    for x,y,z in E:g[x].add(z)
    mate={}
    def augment(x,seen):
        for z in sorted(g[x]):
            if z in seen:continue
            seen.add(z)
            if z not in mate or augment(mate[z],seen):
                mate[z]=x;return True
        return False
    for x in sorted(g):augment(x,set())
    leftmatched={x:z for z,x in mate.items()}
    ZL=set(g)-set(leftmatched);ZR=set();todo=list(ZL)
    while todo:
        x=todo.pop()
        for z in g[x]:
            if leftmatched.get(x)==z or z in ZR:continue
            ZR.add(z)
            if z in mate and mate[z] not in ZL:ZL.add(mate[z]);todo.append(mate[z])
    D=(set(g)-ZL)|ZR
    assert len(D)==len(mate) and all(x in D or z in D for x,y,z in E)
    return sorted(D)
def color_spill(S):
    classes=[];f={}
    for p in sorted(S):
        for k,A in enumerate(classes):
            if not any(2*y-p in A for y in A):
                break
        else:k=len(classes);classes.append(set())
        classes[k].add(p);f[p]=k
    for A in classes:
        L=sorted(A)
        assert all((x+z)%2 or (x+z)//2 not in A for i,x in enumerate(L) for z in L[i+1:])
    return classes,f
def dump_spill(path,deleted,f):
    Path(path).write_text('vertex,spill_color\n'+'\n'.join(f'{x},{f[x]}' for x in sorted(deleted))+'\n',encoding='ascii')
rows=[]
for name,k in [('129',139),('257',265),('D2',322),('D3',5713),('cyclic-D3',5830)]:
    by=triples(f'triples-{name}.csv')
    dp=[build_dp(E) for E in by.values()]
    deletion=sum(x[0] for x in dp);masks=sum(x[1] for x in dp)
    orig={v for x in dp for v in x[2]()}
    assert len(orig)==deletion
    classes,f=color_spill(orig)
    # deterministic repeated tie choices, no optimum claim for spill.
    best=(len(classes),orig,f,list(map(len,classes)),-1)
    for seed in range(64):
        rng=random.Random(16030+seed)
        S={v for x in dp for v in x[2](rng)}
        assert len(S)==deletion
        A,F=color_spill(S)
        if len(A)<best[0]:best=(len(A),S,F,list(map(len,A)),16030+seed)
    endpoints={v for E in by.values() for v in endpoint_cover(E)}
    assert all(set(e)&endpoints for E in by.values() for e in E)
    B,G=color_spill(endpoints)
    dump_spill(f'spill-original-{name}.csv',orig,f)
    dump_spill(f'spill-best-{name}.csv',best[1],best[2])
    dump_spill(f'spill-endpoint-{name}.csv',endpoints,G)
    row=dict(name=name,source_palette=k,triples=sum(map(len,by.values())),classes=len(by),exact_min_deletion=deletion,memo_nonempty_masks=masks,original_spill=len(classes),original_classes=list(map(len,classes)),original_palette=k+len(classes),best_spill=best[0],best_classes=best[3],best_seed=best[4],best_palette=k+best[0],endpoint_only_min_deletion=len(endpoints),endpoint_spill=len(B),endpoint_palette=k+len(B))
    rows.append(row)
print(json.dumps(rows,sort_keys=True,indent=2))
