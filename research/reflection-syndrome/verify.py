from collections import Counter
from itertools import product
import json, random, hashlib

def stamp(q,a):
    return (16*a//q,a%2,(a+1).bit_length()-1,(q-a).bit_length()-1)
def stamp_actual(q,a):
    c,p,l,r=stamp(q,a)
    return c,p,l%3,r%3
def nonparity(q,a):
    c,_,l,r=stamp_actual(q,a)
    return c,l,r
def longest(q):
    lo=(q+3)//4; hi=3*q//4; start=lo; best=(lo,lo)
    for a in range(lo+1,hi+1):
        if nonparity(q,a)!=nonparity(q,a-1):
            if a-start>best[1]-best[0]+1: best=start,a-1
            start=a
    if hi-start+1>best[1]-best[0]+1: best=start,hi
    return best
def add(x,y): return tuple(a+b for a,b in zip(x,y))
def sub(x,y): return tuple(a-b for a,b in zip(x,y))
def norm(x): return sum(a*a for a in x)
def vec(m,v,t): return tuple(m+t*a for a in v)
def integer(q,x): return sum(a*q**i for i,a in enumerate(x))
def check_ap(q,m,v,score):
    assert any(v)
    x=[vec(m,v,t) for t in (-6,-2,2,6)]
    assert all(0<=a<q and stamp_actual(q,a)==stamp_actual(q,m) for z in x for a in z)
    z=[integer(q,y) for y in x]
    assert z[1]-z[0]==z[2]-z[1]==z[3]-z[2]!=0
    s=list(map(score,x))
    assert s[0]==s[3] and s[1]==s[2]
    return z

counts=Counter()
minimum=10**9
for q in range(5,4098,2):
    lo,hi=longest(q); length=hi-lo+1
    assert 40*length>=q-1
    m=(lo+hi)//2; R=(length-1)//12
    assert all(0<=m+2*t<q and stamp_actual(q,m+2*t)==stamp_actual(q,m) for t in range(-3*R,3*R+1))
    if q>=1025:
        assert R>=1 and 960*(R+1)>=q
        minimum=min(minimum,R)
    counts['source_odd_radices']+=1
    counts['source_even_offsets']+=6*R+1

rng=random.Random(16026)
q=2049
lo,hi=longest(q); m=(lo+hi)//2; R=min(2,(hi-lo)//12)
assert R>=1
first={}
for D in range(2,7):
    for mod in [2,3,4,5,6,8,9,12]:
        for trial in range(10):
            # arbitrary cross-coordinate quadratic coefficients, exact norm separate.
            a=[rng.randrange(mod) for i in range(D)]
            b=[[rng.randrange(mod) for j in range(D)] for i in range(D)]
            def score(x): return (norm(x), (sum(a[i]*x[i] for i in range(D))+sum(b[i][j]*x[i]*x[j] for i in range(D) for j in range(D)))%mod)
            seen={}
            for w in product(range(R+1),repeat=D):
                key=(sum(w), (score(vec(m,w,2))[1]-score(vec(m,w,-2))[1])%mod)
                # Verify the odd-part relation even without collision.
                assert (score(vec(m,w,6))[1]-score(vec(m,w,-6))[1]-3*key[1])%mod==0
                counts['quadratic_odd_part']+=1
                if key in seen:
                    v=sub(w,seen[key])
                    z=check_ap(q,m,v,score)
                    counts['quadratic_collision_AP']+=1
                    first.setdefault('quadratic',dict(q=q,D=D,mod=mod,a=a,b=b,v=v,integer_AP=z))
                else: seen[key]=w
            counts['quadratic_instances']+=1

for D in range(2,11):
    for mod in [2,3,4,5,6,8,9]:
        for trial in range(6):
            f=[{m+t:rng.randrange(mod) for t in (-6,-2,0,2,6)} for _ in range(D)]
            def score(x): return norm(x),sum(f[i][a] for i,a in enumerate(x))%mod
            seen={}
            for w in product(range(2),repeat=D):
                key=(sum(w),*( (score(vec(m,w,t))[1]-score(vec(m,w,-t))[1])%mod for t in (2,6) ))
                counts['lookup_subsets']+=1
                if key in seen:
                    v=sub(w,seen[key])
                    z=check_ap(q,m,v,score)
                    counts['lookup_collision_AP']+=1
                    first.setdefault('lookup',dict(q=q,D=D,mod=mod,f=f,v=v,integer_AP=z))
                else: seen[key]=w
            counts['lookup_instances']+=1

# Cross-coordinate permutation obstruction (no stamps needed).
for q0 in range(4,101):
    for D in range(2,9):
        words=[(t,3-t)+(0,)*(D-2) for t in range(4)]
        assert sorted(words[0])==sorted(words[3]) and sorted(words[1])==sorted(words[2])
        z=list(map(lambda x:integer(q0,x),words))
        assert z[1]-z[0]==z[2]-z[1]==z[3]-z[2]!=0
        counts['permutation_AP']+=1

# Negative controls: raw norm is not a general proof on ternary colors; odd
# offsets violate parity stamp. Cubic score is not in quadratic odd-part class.
assert stamp_actual(q,m+1)!=stamp_actual(q,m)
assert (m+6)**3-(m-6)**3 != 3*((m+2)**3-(m-2)**3)
# If only inner antisymmetric difference is tracked, outer equality may fail.
f0={m-6:0,m-2:0,m+2:1,m+6:3}; f1={m-6:0,m-2:0,m+2:1,m+6:4}
v=(1,-1)
def lookup_control(x): return norm(x),f0[x[0]]+f1[x[1]]
x=[vec(m,v,t) for t in (-6,-2,2,6)]
assert lookup_control(x[1])==lookup_control(x[2]) and lookup_control(x[0])!=lookup_control(x[3])
counts['negative_controls']=3
print(json.dumps(dict(counts=counts,min_R_q_ge_1025=minimum,first_witnesses=first),sort_keys=True,indent=2))
