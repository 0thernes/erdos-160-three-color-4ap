from pathlib import Path
from collections import Counter
import json,hashlib

def read(p):return list(map(int,Path(p).read_text().split()))
def canon(xs):
    c={}
    return [c.setdefault(v,len(c)) for v in xs]
def digest(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
results=[]
for q,suf in [(129,''),(257,'-257')]:
    base=read(f'base-{q}.txt');init=read(f'initial-{q}.txt')
    merge=read(f'witness{suf}.txt');final=read(f'surgery-witness{suf}.txt')
    assert len(base)==len(init)==len(merge)==len(final)==q*q
    # Verify initial, merge and final are all constant on each source atom.
    for row in [init,merge,final]:
        ac={}
        for a,c in zip(base,row): assert ac.setdefault(a,c)==c
    parent={a:a for a in init}
    nm=0
    for l in Path(f'merges{suf}.txt').read_text().splitlines():
        a,b=map(int,l.split());assert a!=b and parent[a]==a and parent[b]==b
        parent[b]=a;nm+=1
    def root(a):
        while parent[a]!=a:a=parent[a]
        return a
    assert canon(root(a) for a in init)==merge
    assert len(set(init))-len(set(merge))==nm
    ac={a:c for a,c in zip(base,merge)}
    weights=Counter(base)
    live=Counter(merge);accepted=0;eliminations=0
    for l in Path(f'surgery-moves{suf}.txt').read_text().splitlines():
        a,b,c=map(int,l.split());assert b!=c and ac[a]==b and live[b]>=weights[a] and live[c]>0
        ac[a]=c;live[b]-=weights[a];live[c]+=weights[a]
        eliminations+=live[b]==0;accepted+=1
    assert canon(ac[a] for a in base)==final
    assert sum(v>0 for v in live.values())==len(set(final))
    assert len(set(merge))-len(set(final))==eliminations
    results.append(dict(q=q,N=len(base),source_atoms=len(set(base)),initial_palette=len(set(init)),merge_palette=len(set(merge)),final_palette=len(set(final)),merges=nm,accepted_atom_moves=accepted,eliminated_classes=eliminations,initial_sha256=digest(f'initial-{q}.txt'),base_sha256=digest(f'base-{q}.txt'),merge_sha256=digest(f'witness{suf}.txt'),final_sha256=digest(f'surgery-witness{suf}.txt')))
print(json.dumps(results,indent=2,sort_keys=True))
