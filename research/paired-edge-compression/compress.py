from pathlib import Path
from collections import defaultdict
from itertools import product
import json
from construct import instance, stamp, cubic_colors

def freeze(x):
    return tuple(map(freeze,x)) if isinstance(x,list) else x

def solve(data):
    variables={row[0]:freeze(row[1]) for row in data["var_data"]}
    classes={v:k[0] for v,k in variables.items()}
    events=[tuple(tuple(x) for x in event) for event in data["events_data"]]
    assert data["all_classes_disjoint"] and data["ap_count"]==len(events)
    # This concrete tested instance's event class components are disjoint.
    # No asymptotic disjointness assertion.
    # A singleton constraint forces a class; for a two-pair event either endpoint is enough.
    seen=set()
    labels={v:0 for v in variables}
    chosen=[]
    for e in events:
        involved={classes[v] for pair in e for v in pair}
        assert not seen.intersection(involved)
        seen.update(involved)
        pair=e[0]
        assert classes[pair[0]]==classes[pair[1]]
        labels[pair[1]]=1
        chosen.append(pair)
    assert all(any(labels[u]!=labels[v] for u,v in e) for e in events)
    # Exact within the preserved-base refinement family, since disjoint base classes
    # each event imposes at least one split and the witness pays precisely one split.
    labelmap={variables[v]:b for v,b in labels.items()}
    q,d=data["q"],data["d"];N=data["N"];p,c,fine=cubic_colors(N)
    assert p==data["prime"] and tuple(c)==tuple(data["cubic"])
    tags=[stamp(q,a) for a in range(q)]
    colors=[];dictionary={}
    for a in range(N):
        v=tuple(a//q**i%q for i in range(d))
        b=(tuple(tags[x] for x in v),sum(x*x for x in v))
        label=(b,labelmap.get((b,fine(a)),0))
        if label not in dictionary:dictionary[label]=len(dictionary)
        colors.append(dictionary[label])
    assert len(dictionary)==data["base_classes"]+len(events)
    return colors,dict(N=N,q=q,d=d,base_classes=data["base_classes"],events=len(events),one_pair=data["one_pair"],two_pair=data["two_pair"],local_palette=len(dictionary),extra=len(events),scope="exact minimal additional palette among base-preserving refinements for this finite instance; not global h optimum")

def main():
    rows=[]
    for q,d in [(129,2),(257,2)]:
        # Reconstruct exact events, do not trust cached instance.
        data=instance(q,d)
        colors,result=solve(data)
        Path(f"color-{q}-{d}.txt").write_text(" ".join(map(str,colors))+"\n",encoding="utf8",newline="\n")
        rows.append(result)
    print(json.dumps(rows,indent=2))
if __name__=="__main__":main()
