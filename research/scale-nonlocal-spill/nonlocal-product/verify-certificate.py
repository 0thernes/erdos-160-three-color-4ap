from pathlib import Path
import json,csv,itertools,collections,hashlib
def edges(p):return [tuple(map(int,l.split(','))) for l in Path(p).read_text().splitlines() if l]
E=edges('missing-D3.csv');V={v for a,b in E for v in (a,b)}
assert len(E)==len(set(E))==477 and len(V)==367
adj=collections.defaultdict(set)
for a,b in E:assert 0<=a<b<18**3;adj[a].add(b);adj[b].add(a)
assert all(not adj[a]&adj[b] for a,b in E)
conf={}
for r in csv.DictReader(open('conflicts-D3.csv',newline='')):
    i,j,k=[int(r[x]) for x in ('i','j','kind')];assert 0<=i<j<len(E) and k in (0,1)
    assert (i,j) not in conf;conf[i,j]=k
assert {ij for ij,k in conf.items() if k==0}=={(i,j) for i,j in itertools.combinations(range(len(E)),2) if set(E[i])&set(E[j])}
assert sum(k==1 for k in conf.values())==11
cert=json.load(open('matching-certified.json'));sel=set(cert['selected'])
assert len(sel)==119 and len(sel)==len(cert['selected']) and all(0<=i<len(E) for i in sel)
assert all((i,j) not in conf for i,j in itertools.combinations(sorted(sel),2))
assert [E[i] for i in sorted(sel)]==list(map(tuple,cert['edges']))
stats=collections.Counter()
def check_tree(tree,removed):
    stats['nodes']+=1
    if 'leaf' in tree:
        stats['leaves']+=1;leaf=tree['leaf'];S=set(leaf['vertices']);assert S<=V
        A={v:set() for v in V-S}
        for i,(x,y) in enumerate(E):
            if i not in removed and x in A and y in A:A[x].add(y);A[y].add(x)
        todo=set(A);sizes=[]
        while todo:
            w=todo.pop();stack=[w];n=0
            while stack:
                x=stack.pop();n+=1
                for y in A[x]&todo:todo.remove(y);stack.append(y)
            sizes.append(n)
        bound=len(S)+sum(n//2 for n in sizes)
        assert bound==leaf['bound']<120 and sorted(sizes)==leaf['component_sizes']
        stats['max_leaf_bound']=max(stats['max_leaf_bound'],bound)
        return
    i,j=tree['conflict'];assert conf[i,j]==1 and i not in removed and j not in removed
    assert len(tree['children'])==2
    check_tree(tree['children'][0],removed|{i});check_tree(tree['children'][1],removed|{j})
check_tree(cert['upper_tree'],set())
# Quotient maps of lex product color labels.
def quotient(n,merges):
    c=list(range(n))
    for a,b in merges:assert c[a]==a and c[b]==b;c[b]=a
    d={}
    return [d.setdefault(z,len(d)) for z in c]
maps={}
for filename,n,merge in [('ordinary-D3-map.txt',18**3,[E[i] for i in sorted(sel)]),('ordinary-D2-map.txt',18**2,edges('missing-D2.csv'))]:
    c=quotient(n,merge);Path(filename).write_text(' '.join(map(str,c))+'\n',encoding='ascii');maps[filename]=dict(palette=len(set(c)),sha256=hashlib.sha256(Path(filename).read_bytes()).hexdigest())
# Cyclic D3 star+isolated edge: all disjoint pairs are compatible.
CE=edges('cyclic-missing-D3.csv');assert len(CE)==6 and edges('cyclic-missing-D2.csv')==[]
cc={(int(r['i']),int(r['j'])):int(r['kind']) for r in csv.DictReader(open('cyclic-conflicts-D3.csv',newline=''))}
assert set(cc)=={(i,j) for i,j in itertools.combinations(range(6),2) if set(CE[i])&set(CE[j])}
assert all(k==0 for k in cc.values())
degree=collections.Counter(v for e in CE for v in e);assert sorted(degree.values())==[1]*7+[5]
assert len({x for e in CE for x in e})==8
cs=[0,1];assert tuple(cs) not in cc
c=quotient(18**3,[CE[i] for i in cs]);assert len(set(c))==5830
Path('cyclic-D3-map.txt').write_text(' '.join(map(str,c))+'\n',encoding='ascii');maps['cyclic-D3-map.txt']=dict(palette=len(set(c)),sha256=hashlib.sha256(Path('cyclic-D3-map.txt').read_bytes()).hexdigest())
# Explicit wrap blocker for both ordinary D2 merges, independent modular pair incidence.
C=json.load(open('digit-map.json'))['c'];q=127;N=q*q
A=collections.defaultdict(list);source=[]
for x in range(N):
 z=C[x%q]+18*C[x//q];source.append(z);A[z].append(x)
wrap=[]
for a,b in edges('missing-D2.csv'):
 found=None
 for x,y,i,j in itertools.product(A[a],A[b],range(4),range(4)):
    if i==j:continue
    d=(y-x)*pow(j-i,-1,N)%N
    if not d:continue
    start=(x-i*d)%N;w=[(start+k*d)%N for k in range(4)];z=[source[v] for v in w]
    if len(set(z))==3:
        found=dict(pair=[a,b],start=start,step=d,vertices=w,labels=z);break
 assert found is not None;wrap.append(found)
# Cross-check D2 canonical source and direct quotient witness vs lex mapping partitions.
src=list(map(int,Path('source-product.txt').read_text().split()));w=list(map(int,Path('quotient-witness.txt').read_text().split()))
def canon(xs):
 d={};return [d.setdefault(x,len(d)) for x in xs]
assert canon(source)==src
m=list(map(int,Path('ordinary-D2-map.txt').read_text().split()))
assert canon(m[z] for z in source)==w
print(json.dumps(dict(D3_nodes=stats['nodes'],D3_leaves=stats['leaves'],D3_max_leaf_bound=stats['max_leaf_bound'],D3_selected=len(sel),D3_missing_edges=len(E),D3_conflicts=len(conf),D3_cyclic_selected=cs,maps=maps,ordinary_D2_cyclic_wrap_blockers=wrap),sort_keys=True,indent=2))
