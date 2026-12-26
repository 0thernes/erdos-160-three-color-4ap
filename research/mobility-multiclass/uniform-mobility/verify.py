from pathlib import Path
import csv,json,hashlib,itertools
def read(p):return list(map(int,Path(p).read_text().split()))
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
rows=[]
for q in (129,257):
    base=read(f'base-{q}.txt');c=read(f'final-{q}.txt');N=len(base);palette=set(c);P=len(palette);assert N==q*q and len(c)==N
    current={}
    for a,b in zip(base,c):assert current.setdefault(a,b)==b
    selected={int(a):int(t) for a,t in (l.split() for l in Path(f'selected-{q}.txt').read_text().splitlines())}
    seen={}
    for row in csv.DictReader(open(f'blockers-{q}.csv',newline='')):
        a,t,b,x,d=(int(row[k]) for k in ('current_color','atom','target_color','start','step'))
        assert selected[a]==t and current[t]==a and b!=a and b in palette
        assert d>0 and 0<=x and x+3*d<N
        pts=[x+h*d for h in range(4)];inside=[z for z in pts if base[z]==t];outside=[z for z in pts if base[z]!=t]
        assert inside and len({c[z] for z in pts})==3
        colors={c[z] for z in outside}
        assert len(colors)==2 and b in colors and a not in colors
        assert len({b if base[z]==t else c[z] for z in pts})==2
        assert (a,b) not in seen;seen[a,b]=(x,d)
    assert set(seen)=={(a,b) for a in selected for b in range(P) if a!=b}
    rows.append(dict(q=q,N=N,P=P,selected_frozen_atoms=len(selected),colors_with_frozen=len(selected),blocker_rows=len(seen),all_class_evacuations_blocked=len(selected)==P,base_sha=sha(f'base-{q}.txt'),final_sha=sha(f'final-{q}.txt')))
g=json.load(open('sat-target-result.json'));q=g['q'];c=g['c'];t=g['palette'];x=g['anchor']
assert q==61 and t==15 and set(c)==set(range(t)) and c[x]==0 and (g['I'],g['J'])==(1,0)
ncyc=0
for a in range(q):
    for d in range(1,q):
        z=[c[(a+i*d)%q] for i in range(4)]
        assert len(set(z))>=3;ncyc+=1
wit={int(b):tuple(w) for b,w in g['witnesses'].items()}
assert set(wit)==set(range(1,t))
for b,w in wit.items():
    assert all(0<=a<q for a in w) and w[1]==x and w[1]-w[0]==w[2]-w[1]==w[3]-w[2]!=0
    z=[c[a] for a in w];assert z[0]==b and z[1]==0 and z[2]==z[3] and len(set(z))==3
def I(w):return sum(a*q**i for i,a in enumerate(w))
product_counts={}
for D in range(1,5):
    k=0
    for b in itertools.product(range(t),repeat=D):
        if not any(b):continue
        words=list(zip(*(wit[a] if a else (x,x,x,x) for a in b)))
        vals=list(map(I,words));assert vals[1]-vals[0]==vals[2]-vals[1]==vals[3]-vals[2]!=0 and all(0<=v<q**D for v in vals)
        z=[tuple(c[a] for a in w) for w in words]
        assert z[0]==b and z[1]==(0,)*D and z[2]==z[3] and len(set(z))==3
        # moving singleton anchor to target b makes exactly two colors
        z[1]=b;assert len(set(z))==2;k+=1
    assert k==t**D-1;product_counts[D]=k
# Exhaustive local pattern audit for isolated evacuation.
patterns=prefixes=0
for z in itertools.product(range(4),repeat=4):
    if len(set(z))<3:continue
    for a in set(z):
        own=[i for i,x in enumerate(z) if x==a];other={z[i] for i in range(4) if i not in own}
        partitions=[[own]]
        if len(own)==2:partitions.append([[own[0]],[own[1]]])
        for atoms in partitions:
            for dst in itertools.product([b for b in range(4) if b!=a],repeat=len(atoms)):
                pred=(len(other)>=3) or (not all(b in other for b in dst))
                final=list(z)
                for T,b in zip(atoms,dst):
                    for i in T:final[i]=b
                assert pred==(len(set(final))>=3);patterns+=1
                if pred:
                    for order in itertools.permutations(range(len(atoms))):
                        cur=list(z)
                        for j in order:
                            for i in atoms[j]:cur[i]=dst[j]
                            assert len(set(cur))>=3;prefixes+=1
print(json.dumps(dict(source_blockers=rows,cyclic_directed_APs=ncyc,base_ordinary_witnesses=len(wit),product_frozen_target_checks=product_counts,local_evacuation_patterns=patterns,local_valid_prefixes=prefixes),sort_keys=True,indent=2))
