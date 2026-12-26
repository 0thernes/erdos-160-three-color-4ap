from itertools import combinations,product
from pathlib import Path
import csv,json,sys
def graph_controls():
  n=5;edges=list(combinations(range(n),2));tested=0
  for mask in range(1<<len(edges)):
    adj=[set() for _ in range(n)]
    for i,(u,v) in enumerate(edges):
      if mask>>i&1:adj[u].add(v);adj[v].add(u)
    U=set(range(n));k=0
    while U:
      v=min(U,key=lambda u:len(adj[u]&U))
      k=max(k,len(adj[v]&U));U.remove(v)
    triangles=[T for T in combinations(range(n),3) if all(v in adj[u] for u,v in combinations(T,2))]
    for weights in product((1,2,3),repeat=n):
      M=max(weights);N=sum(weights)
      lhs=sum(min(weights[u]*weights[v] for u,v in combinations(T,2)) for T in triangles)
      assert lhs<=N*M*(k*(k-1)//2)
      tested+=1
  return tested
def degree_rows(path):
  rows=list(csv.DictReader(Path(path).read_text(encoding='utf-8-sig').splitlines()))
  out=[]
  for row in rows:
    N=int(row['N']);M=int(row['M']);A=int(row['three_label_APs'])+int(row['four_label_APs'])
    assert A==sum(N-3*d for d in range(1,(N-1)//3+1))
    k=0
    while 6*N*M*k*(k-1)//2<A:k+=1
    assert 6*N*M*k*(k-1)//2>=A and (k==0 or 6*N*M*(k-1)*(k-2)//2<A)
    out.append(dict(file=row['file'],N=N,M=M,proper_APs=A,degeneracy_lower=k))
  return out
if __name__=='__main__':
  print(json.dumps(dict(weighted_graph_controls=graph_controls(),witness_degree_lower_bounds=degree_rows(sys.argv[1]),scope='analytic lower on shadow degeneracy; no chi lower or h lower'),indent=2))
