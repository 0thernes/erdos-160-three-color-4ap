"""Portable exact verification of the additive #160 source packets.
Runs only explicit witness / exact checking programs; no SAT solver or Lean.
All output-generating scripts run on a disposable copy.
"""
from pathlib import Path
import tempfile,shutil,subprocess,json,hashlib,sys
ROOT=Path(__file__).resolve().parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def txt(p):return p.read_text(encoding='utf-8-sig').splitlines()
def run(a,cwd):
    return subprocess.check_output([str(x) for x in a],cwd=cwd,text=True,encoding='utf-8',stderr=subprocess.STDOUT)
def strip_hashes(x):
    # Generated text witness hash may depend on platform line endings.
    # Original exact bytes are checked separately; generated lines are compared.
    if isinstance(x,dict):
        return {k:strip_hashes(v) for k,v in x.items() if not (k.endswith('sha256') and k not in ('source_sha256','base_sha','final_sha'))}
    if isinstance(x,list):return [strip_hashes(v) for v in x]
    return x
def compare_json(got,path):
    expected=json.loads(path.read_text(encoding='utf-8-sig'))
    assert strip_hashes(json.loads(got))==strip_hashes(expected),path.name
def compare_text(got,path):
    assert got.splitlines()==txt(path),path.name
def same_lines(a,b):
    assert txt(a)==txt(b),(a,b)
provenance=json.loads((ROOT/'SOURCE-PROVENANCE.json').read_text())
for row in provenance:
    for f,h in row['source_members'].items():assert sha(ROOT/row['packet']/f)==h
    for f,h in row.get('review_members',{}).items():assert sha(ROOT/row['packet']/'independent-review'/f)==h
summary=[]
with tempfile.TemporaryDirectory(prefix='erdos160-addendum-') as tmp:
    T=Path(tmp);B=T/'bin';B.mkdir()
    for row in provenance:shutil.copytree(ROOT/row['packet'],T/row['packet'])
    def rust(cwd,name):
        out=B/(cwd.name+'-'+name+('.exe' if sys.platform=='win32' else ''))
        subprocess.run(['rustc','-O',str(cwd/(name+'.rs')),'-o',str(out)],check=True,capture_output=True)
        return out
    def expect_file(cwd,name):same_lines(cwd/name,ROOT/cwd.name/name)
    # Product scale link
    P=T/'product-scale'
    compare_json(run([sys.executable,'verify.py'],P),ROOT/'product-scale'/'result.json')
    compare_json(run([sys.executable,'verify-refinement-log.py'],P),ROOT/'product-scale'/'independent-log-result.json')
    for f in ['refinement-log.csv','old-product.txt','half-terminal.txt','full-terminal.txt','new-product.txt']:expect_file(P,f)
    v=rust(P,'verify-full')
    full=''.join(run([v,f],P) for f in ['old-product.txt','half-terminal.txt','full-terminal.txt','new-product.txt'])
    compare_text(full,ROOT/'product-scale'/'full-replay.txt')
    summary.append({'packet':'product-scale','operation_log_rows':48006,'full_AP_assignments':4,'matches':True})
    # D2/D3 nonlocal ordinary/cyclic
    N=T/'nonlocal-product'
    compare_text(run([rust(N,'quotient'),'source-product.txt','quotient-witness.txt'],N),ROOT/'nonlocal-product'/'direct-result.txt')
    expect_file(N,'quotient-witness.txt')
    compare_text(run([rust(N,'verify-full'),'quotient-witness.txt'],N),ROOT/'nonlocal-product'/'D2-independent-full.txt')
    compare_text(run([rust(N,'carry-automaton'),'digit-map.txt','missing-D2.csv','missing-D3.csv'],N),ROOT/'nonlocal-product'/'automaton-result.txt')
    for f in ['missing-D2.csv','missing-D3.csv']:expect_file(N,f)
    compare_text(run([rust(N,'conflicts'),'digit-map.txt','missing-D3.csv','3','conflicts-D3.csv'],N),ROOT/'nonlocal-product'/'conflicts-result.txt');expect_file(N,'conflicts-D3.csv')
    compare_text(run([rust(N,'residual-automaton'),'digit-map.txt','missing-D2.csv','missing-D3.csv','conflicts-D3.csv'],N),ROOT/'nonlocal-product'/'residual-result.txt')
    compare_text(run([rust(N,'cyclic-automaton'),'digit-map.txt','cyclic-missing-D2.csv','cyclic-missing-D3.csv'],N),ROOT/'nonlocal-product'/'cyclic-result.txt')
    compare_text(run([rust(N,'cyclic-carry-automaton'),'digit-map.txt','cyclic-missing-D2-positive.csv','cyclic-missing-D3-positive.csv'],N),ROOT/'nonlocal-product'/'cyclic-positive-result.txt')
    for f in ['cyclic-missing-D2.csv','cyclic-missing-D3.csv','cyclic-missing-D2-positive.csv','cyclic-missing-D3-positive.csv']:expect_file(N,f)
    compare_text(run([rust(N,'cyclic-conflicts'),'digit-map.txt','cyclic-missing-D3.csv','3','cyclic-conflicts-D3.csv'],N),ROOT/'nonlocal-product'/'cyclic-conflicts-result.txt');expect_file(N,'cyclic-conflicts-D3.csv')
    compare_text(run([rust(N,'cyclic-residual-verify'),'digit-map.txt','cyclic-missing-D2.csv','cyclic-missing-D3.csv','cyclic-conflicts-D3.csv'],N),ROOT/'nonlocal-product'/'cyclic-residual-result.txt')
    compare_json(run([sys.executable,'verify-certificate.py'],N),ROOT/'nonlocal-product'/'certificate-result.json')
    for f in ['ordinary-D2-map.txt','ordinary-D3-map.txt','cyclic-D3-map.txt']:expect_file(N,f)
    summary.append({'packet':'nonlocal-product','D2_pairs':52326,'D3_pairs':17003196,'ordinary_optima':[322,5713],'cyclic_optima':[324,5830],'matches':True})
    # D4
    D=T/'cyclic-d4'
    compare_text(run([rust(D,'cyclic-d4'),'digit-map.txt','cyclic-missing-D4.csv'],D),ROOT/'cyclic-d4'/'result.txt');expect_file(D,'cyclic-missing-D4.csv')
    compare_text(run([rust(D,'cyclic-d4-positive'),'digit-map.txt','cyclic-missing-D4.csv'],D),ROOT/'cyclic-d4'/'independent-result.txt')
    z=run([rust(D,'conflicts'),'digit-map.txt','candidate2.csv','4','candidate2-conflicts.csv'],D);assert 'four_AP_conflicts=0' in z;expect_file(D,'candidate2-conflicts.csv')
    compare_text(run([rust(D,'verify-selected'),'digit-map.txt','candidate2.csv'],D),ROOT/'cyclic-d4'/'independent-matching-result.txt')
    compare_json(run([sys.executable,'verify-certificate.py'],D),ROOT/'cyclic-d4'/'result-certificate.json');expect_file(D,'cyclic-D4-map.txt')
    summary.append({'packet':'cyclic-d4','pairs':5509927800,'optimum':104643,'matches':True})
    # Spill bridge
    S=T/'spill-bridge';e=rust(S,'enumerate');ec=rust(S,'enumerate-cyclic')
    cases=[['explicit','source-129.txt','triples-129.csv'],['explicit','source-257.txt','triples-257.csv'],['explicit','source-ordinary-D2.txt','triples-D2.csv'],['product','ordinary-D3-map.txt','digit-map.txt','3','triples-D3.csv'],['product','cyclic-D3-map.txt','digit-map.txt','3','triples-cyclic-D3.csv']]
    z=''.join(run([e]+r,S) for r in cases);compare_text(z,ROOT/'spill-bridge'/'ordinary-triple-replay.txt')
    for r in cases:expect_file(S,r[-1])
    cases2=[['explicit','source-ordinary-D2.txt','triples-modular-D2.csv'],['product','ordinary-D3-map.txt','digit-map.txt','3','triples-modular-D3.csv']]
    z=''.join(run([ec]+r,S) for r in cases2);compare_text(z,ROOT/'spill-bridge'/'modular-triple-replay.txt')
    for r in cases2:expect_file(S,r[-1])
    compare_json(run([sys.executable,'spill.py'],S),ROOT/'spill-bridge'/'spill-result.json')
    run([sys.executable,'modular-spill.py'],S);expect_file(S,'modular-spill-result.json')
    compare_json(run([sys.executable,'independent-spill.py'],S),ROOT/'spill-bridge'/'independent-spill-result.json')
    for f in (ROOT/'spill-bridge').glob('spill-*.csv'):expect_file(S,f.name)
    v=rust(S,'verify-spill');vc=rust(S,'verify-modular-spill')
    ordinary=[['explicit','source-129.txt','spill-original-129.csv','final-original-129.txt'],['explicit','source-257.txt','spill-original-257.csv','final-original-257.txt'],['explicit','source-129.txt','spill-sat-129.csv','final-best-129.txt'],['explicit','source-257.txt','spill-sat-257.csv','final-best-257.txt'],['explicit','source-ordinary-D2.txt','spill-original-D2.csv','final-D2.txt'],['product','ordinary-D3-map.txt','digit-map.txt','3','spill-sat-D3.csv','-']]
    compare_text(''.join(run([v]+r,S) for r in ordinary),ROOT/'spill-bridge'/'full-spill-replay.txt')
    modular=[['explicit','source-ordinary-D2.txt','spill-modular-best-D2.csv','final-modular-D2.txt'],['product','ordinary-D3-map.txt','digit-map.txt','3','spill-modular-sat-D3.csv','-'],['product','cyclic-D3-map.txt','digit-map.txt','3','spill-original-cyclic-D3.csv','-']]
    compare_text(''.join(run([vc]+r,S) for r in modular),ROOT/'spill-bridge'/'full-modular-replay.txt')
    for r in ordinary+modular:
        if r[-1]!='-':expect_file(S,r[-1])
    summary.append({'packet':'spill-bridge','ordinary_palettes':[142,270,323,5716],'cyclic_palettes':[323,5716,5830],'matches':True})
    # Absorption
    A=T/'spill-absorption';a=rust(A,'absorb');v=rust(A,'verify-absorption')
    cases=[['explicit','source-129.txt','spill-sat-129.csv','ordinary','absorb-129.csv','final-129.txt'],['explicit','source-257.txt','spill-sat-257.csv','ordinary','absorb-257.csv','final-257.txt'],['explicit','source-ordinary-D2.txt','spill-modular-best-D2.csv','cyclic','absorb-modular-D2.csv','final-modular-D2.txt'],['product','ordinary-D3-map.txt','digit-map.txt','3','spill-modular-sat-D3.csv','cyclic','absorb-modular-D3.csv','-']]
    compare_text(''.join(run([a]+r,A) for r in cases),ROOT/'spill-absorption'/'absorption-result.txt')
    for r in cases:
        expect_file(A,r[-2])
        if r[-1]!='-':expect_file(A,r[-1])
    vcases=[r[:-3]+[r[-2],r[-3],r[-1]] for r in cases]
    compare_text(''.join(run([v]+r,A) for r in vcases),ROOT/'spill-absorption'/'independent-absorption-result.txt')
    summary.append({'packet':'spill-absorption','ordinary_palettes':[139,265],'cyclic_palettes':[322,5713],'matches':True})
print(json.dumps({'source_members':sum(len(r['source_members']) for r in provenance),'python':sys.version.split()[0],'rustc':run(['rustc','--version'],ROOT).strip(),'packets':summary},sort_keys=True,indent=2))
