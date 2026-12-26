from itertools import product
from fractions import Fraction
from pathlib import Path
import json
from construct import stamp

def binary_obstruction():
    tested=0
    for q in range(5,16,2):
        d=(q-1)//2
        windows=[[(a+j*d)%q for j in range(4)] for a in range(q)]
        assert all(len(set(w))==4 and not (w[1]-w[0]==w[2]-w[1]==w[3]-w[2]) for w in windows)
        assert all(sum(v in w for w in windows)==4 for v in range(q))
        for bits in product((0,1),repeat=q):
            odds=sum(sum(bits[v] for v in w)%2 for w in windows)
            assert odds%2==0 and odds<q
            tested+=1
    return tested

def actual_base_counts():
    tests=0
    for q in range(3,12):
        for t in range(2,min(q,5)+1):
            for D in range(1,5):
                tags=lambda v:tuple(a%t for a in v)
                labels={(tags(v),sum(x*x for x in v)) for v in product(range(q),repeat=D)}
                assert len(labels)>=q*t**(D-1)
                tests+=1
    return tests

def stamp_counts():
    tests=0
    for q in range(33,514,2):
        assert len({(16*x//q,x%2) for x in range(q)})==32
        assert len({stamp(q,x) for x in range(q)})>=32
        tests+=1
    return tests

def exact_comparison():
    assert 3**12>2**19
    assert 3*Fraction(250534,100000)**2<19

def artifacts():
    base=json.loads(Path("compression-result.json").read_text(encoding="utf8"))
    merged=json.loads(Path("merged-result.json").read_text(encoding="utf8"))
    result=[]
    for b,m in zip(base,merged):
        q=b["q"];c=list(map(int,Path(f"color-{q}-2.txt").read_text().split()))
        d=list(map(int,Path(f"merged-{q}-2.txt").read_text().split()))
        assert len(c)==len(d)==b["N"]==m["N"]
        # verify actual quotient and exact realized ranges independently
        quotient={}
        for x,y in zip(c,d):
            if x in quotient:assert quotient[x]==y
            else:quotient[x]=y
        assert len(set(c))==b["local_palette"] and len(set(d))==m["new_colors"]
        assert len(quotient)-len(set(quotient.values()))==m["merged_pairs"]
        lll=list(map(int,Path(f"lll-{q}-color.txt").read_text().split()))
        mapp=list(map(int,Path(f"lll-{q}-map.txt").read_text().split()))
        assert len(lll)==len(c) and len(mapp)==b["local_palette"] and lll==[mapp[x] for x in c]
        assert len(set(lll))==({129:2490,257:5026}[q])
        result.append(dict(q=q,quotient=True,pre_colors=len(set(c)),post_colors=len(set(d)),lll_quotient=True,lll_colors=len(set(lll))))
    return result

if __name__=="__main__":
    exact_comparison()
    print(json.dumps(dict(binary_cases=binary_obstruction(),range_cases=actual_base_counts(),source_stamp_cases=stamp_counts(),quotient_checks=artifacts(),coefficient_comparison="3^12>2^19 and (2.50534)^2<19/3"),indent=2))
