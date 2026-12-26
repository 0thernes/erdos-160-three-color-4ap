from collections import Counter
from fractions import Fraction
from itertools import product
import math,json,csv
from pathlib import Path

def circle_controls():
    tests=0
    for q in range(1,258,2):
        counts=Counter(u*u+v*v for u in range(q) for v in range(q))
        assert counts[0]==1
        assert all(m**3<=512*q*q for m in counts.values())
        tests+=len(counts)
    return tests

def gaussian_divisor_controls(M=20000):
    counts=[0]*(M+1)
    for u in range(math.isqrt(M)+1):
        for v in range(math.isqrt(M-u*u)+1):
            counts[u*u+v*v]+=(1 if u==0 else 2)*(1 if v==0 else 2)
    def bound(t):
        n=t;d=2;ans=4
        while d*d<=n:
            e=0
            while n%d==0:n//=d;e+=1
            if e:ans*=(2*e+1)**2
            d+=1
        if n>1:ans*=9
        return ans
    assert counts[0]==1
    for t in range(1,M+1):assert counts[t]<=bound(t),(t,counts[t],bound(t))
    return M

def stamp_controls():
    source=0
    for q in range(5,514,2):
        s=max(Counter((16*a//q,a%2) for a in range(q)).values())
        assert s<=(q+31)//32
        source+=1
    valid=0;tested=0
    for q in range(5,16,2):
        d=(q-1)//2
        windows=[[(a+j*d)%q for j in range(4)] for a in range(q)]
        for bits in product((0,1),repeat=q):
            tested+=1
            if all(sum(bits[v] for v in w)<=3 for w in windows):
                assert 4*sum(bits)<=3*q
                valid+=1
    return source,tested,valid

def degree_controls():
    p=Path(__file__).resolve().parent/'degree-result.csv'
    rows=list(csv.DictReader(p.read_text(encoding='utf-8-sig').splitlines()))
    for a in rows:
        N=int(a['N']);M=int(a['M']);A3=int(a['three_label_APs']);A4=int(a['four_label_APs'])
        g3=int(a['Gamma3']);g4=int(a['Gamma4_dedup_lower'])
        start3=int(a['start1_distinct_three']);start4=int(a['start1_distinct_four'])
        best4=int(a['best_start_four_APs'])
        exact_total=sum(N-3*d for d in range(1,(N-1)//3+1))
        assert A3+A4==exact_total
        assert A3<=3*N*M and 24*(A3+A4)>=N*N
        assert start3<=g3*(g3-1)//2 and 3*M*(start3+start4)>=(N-1)//3
        assert best4*48>=N and 3*M*g4>=best4
        assert M*144<=N and 144*M*g4>=N
    return len(rows)
def exact_comparisons():
    assert Fraction(250534,100000)**2 < Fraction(20,3)<10
    assert Fraction(250534,100000)**2 < Fraction(19,3)
    assert Fraction(4,3)>1

if __name__=='__main__':
    exact_comparisons()
    s,t,v=stamp_controls()
    print(json.dumps(dict(circle_nonempty_radius_cases=circle_controls(),gaussian_divisor_cases=gaussian_divisor_controls(),
                          source_stamp_q_cases=s,universal_class_binary_subsets_tested=t,
                          subsets_avoiding_all_equal_windows=v,exact_degree_rows=degree_controls(),
                          scope="finite diagnostics only; asymptotic proofs analytic; no h lower"),indent=2))
