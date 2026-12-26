from pathlib import Path
from itertools import combinations
from collections import Counter
import csv,hashlib,json
p=Path(__file__).resolve().parent;q=p.parent/'Dot-Erdos160-DirectTwoBitEleven-2026-12-26';m=q/'SHA256SUMS';assert hashlib.sha256(m.read_bytes()).hexdigest()=='357620f80ef9eb7020a666ef7c9ce5b7974a6be2aadb300cf1672ad1aeadad17'
for ln in m.read_text().splitlines():
 h,fn=ln.split('  ',1);assert hashlib.sha256((q/fn).read_bytes()).hexdigest()==h
A=[(int(z['a0']),int(z['a1']))for z in csv.DictReader((q/'rows.csv').open())];D=11;n=len(A);assert n==1<<D
lab=lambda b,s:((A[b][0]&s).bit_count()%2)|(((A[b][1]&s).bit_count()%2)<<1)
def word(b,s):
 t=[3*((s>>j)&1)if b>>j&1 else 1+((s>>j)&1)for j in range(D)];digit=[z for a in t for z in(a,3-a)];return sum(z*11**j for j,z in enumerate(digit)),sum(z*z for z in digit)
seen=set();dirs=set();sides=Counter()
for row in csv.DictReader((p/'witnesses.csv').open()):
 b,d,t,w,l,h,s=(int(row[k])for k in ('mask','difference','other_mask','W','label_first','label_second','sign'));assert b!=t and w==b^t and (b&t)in(b,t) and d in (1,2,3) and l<h and l^h==d
 low,high=min(b,t),max(b,t);sides[b==low]+=1
 assert lab(b,s)==l and lab(b,s^w)==h and lab(t,s)==lab(t,s^w)
 words=[word(i,j)for i,j in ((high,s),(low,s),(low,s^w),(high,s^w))];x,y,z,r=[i[0]for i in words];assert y-x==z-y==r-z!=0 and words[0][1]==words[3][1]>words[1][1]==words[2][1]
 # Replace the specified unordered pair by common representative only at b; both endpoint pairs now equal, so exactly two norm+label colors.
 merged=lambda k,z: l if k==b and z==h else z
 labels=[(v[1],merged(i,lab(i,j)))for v,(i,j)in zip(words,((high,s),(low,s),(low,s^w),(high,s^w)))];assert len(set(labels))==2
 key=(b,l,h);assert key not in seen;seen.add(key);dirs.add((b,d))
assert seen==set((b,l,h)for b in range(n)for l,h in combinations(range(4),2));assert len(dirs)==3*n
print(json.dumps({'mask_rows':n,'one_sided_differences':len(dirs),'all_mask_specific_unordered_pairs':len(seen),'actual_proper_AP_merge_failures':len(seen),'merged_inner_witnesses':sides[True],'merged_outer_witnesses':sides[False]},indent=2,sort_keys=True))
