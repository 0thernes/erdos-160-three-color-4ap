"""Independent finite diagnostics for reconstructed proof; no asymptotic proof inferred from samples."""
import hashlib, itertools, json
from fractions import Fraction

def tag(q,a): return (16*a//q, a%2, (a+1).bit_length()-1, (q-a).bit_length()-1)
def stamp(q,a):
    b,p,l,r=tag(q,a)
    return b,p,l%3,r%3

def pair_patterns(t):
    a,b,c,d=t
    return (a==b and c==d, a==c and b==d, a==d and b==c)

def digit_checks():
    triples=pairs=0; pair_hits=[0,0,0]
    for q in range(3,130,2):
        tags=[stamp(q,a) for a in range(q)]
        for a in range(q):
            for d in range(q):
                for k in (1,2):
                    b=(a+d)%q;c=(a+(k+1)*d)%q
                    if tags[a]==tags[b]==tags[c]:
                        assert k*a+c-(k+1)*b==0
                        triples+=1
                v=[(a+j*d)%q for j in range(4)]
                pp=pair_patterns([tags[x] for x in v])
                if any(pp):
                    assert v[0]+v[2]==2*v[1] and v[1]+v[3]==2*v[2]
                    pairs+=1
                    pair_hits=[x+int(y) for x,y in zip(pair_hits,pp)]
    # even modulus violates odd-base pair claim
    v=[0,8,0,8];assert pair_patterns([stamp(16,x) for x in v])[1] and v[0]+v[2]!=2*v[1]
    # coarse-only AABB wraps, exact full stamp removes it
    defect=None
    for q in range(17,130,2):
        for a in range(q):
            for d in range(1,q):
                v=[(a+j*d)%q for j in range(4)]
                if pair_patterns([16*x//q for x in v])[0] and v[0]+v[2]!=2*v[1]:
                    defect=(q,a,d,v);break
            if defect:break
        if defect:break
    assert defect and not pair_patterns([stamp(defect[0],x) for x in defect[3]])[0]
    return dict(triple_equal_stamp_cases=triples,pair_pattern_cases=pairs,hits=pair_hits,coarse_only_negative=defect)

def bucket(B,u):
    half=B//2; off=4*(B.bit_length())
    x=u if u<half else B-1-u
    raw=x if x<4 else 4*(x.bit_length()-1)+(x-(1<<(x.bit_length()-1)))//(1<<(x.bit_length()-3))
    return 2*(raw+(0 if u<half else off))+u%2

def buckets():
    checked=0
    for B in range(8,257):
        groups={}
        for u in range(B):
            b=bucket(B,u);assert 0<=b<16*B.bit_length();groups.setdefault(b,[]).append(u)
        for group in groups.values():
            for u,v in itertools.product(group,repeat=2):
                assert u%2==v%2 and 3*abs(v-u)<=min(u,B-1-u)
                checked+=1
    return checked

def mul(x,y,p,c):
    z=[0]*5
    for i,j in itertools.product(range(3),repeat=2):z[i+j]+=x[i]*y[j]
    for i in (4,3):
        for j in range(3):z[i-3+j]-=z[i]*c[j]
    return tuple(t%p for t in z[:3])

def pwr(x,e,p,c):
    y=(1,0,0)
    while e:
        if e&1:y=mul(y,x,p,c)
        x=mul(x,x,p,c);e//=2
    return y

def prime_colors(p):
    c=next(c for c in itertools.product(range(p),repeat=3) if all((x**3+c[2]*x*x+c[1]*x+c[0])%p for x in range(p)))
    norms={}
    for x in itertools.product(range(p),repeat=3):
        n=pwr(x,p*p+p+1,p,c)
        assert n[1:]==(0,0) and (n[0]==0)==(x==(0,0,0));norms[x]=n[0]
    Q=p**4; col=[]
    for a in range(Q):
        ds=tuple(a//p**i%p for i in range(4))
        col.append(tuple(3*x//p for x in ds[:3])+((ds[3]+norms[ds[:3]])%p,))
    checked=0
    for a in range(Q):
        for d in range(1,Q):
            assert not(col[a]==col[(a+3*d)%Q] and col[(a+d)%Q]==col[(a+2*d)%Q])
            checked+=1
    return dict(p=p,irreducible_coefficients=c,cyclic_progressions=checked,palette=len(set(col)))

def thirds():
    n=0
    for p in range(5,130):
        for a,d in itertools.product(range(p),repeat=2):
            v=[(a+t*d)%p for t in range(4)]
            b=[3*x//p for x in v]
            if b[0]==b[3] and b[1]==b[2]:
                c=(a+d)//p
                assert [(a+j*d)//p for j in (1,2,3)]==[c,2*c,3*c]
                n+=1
    return n

def sign_controls():
    n=0
    for d in range(1,5):
        for v in itertools.product(range(-2,3),repeat=d):
            s=sum(x*x for x in v)
            if not s:continue
            values=[sum(a*b for a,b in zip(v,w)) for w in itertools.product((-1,1),repeat=d)]
            m2=Fraction(sum(x*x for x in values),len(values)*s);m4=Fraction(sum(x**4 for x in values),len(values)*s*s)
            assert m2==1 and m4==3-2*Fraction(sum(x**4 for x in v),s*s)
            assert 1-m2/4+m4/32<=Fraction(27,32)
            n+=1
    return n

def parameter_controls():
    for j in range(10,61):
        k=2**j;m=k*j;n=10**8*k*k;D=m*n
        assert j<=k//16 and m>=4*k and D<=2**(27+4*j)
        assert 57+9*j+2*k<=10*k
        assert 31+5*j<=2*k
        assert 10*m*k*D>=6*k*D+2
        assert 31+5*j<=10**11*k-1
        assert 30+6*j<=50*j
        assert 30+5*j <= 100*k
        assert 79+10*j+2*k <= 100*k
        assert 9*512 < 68**2
        assert 1001+6800000000*k < (10**11*k-3)//2
    return 51

def main():
    result=dict(digit=digit_checks(),dyadic_bucket_pairs=buckets(),thirds_cases=thirds(),
        cubic_cyclic=[prime_colors(5),prime_colors(7)],sign_moment_controls=sign_controls(),parameter_cases=parameter_controls(),
        scope="exact finite controls only; full all-N proof is analytic and separate")
    print(json.dumps(result,indent=2))
if __name__=="__main__": main()
