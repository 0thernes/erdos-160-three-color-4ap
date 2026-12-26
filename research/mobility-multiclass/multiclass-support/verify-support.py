import csv,json,itertools,hashlib
from pathlib import Path
def read(p):return list(map(int,Path(p).read_text().split()))
base=read('base-257.txt');c=read('initial-257.txt')
T=8979;U=1523;A=2;B=39
rows=list(csv.DictReader(open('frozen-atom-8979.csv',newline='')))
assert {int(r['target_color']) for r in rows}==set(range(272))-{A}
for r in rows:
    a,t,b,x,d=[int(r[k]) for k in ['current_color','atom','target_color','start','step']]
    assert (a,t)==(A,T) and d>0 and 0<=x and x+3*d<len(base)
    v=[x+i*d for i in range(4)];assert len({c[i] for i in v})==3
    assert any(base[i]==t for i in v)
    other={c[i] for i in v if base[i]!=t};assert len(other)==2 and a not in other and b in other
# Independent complete direct incidence enumeration of every blocker for T->39.
all_blockers=set()
for u in (i for i,t in enumerate(base) if t==T):
    for role in range(4):
        for d in range(1,len(base)):
            x=u-role*d
            if x<0 or x+3*d>=len(base):break
            pts=[x+i*d for i in range(4)]
            other={c[i] for i in pts if base[i]!=T}
            if len(other)==2 and B in other:all_blockers.add((x,d))
assert all_blockers=={(1524,3773),(1524,8572)}
# Both individual moves fail on the same explicitly verified AP.
v=[1524+i*3773 for i in range(4)]
assert [c[i] for i in v]==[39,184,2,184]
assert [base[i] for i in v]==[1523,5276,8979,12647]
def moved(t,b):return {b if base[i]==t else c[i] for i in v}
assert len(moved(T,B))==2 and len(moved(U,A))==2
assert len({B if base[i]==T else A if base[i]==U else c[i] for i in v})==3
r=json.load(open('q61-gadget.json'));q=r['q'];C=r['c'];wit={int(b):tuple(z) for b,z in r['witnesses'].items()}
assert q==61 and all(len({C[(a+i*d)%q] for i in range(4)})>=3 for a in range(q) for d in range(1,q))
single={1:[(38,30,22,14),(17,30,43,56)],14:[(19,30,41,52),(16,30,44,58)]}
giant={**single,3:[(41,28,15,2),(29,30,31,32)],8:[(11,10,9,8),(36,30,24,18)]}
for m in (single,giant):
    for b,W in m.items():
        for w in W:
            assert all(0<=a<q for a in w) and w[1]-w[0]==w[2]-w[1]==w[3]-w[2]!=0
            z=[C[a] for a in w];assert z[0]==b and z[1]==0 and z[2]==z[3] and len(set(z))==3
        assert not ({W[0][0],W[0][2],W[0][3]}&{W[1][0],W[1][2],W[1][3]})
        for W0 in W:assert len({W0[0],W0[2],W0[3]})==3
assert all(w[1]==30 for W in single.values() for w in W)
def I(w):return sum(a*q**i for i,a in enumerate(w))
counts=[]
for mode,M in [('singleton',single),('whole_zero_class',giant)]:
    for D in range(1,4):
        tested=targets=0
        for b in itertools.product(range(15),repeat=D):
            if not any(b):continue
            targets+=1;seen=set();options=[]
            for a in b:
                if a==0:
                    options.append([(x,)*4 for x in ([30] if mode=='singleton' else [10,23,28,30])])
                else:options.append(M.get(a,[wit[a]]))
            count=0
            for ws in itertools.product(*options):
                x=list(zip(*ws));v=list(map(I,x));assert v[1]-v[0]==v[2]-v[1]==v[3]-v[2]!=0
                colors=[tuple(C[a] for a in z) for z in x]
                assert colors[0]==b and colors[1]==(0,)*D and colors[2]==colors[3] and len(set(colors))==3
                if mode=='singleton':assert x[1]==(30,)*D
                outside={v[0],v[2],v[3]};assert len(outside)==3 and not outside&seen
                seen|=outside;count+=1
            expect=2**sum(a in M for a in b)
            if mode=='whole_zero_class':expect*=4**sum(a==0 for a in b)
            assert count==expect;tested+=count
        counts.append(dict(mode=mode,D=D,targets=targets,pairwise_disjoint_blocker_APs=tested))
# Two-anchor universal target support obstruction.
r=json.load(open('two-anchor-result.json'));q=r['q'];t=r['palette'];C=r['c'];X=r['anchor_digits']
assert q==127 and t==24 and X==[42,84] and len(C)==q and set(C)==set(range(t)) and all(C[x]==0 for x in X)
cyclic=q*(q-1)
assert all(len({C[(a+i*d)%q] for i in range(4)})>=3 for a in range(q) for d in range(1,q))
W={int(b):[tuple(w) for w in ws] for b,ws in r['witnesses'].items()}
assert set(W)==set(range(1,t))
for b,ws in W.items():
    assert len(ws)==2
    for x,w in zip(X,ws):
        assert all(0<=a<q for a in w) and w[1]==x and w[1]-w[0]==w[2]-w[1]==w[3]-w[2]!=0
        z=[C[a] for a in w];assert z[0]==b and z[1]==0 and z[2]==z[3] and len(set(z))==3
    assert not ({ws[0][0],ws[0][2],ws[0][3]}&{ws[1][0],ws[1][2],ws[1][3]})
def I2(w):return sum(a*q**i for i,a in enumerate(w))
universal=[]
for D in range(1,4):
    count=targets=0
    for b in itertools.product(range(t),repeat=D):
        if not any(b):continue
        targets+=1;seen=set();options=[W[a] if a else [(x,)*4 for x in X] for a in b]
        for ws in itertools.product(*options):
            words=list(zip(*ws));vals=list(map(I2,words))
            assert vals[1]-vals[0]==vals[2]-vals[1]==vals[3]-vals[2]!=0
            z=[tuple(C[a] for a in w) for w in words]
            assert z[0]==b and z[1]==(0,)*D and z[2]==z[3] and len(set(z))==3
            outside={vals[0],vals[2],vals[3]};assert len(outside)==3 and not outside&seen;seen|=outside;count+=1
        assert len(seen)==3*2**D
    assert count==targets*2**D;universal.append(dict(D=D,targets=targets,blockers=count))
print(json.dumps(dict(initial_frozen_atom=T,all_271_target_blockers=len(rows),target_39_complete_blockers=sorted(all_blockers),both_individual_bad_AP=[1524,5297,9070,12843],product_support_checks=counts,universal_cyclic_APs=cyclic,universal_base_witnesses=sum(map(len,W.values())),universal_product=universal),sort_keys=True,indent=2))
