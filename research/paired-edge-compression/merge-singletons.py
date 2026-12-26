from pathlib import Path
from collections import Counter
import json

def merge(c):
    occ=Counter(c);N=len(c)
    replace={};accepted=[]
    for a in range(0,N-1,3):
        u,v=c[a:a+2]
        if u==v or occ[u]!=1 or occ[v]!=1:continue
        # Adjacent singleton pair only appears together in four-term
        # positive-step APs with d=1. Reject every pair that appears in
        # a pre-existing three-color AP. Starts may differ only by >=3.
        windows=[c[s:s+4] for s in range(max(0,a-2),min(a,N-4)+1)]
        assert all(len(set(w))>=3 for w in windows)
        if any(len(set(w))<4 for w in windows):continue
        replace[v]=u;accepted.append(a)
    assert all(b-a>=3 for a,b in zip(accepted,accepted[1:]))
    out=[];table={}
    for a in c:
        x=replace.get(a,a)
        if x not in table:table[x]=len(table)
        out.append(table[x])
    assert len(table)==len(occ)-len(accepted)
    return out,len(occ),len(accepted),accepted

def main():
    result=[]
    for q in (129,257):
        base=Path(f"color-{q}-2.txt")
        c=list(map(int,base.read_text(encoding="utf8").split()))
        out,b,k,starts=merge(c)
        Path(f"merged-{q}-2.txt").write_text(" ".join(map(str,out))+"\n",encoding="utf8",newline="\n")
        result.append(dict(q=q,N=len(c),previous_colors=b,merged_pairs=k,new_colors=b-k,accepted_starts_sha256=__import__("hashlib").sha256(" ".join(map(str,starts)).encode()).hexdigest(),scope="non-base-preserving safe quotient, finite only"))
    print(json.dumps(result,indent=2))
if __name__=="__main__":main()
