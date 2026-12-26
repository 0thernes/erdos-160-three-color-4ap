import csv,json,functools,random,collections
from pathlib import Path
def groups(E):
    adj=collections.defaultdict(list)
    for i,e in enumerate(E):
        for v in e:adj[v].append(i)
    todo=set(range(len(E)));out=[]
    while todo:
        x=min(todo);todo.remove(x);stack=[x];idx=[]
        while stack:
            i=stack.pop();idx.append(i)
            for v in E[i]:
                for j in adj[v]:
                    if j in todo:todo.remove(j);stack.append(j)
        out.append([E[i] for i in sorted(idx)])
    return out
def build(E):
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
        mask=full;S=[]
        while mask:
            i=(mask&-mask).bit_length()-1;opts=[x for x in E[i] if 1+T(mask&~inc[x])==T(mask)]
            x=opts[0] if rng is None else rng.choice(opts);S.append(x);mask&=~inc[x]
        return S
    return opt,T.cache_info().currsize-1,choose
def spill(S,N):
    A=[];F={}
    for x in sorted(S):
        for i,B in enumerate(A):
            if not any((2*y-x)%N in B or (2*x-y)%N in B and (2*x-y)%N!=y for y in B):break
        else:i=len(A);A.append(set())
        A[i].add(x);F[x]=i
    for B in A:
        z=sorted(B)
        assert all(((x+y+ (N if (x+y)%2 else 0))//2)%N not in B for i,x in enumerate(z) for y in z[i+1:])
    return A,F
results=[]
for name,k,N in [('D2',322,127**2),('D3',5713,127**3)]:
    by=collections.defaultdict(list)
    for row in csv.DictReader(open(f'triples-modular-{name}.csv',newline='')):
        c,x,y,z=[int(row[n]) for n in ('color','x','y','z')];assert len({x,y,z})==3 and (x+z-2*y)%N==0
        by[c].append((x,y,z))
    # No duplicate sets for q-power modulus coprime to 3.
    assert all(len({tuple(sorted(e)) for e in E})==len(E) for E in by.values())
    # connected-component exact DP
    comps=[G for E in by.values() for G in groups(E)]
    print(name,'components',len(comps),'max_edges',max(map(len,comps),default=0),flush=True)
    dp=[build(E) for E in comps]
    opt=sum(x[0] for x in dp);masks=sum(x[1] for x in dp)
    best=None
    for seed in [-1]+list(range(16030,16094)):
        rng=None if seed==-1 else random.Random(seed)
        S={v for row in dp for v in row[2](rng)}
        assert len(S)==opt and all(set(e)&S for E in by.values() for e in E)
        C,F=spill(S,N)
        if best is None or len(C)<best[0]:best=(len(C),seed,S,F,list(map(len,C)))
    Path(f'spill-modular-best-{name}.csv').write_text('vertex,spill_color\n'+'\n'.join(f'{x},{best[3][x]}' for x in sorted(best[2]))+'\n',encoding='ascii')
    row=dict(name=name,N=N,source_palette=k,modular_triples=sum(map(len,by.values())),classes=len(by),components=len(comps),max_component_edges=max(map(len,comps),default=0),exact_min_deletion=opt,memo_nonempty_masks=masks,best_spill=best[0],best_seed=best[1],best_sizes=best[4],cyclic_3AP_palette=k+best[0])
    results.append(row)
print(json.dumps(results,sort_keys=True,indent=2))
Path('modular-spill-result.json').write_text(json.dumps(results,sort_keys=True,indent=2)+'\n',encoding='ascii')
