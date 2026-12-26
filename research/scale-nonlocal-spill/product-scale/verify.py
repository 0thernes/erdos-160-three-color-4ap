from pathlib import Path
import json,itertools,collections,hashlib
C=json.load(open('old-gadget.json'))['c'];G=json.load(open('new-gadget.json'))['c'];q=len(C);assert q==127==len(G)
assert set(C)==set(range(24)) and set(G)==set(range(18))
Z={i for i,a in enumerate(C) if a==0};assert Z=={42,84,104,113}=={i for i,a in enumerate(G) if a==0}
for c in [C,G]:
 assert all(len({c[(a+i*d)%q] for i in range(4)})>=3 for a in range(q) for d in range(1,q))
J=len(set(zip(C,G)));assert J==102
N=q*q
def tuples(m0,m1):return [(m0[v%q],m1[v//q]) for v in range(N)]
def canon(z):
 ids={}
 return [ids.setdefault(a,len(ids)) for a in z]
# Source atom T=0 is whole zero tuple class; all other vertices singleton.
atoms=[0 if (v%q in Z and v//q in Z) else v+1 for v in range(N)]
A=sorted(set(atoms));rep={}
for v,t in enumerate(atoms):rep.setdefault(t,v)
assert len(A)==N-16+1
def atom_colors(word):
 out={}
 for t,l in zip(atoms,word):assert out.setdefault(t,l)==l
 return out
initial=canon(tuples(C,C))
state=atom_colors(initial)
logs=[];stages=[];next_id=max(state.values())+1
def groups(mapping):
 d=collections.defaultdict(list)
 for t,a in mapping.items():d[a].append(t)
 return d
for stage,(m0,m1) in enumerate([(G,C),(G,G)]):
 target=atom_colors(tuples(m0,m1));before=state.copy()
 old_groups=groups(before);common=len({(before[t],target[t]) for t in A})
 peak=len(old_groups);count=collections.Counter(state.values());split=0;merge=0
 # Split into old/target intersections, keeping one old label per old class.
 for old,Ts in old_groups.items():
    chunks=collections.defaultdict(list)
    for t in Ts:chunks[target[t]].append(t)
    keep=target[0] if 0 in Ts else next(iter(chunks))
    for z,chunk in chunks.items():
        if z==keep:continue
        b=next_id;next_id+=1
        for t in chunk:
            assert t!=0 and state[t]==old
            logs.append((stage,'S',t,old,b));state[t]=b;count[old]-=1;count[b]+=1;split+=1
    peak=max(peak,sum(v>0 for v in count.values()))
 assert peak==common and len(groups(state))==common
 # Merge intersections within target classes.
 bytarget=collections.defaultdict(list)
 for b,Ts in groups(state).items():
    z=target[Ts[0]];assert all(target[t]==z for t in Ts)
    bytarget[z].append((b,Ts))
 for z,blocks in bytarget.items():
    keep=state[0] if z==target[0] else blocks[0][0]
    for old,Ts in blocks:
        if old==keep:continue
        for t in Ts:
            assert t!=0 and state[t]==old
            logs.append((stage,'M',t,old,keep));state[t]=keep;count[old]-=1;count[keep]+=1;merge+=1
 assert canon(state[t] for t in atoms)==canon(tuples(m0,m1))
 stages.append(dict(stage=stage+1,before=len(old_groups),peak=peak,after=len(groups(state)),split_moves=split,merge_moves=merge,T_unchanged=state[0]==before[0]))
# Independent structural replay from stored log; explicitly verify invariant per operation
Path('refinement-log.csv').write_text('stage,phase,atom,old,new\n'+'\n'.join(','.join(map(str,row)) for row in logs)+'\n',encoding='ascii')
def structural_replay():
    x=atom_colors(initial);line=0;zero_name=x[0]
    for stage,(m0,m1) in enumerate([(G,C),(G,G)]):
        before=x.copy();target=atom_colors(tuples(m0,m1));origins={a:before[t] for t,a in x.items()};cnt=collections.Counter(x.values());current_phase='S';targets={};peak=sum(v>0 for v in cnt.values())
        while line<len(logs) and logs[line][0]==stage:
            _,phase,t,a,b=logs[line];assert t!=0 and x[t]==a and a!=b
            if phase=='S':
                assert current_phase=='S'
                if cnt[b]:assert origins[b]==before[t]
                else:origins[b]=before[t]
                assert origins[a]==before[t]
            else:
                assert phase=='M'
                if current_phase=='S':
                    for v,z in x.items():assert targets.setdefault(z,target[v])==target[v]
                    current_phase='M'
                assert targets[a]==targets[b]==target[t]
            cnt[a]-=1;cnt[b]+=1;x[t]=b;peak=max(peak,sum(v>0 for v in cnt.values()));line+=1
        assert x[0]==zero_name and canon(x[t] for t in atoms)==canon(tuples(m0,m1))
        assert peak==stages[stage]['peak']
    assert line==len(logs)
structural_replay()
# Terminal prefix switches in top digit. Each chosen low actual digit fixes
# a whole terminal context; per-context edits at most 121 singleton atoms.
changed=sum(a!=b for a,b in zip(C,G));assert changed==121
for l in range(q):
    assert all(not (atoms[l+q*h]==0 and C[h]!=G[h]) for h in range(q))
def prefix(k):return canon((C[v%q],G[v//q] if v%q<k else C[v//q]) for v in range(N))
witnesses={'old-product.txt':initial,'half-terminal.txt':prefix(q//2),'full-terminal.txt':prefix(q),'new-product.txt':canon(tuples(G,G))}
for name,z in witnesses.items():Path(name).write_text(' '.join(map(str,z))+'\n',encoding='ascii')
# independent explicit wrong-direction suffix-context counterexample
bad=json.load(open('upper-counterexample.json'));a=bad['a'];d=bad['d'];u=bad['switched_upper_context'];V=[a+i*d for i in range(4)]
old=[(C[v%q],C[v//q]) for v in V];new=[(G[v%q],C[v//q]) for v in V];partial=[(G[v%q] if v//q==u else C[v%q],C[v//q]) for v in V]
assert len(set(old))>=3 and len(set(new))>=3 and len(set(partial))==2
# all prefix-context palette counts, exact no-overhead
counts=[len(set(prefix(k))) for k in range(q+1)];assert max(counts)==24**2 and counts[-1]==24*18
print(json.dumps(dict(q=q,old_palette=24,new_palette=18,common_pairs=J,cyclic_directed_AP_checks=2*q*(q-1),D2_source_atoms=len(A),stages=stages,all_log_rows=len(logs),terminal_contexts=q,terminal_max_support=changed,terminal_max_palette=max(counts),terminal_final_palette=counts[-1],minimum_old_base_class=min(collections.Counter(C).values()),wrong_context_counterexample=bad,witness_sha256={p:hashlib.sha256(Path(p).read_bytes()).hexdigest() for p in witnesses}),sort_keys=True,indent=2))
