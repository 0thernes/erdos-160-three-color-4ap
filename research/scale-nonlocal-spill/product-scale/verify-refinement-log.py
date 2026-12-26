from pathlib import Path
import collections,csv,json,hashlib
C=json.load(open('old-gadget.json'))['c'];D=json.load(open('new-gadget.json'))['c'];q=len(C);n=q*q
zero={i for i,x in enumerate(C) if x==0}
assert zero=={i for i,x in enumerate(D) if x==0}
atom=[0 if v%q in zero and v//q in zero else v+1 for v in range(n)]
actual={}
for v,a in enumerate(atom): actual.setdefault(a,v)
def word_colors(c,d):return {a:(c[v%q],d[v//q]) for a,v in actual.items()}
def canonical(z):
 d={};return [d.setdefault(a,len(d)) for a in z]
old=canonical((C[v%q],C[v//q]) for v in range(n));state={a:x for a,x in zip(atom,old)};Tname=state[0]
rows=list(csv.DictReader(open('refinement-log.csv',newline='')));phases=[]
for k,(c,d) in enumerate([(D,C),(D,D)]):
    source=state.copy();target=word_colors(c,d)
    population=collections.Counter(state.values());origin={v:v for v in state.values()};live=len(population);peak=live
    tar_labels={};phase='S';s=m=0
    for row in (r for r in rows if int(r['stage'])==k):
        h=row['phase'];a,x,y=[int(row[z]) for z in ['atom','old','new']]
        assert a!=0 and state[a]==x and x!=y
        if h=='S':
            assert phase=='S' and origin[x]==source[a]
            if population[y]:assert origin[y]==source[a]
            else:origin[y]=source[a]
            s+=1
        else:
            assert h=='M'
            if phase=='S':
                for t,b in state.items():assert tar_labels.setdefault(b,target[t])==target[t]
                assert live==len({(source[t],target[t]) for t in state})
                phase='M'
            assert tar_labels[x]==tar_labels[y]==target[a];m+=1
        if population[y]==0:live+=1
        population[y]+=1;population[x]-=1
        if population[x]==0:live-=1
        state[a]=y;peak=max(peak,live)
    assert state[0]==Tname
    z=canonical(state[a] for a in atom)
    assert z==canonical((c[v%q],d[v//q]) for v in range(n))
    assert live==len(set(z))
    phases.append(dict(stage=k+1,splits=s,merges=m,peak=peak,after=live,zero_atom_name=Tname))
assert len(rows)==sum(x['splits']+x['merges'] for x in phases)
assert canonical(state[a] for a in atom)==list(map(int,Path('new-product.txt').read_text().split()))
print(json.dumps(dict(log_sha256=hashlib.sha256(Path('refinement-log.csv').read_bytes()).hexdigest(),rows=len(rows),phases=phases),sort_keys=True,indent=2))
