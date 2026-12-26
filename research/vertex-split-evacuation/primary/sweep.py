from pathlib import Path
import subprocess,json,sys
p=Path(__file__).resolve().parent
src=Path(sys.argv[1]);cur=src;lists=p/'lists-257.txt';summary=p/'summary-257.txt';chain=[]
for step in range(8):
 k=len(set(map(int,cur.read_text().split())))
 rows=[]
 for line in summary.read_text(encoding='utf-8-sig').splitlines():
  if line.count(',')!=4 or not line[0].isdigit():continue
  a,b,c,d,e=map(int,line.split(','))
  if c==0:rows.append((b,a))
 if not rows:print('all classes frozen',k);break
 success=False
 for size,target in sorted(rows)[:5]:
    out=p/f'split-{k}-target{target}.txt'
    result=subprocess.run([sys.executable,'-B',str(p/'solve.py'),str(cur),str(lists),str(out),'--target',str(target)],capture_output=True,text=True)
    assert result.returncode==0,result.stderr
    o=json.loads(result.stdout);print(o,flush=True)
    if o['sat']:
      c=list(map(int,out.read_text().split()));assert len(set(c))==k-1 and target not in c
      final=p/f'final-{k-1}.txt';final.write_text(' '.join(str(x-(x>target)) for x in c)+'\n',encoding='utf-8',newline='\n')
      chain.append({'source_palette':k,'target':target,'source_file':cur.name,'moves_file':out.with_suffix('.moves.json').name,'solver_receipt':out.with_suffix('.solver.json').name,'normalized_file':final.name})
      (p/'chain-257.json').write_text(json.dumps(chain,indent=2)+'\n',encoding='utf-8')
      cur=final;lists=p/f'lists-{k-1}.txt';summary=p/f'summary-{k-1}.txt'
      result=subprocess.run([str(p/'unary.exe'),str(cur),str(lists)],capture_output=True,text=True)
      assert result.returncode==0,result.stderr;summary.write_text(result.stdout,encoding='utf-8',newline='\n')
      print(result.stdout.splitlines()[-1],flush=True)
      success=True;break
 if not success:print('bounded candidate budget exhausted',k);break
print('final',cur.name,flush=True)
