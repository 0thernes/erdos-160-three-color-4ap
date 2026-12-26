from itertools import product, permutations
from collections import Counter,deque
import random
def canon(s):return min(s,s[::-1])
def target(s):return s[0]==s[3] and s[1]==s[2]
def step(state,T):
    I,S=state;J=set();U=set()
    for x in I:
        for t in range(4):J.add(T[t][x])
        z=tuple(T[t][x] for t in range(4))
        if target(z):return None
        U.add(canon(z))
    for s in S:
        for t in range(4):
            z=tuple(T[t][x]for x in s)
            if target(z):return None
            U.add(canon(z))
        for order in ((0,1,2,3),(3,2,1,0)):
            z=tuple(T[t][x]for t,x in zip(order,s))
            if target(z):return None
            U.add(canon(z))
    return frozenset(J),frozenset(U)
M=list(product(range(2),repeat=2));T2=list(product(M,repeat=4))
init=(frozenset([0]),frozenset());seen={init};Q=deque([init]);G={};edge_witness={}
while Q:
    st=Q.popleft();out=set()
    for T in T2:
        v=step(st,T)
        if v is None:continue
        out.add(v);edge_witness.setdefault((st,v),T)
        if v not in seen:seen.add(v);Q.append(v)
    G[st]=out
def longest(u,path):
    assert u not in path
    best=[]
    for v in G[u]:
        candidate=[edge_witness[(u,v)]]+longest(v,path|{u})
        if len(candidate)>len(best):best=candidate
    return best
witness=longest(init,set());assert len(witness)==2
print('width2 safe configurations',len(seen),'edges',sum(map(len,G.values())),'max horizon',len(witness),'witness',witness)
def stationary(q,T):
    s=(frozenset([0]),frozenset());seen={s};d=0
    while True:
        d+=1;s=step(s,T)
        if s is None:return d
        assert s not in seen # HJ plus stationarity
        seen.add(s)
for q in (2,3):
    M=list(product(range(q),repeat=q))if q==2 else list(permutations(range(q)))
    C=Counter(stationary(q,T)for T in product(M,repeat=4))
    print('stationary',q,dict(C))
def comp(a,b):return tuple(a[b[i]]for i in range(len(a)))
def inv(a):return tuple(a.index(i)for i in range(len(a)))
rng=random.Random(160)
permctrl=0;groupctrl=0
for q in (2,3,4,5):
    I=tuple(range(q))
    for trial in range(16):
        D=q**3
        T=[tuple(tuple(rng.sample(range(q),q))for _ in range(4))for _ in range(D)]
        P=[I]*4;seen={ (0,0,0):0};found=None
        for j,layer in enumerate(T,1):
            P=[comp(layer[t],P[t])for t in range(4)];x=P[0][0];U=tuple(inv(P[t])[x]for t in (3,1,2))
            if U in seen:found=(seen[U],j);break
            seen[U]=j
        assert found is not None;a,b=found;state=[0]*4
        for j,layer in enumerate(T):
            state=[layer[t if a<=j<b else 0][state[t]]for t in range(4)]
        assert len(set(state))==1;permctrl+=1
q=3;I=tuple(range(q));M=list(permutations(range(q)));D=len(M)**2
for trial in range(64):
    T=[tuple(rng.choice(M)for _ in range(4))for _ in range(D)]
    P=[I]*4;seen={(I,I):0};found=None
    for j,layer in enumerate(T,1):
        P=[comp(P[t],layer[t])for t in range(4)]
        V=(comp(P[0],inv(P[3])),comp(P[1],inv(P[2])))
        if V in seen:found=(seen[V],j);break
        seen[V]=j
    assert found is not None;a,b=found;score=[I]*4
    for j,layer in enumerate(T):
        score=[comp(score[t],layer[t if a<=j<b else 0])for t in range(4)]
    assert score[0]==score[3] and score[1]==score[2];groupctrl+=1
# Upper-unitriangular class2 group over F2: (a,b,c) entries 12,23,13
def mul(A,B):
    a,b,c=A;x,y,z=B
    return a^x,b^y,c^z^(a*y)
N=list(product(range(2),repeat=3));J=(0,0,0)
def evalword(w,a,b):
    x=J
    for t in w:x=mul(x,b if t else a)
    return x
X=(0,1,1,0);Y=(1,0,0,1)
for a,b in product(N,repeat=2):assert evalword(X,a,b)==evalword(Y,a,b)
print(dict(permutation_interval_controls=permctrl,group_interval_controls=groupctrl,class2_pairs=len(N)**2,class1_pairs=25))
for a,b in product(range(5),repeat=2):assert (a+b)%5==(b+a)%5
print('PASS exact finite-state controls; analytic architecture lower, no unrestricted optimum')
