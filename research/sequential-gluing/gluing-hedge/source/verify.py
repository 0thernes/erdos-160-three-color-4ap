from itertools import product
from collections import deque
A=[19,30,30,29,20,21,31,10,12,5,11,22,9,10,23,24,24,9,11,6,7,6,5,18,19,18,17,10,29,28,14,15]
core=[(0,2),(2,2),(2,6),(0,6),(0,3),(3,3),(3,7),(0,7)]
def cut(b,w):return (A[b]&w).bit_count()%2
def forbidden(b,bp):return cut(b,b^bp),cut(bp,b^bp)
R={2:(1,0,1),6:(1,1,0),3:(0,0,1),7:(0,1,1)}
def alt(t):return 3 if t==0 else 2
for x,y in core:
    t,r,beta=R[y]
    assert (x==0 and forbidden(x,y)==(t,beta)) or (x==alt(t) and forbidden(x,y)==(r,1-beta))
def left(xs):return (0,1)if xs==(3,0)else (0,0)
def right(ys):
    t=tuple(R[y][0]for y in ys);z=(0,1)if t==(0,0)else (1,1)
    return tuple(R[y][2]if zz else 1-R[y][2]for y,zz in zip(ys,z))
hedge=0
for ((x,y),(u,v)) in product(core,repeat=2):
    a=left((x,u));b=right((y,v))
    assert any((a[i],b[i])!=forbidden(xx,yy)for i,(xx,yy)in enumerate(((x,y),(u,v))))
    hedge+=1
def prune(m):
    n=32**m;q=2**m;full=n-1
    def cc(b,w):return sum(cut((b>>(5*j))&31,(w>>(5*j))&31)<<j for j in range(m))
    E=[];adj=[[]for _ in range(2*n)];cnt=[[0]*q for _ in range(2*n)]
    for b in range(n):
        rest=full^b;w=rest
        while True:
            bp=b|w;u=b;v=n+bp;a=cc(b,w);c=cc(bp,w);i=len(E);E.append((u,v,a,c))
            adj[u].append(i);adj[v].append(i);cnt[u][a]+=1;cnt[v][c]+=1
            if not w:break
            w=(w-1)&rest
    Q=deque(i for i,c in enumerate(cnt)if 0 in c);alive=[True]*(2*n);edge=[True]*len(E)
    while Q:
        i=Q.popleft()
        if not alive[i] or 0 not in cnt[i]:continue
        alive[i]=False
        for j in adj[i]:
            if not edge[j]:continue
            edge[j]=False;u,v,a,c=E[j];oth,label=(v,c)if u==i else(u,a);cnt[oth][label]-=1
            if cnt[oth][label]==0:Q.append(oth)
    L={i for i in range(n)if alive[i]};R={i-n for i in range(n,2*n)if alive[i]}
    K={(u,v-n,a,c)for (u,v,a,c),on in zip(E,edge)if on}
    print('glue',m,'total',len(E),'core',len(K),'left',len(L),'right',len(R))
    return L,R,K
L,R,K=prune(1);L2,R2,K2=prune(2)
assert L2=={u+32*v for u,v in product(L,repeat=2)}
assert R2=={u+32*v for u,v in product(R,repeat=2)}
assert K2=={(u+32*U,v+32*V,a+2*AA,c+2*CC)for (u,v,a,c),(U,V,AA,CC)in product(K,repeat=2)}
print('hedge compatible pairs',hedge)
print('PASS exact core hedge and pruning tensorization; full extension unresolved')
