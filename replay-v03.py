"""Portable full development replay. All regenerated files and executables stay in a temp directory."""
from pathlib import Path
import csv,hashlib,json,shutil,subprocess,sys,tempfile,os
root=Path(__file__).resolve().parent
paired=root/'research/paired-edge-compression'
lens=root/'research/family-lens'
hosted=root/'research/hosted-replay-10fa57e'
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def manifest(p):
    listed=set()
    for line in (p/'MANIFEST.sha256').read_text(encoding='utf8').splitlines():
        digest,name=line.split('  ',1)
        q=p/name
        assert q.resolve().is_relative_to(p) and q.is_file()
        assert name not in listed and h(q)==digest,(name,digest)
        listed.add(name)
    actual={f.relative_to(p).as_posix() for f in p.rglob('*') if f.is_file()
            and f.name!='MANIFEST.sha256' and '__pycache__' not in f.relative_to(p).parts}
    assert listed==actual,(listed-actual,actual-listed)
    return len(listed)
def run(args,cwd):
    out=subprocess.run(args,cwd=cwd,text=True,encoding='utf8',stdout=subprocess.PIPE,
                       stderr=subprocess.PIPE,timeout=180,check=True)
    return out.stdout
def read_json(p):return json.loads(p.read_text(encoding='utf8'))
def same_json(text,p):
    assert json.loads(text)==read_json(p),p.name
def main():
    print('Nested manifests',[(x.name,manifest(x)) for x in (paired,lens,hosted)])
    assert (paired/'paired-edge-compression.pdf').read_bytes().startswith(b'%PDF-')
    assert (lens/'family-lens.pdf').read_bytes().startswith(b'%PDF-')
    assert h(paired/'BaseStampArithmetic.lean')=='637c987af2a222248498a97a9a938db1642e3a147f32ca70344ada7e8cd1fc8c'
    check=read_json(hosted/'hosted-replay.json')
    assert check['head']=='10fa57e6dfd90b9a6a45f112895610df9aff85ed' and check['run_id']==51882309412 and check['conclusion']=='success'
    jobs={a['name']:a for a in check['jobs']};assert set(jobs)=={'external','own','arithmetic'}
    for j in jobs.values():
        ms={a['name']:a for a in j['members']}
        assert ms['fresh-status.txt']['text']=='fresh checker exit zero'
        assert len(j['artifact_sha256'])==64
    assert any(a.get('text')=='DEPENDENCY PIN PASS 9' for a in jobs['external']['members'])
    assert any(a.get('text')=='ARCHIVE SOURCE PASS 35' for a in jobs['external']['members'])
    same_json(run([sys.executable,str(lens/'verify.py')],lens),lens/'result.json')
    total=0
    with tempfile.TemporaryDirectory(prefix='erdos160-v03-') as t:
        temp=Path(t)
        for name in ('construct.py','compress.py','merge-singletons.py','verify-scope.py','verify-independent.py','independent-reconciliation.json'):
            shutil.copyfile(paired/name,temp/name)
        for script,result in [('compress.py','compression-result.json'),('merge-singletons.py','merged-result.json')]:
            text=run([sys.executable,str(temp/script)],temp);same_json(text,paired/result)
            (temp/result).write_text(text,encoding='utf8',newline='\n')
        for name in ('color-129-2.txt','color-257-2.txt','merged-129-2.txt','merged-257-2.txt'):
            assert (temp/name).read_bytes()==(paired/name).read_bytes(),name
        exe={}
        for name in ('verify-full','verify-degrees','resample-quotient'):
            target=temp/(name+('.exe' if os.name=='nt' else ''))
            run(['rustc','--edition','2021','-O',str(paired/(name+'.rs')),'-o',str(target)],temp)
            exe[name]=str(target)
        rows=list(csv.DictReader((paired/'degrees-result.csv').read_text(encoding='utf8').splitlines()))
        for row in rows:
            line=run([exe['verify-degrees'],row['file']],temp).strip()
            observed=dict(zip(row.keys(),line.split(',')))
            assert observed==row,(observed,row)
        for q,k in ((129,2492),(257,5026)):
            out=run([exe['resample-quotient'],f'color-{q}-2.txt',str(k),f'lll-{q}'],temp)
            assert out.strip()==(paired/f'lll-{q}-result.txt').read_text(encoding='utf8').strip()
            for suffix in ('-map.txt','-color.txt'):
                name=f'lll-{q}{suffix}'
                assert (temp/name).read_bytes()==(paired/name).read_bytes(),name
        for name in ('color-129-2.txt','color-257-2.txt','merged-129-2.txt','merged-257-2.txt','lll-129-color.txt','lll-257-color.txt'):
            count=46145493 if '129' in name else 727045376
            expect=f"N={16641 if '129' in name else 66049}; every proper 4AP checked={count}"
            assert run([exe['verify-full'],name],temp).strip()==expect
            total+=count
        same_json(run([sys.executable,str(temp/'verify-scope.py')],temp),paired/'scope-result.json')
        out=json.loads(run([sys.executable,str(temp/'verify-independent.py')],temp))
        assert out==read_json(paired/'independent-reconciliation.json')['independent_LLL_witnesses']
        assert total==2319572607
    print(f'PASS v0.3: deterministic regeneration of six assignments, {total} integer 4AP checks, independent candidate/degree replay, lens constants, offline hosted receipt')
if __name__=='__main__':main()
