"""Extract reproducible class samples from installed distributions; never import target code."""
import ast, csv, hashlib, importlib.metadata as md, json, random, shutil, sys, tokenize, base64
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
PROJECTS=[('click','8.1.8','click','https://github.com/pallets/click'),('httpx','0.28.1','httpx','https://github.com/encode/httpx'),('packaging','25.0','packaging','https://github.com/pypa/packaging'),('Jinja2','3.1.6','jinja2','https://github.com/pallets/jinja'),('Pygments','2.20.0','pygments','https://github.com/pygments/pygments')]
SEED=20261205
EXCLUDED={'tests','test','testing.py','_vendor','vendor','__pycache__','examples','docs','lexers','styles','_winconsole.py'}
def sha(b): return hashlib.sha256(b).hexdigest()
def write_csv(path, rows):
    with path.open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
def main():
    out=ROOT/'dataset'; out.mkdir(exist_ok=True)
    # Build in a temporary directory so a failed run cannot partially replace existing data.
    import tempfile
    with tempfile.TemporaryDirectory(dir=ROOT) as td:
        target=Path(td)/'dataset'; target.mkdir(); (target/'codes').mkdir(); (target/'licenses').mkdir()
        candidates=[]; selected=[]; projects=[]; seen=set(); rng=random.Random(SEED)
        for pkg,version,package,url in PROJECTS:
            d=md.distribution(pkg)
            if d.version!=version: raise RuntimeError(f'{pkg}: expected {version}, got {d.version}')
            licenses=[f for f in d.files or [] if '.dist-info/' in str(f) and Path(str(f)).name.lower().startswith(('license','copying','notice'))]
            if not licenses: raise RuntimeError(f'No license files: {pkg}')
            licdir=target/'licenses'/package; licdir.mkdir()
            for f in licenses: shutil.copyfile(d.locate_file(f),licdir/Path(str(f)).name)
            pool=[]; verified=0
            for f in sorted(d.files or [],key=str):
                path=Path(str(f))
                if not str(f).startswith(package+'/') or path.suffix!='.py' or EXCLUDED.intersection(path.parts) or path.name.startswith('test_'): continue
                full=d.locate_file(f); raw=full.read_bytes()
                if f.hash is None or f.hash.mode!='sha256' or base64.urlsafe_b64encode(hashlib.sha256(raw).digest()).decode().rstrip('=')!=f.hash.value: raise RuntimeError(f'RECORD mismatch {f}')
                verified+=1
                with tokenize.open(full) as h: source=h.read()
                tree=ast.parse(source); lines=source.splitlines(keepends=True)
                for n in tree.body:
                    if not isinstance(n,ast.ClassDef): continue
                    start=min([n.lineno]+[x.lineno for x in n.decorator_list]); end=n.end_lineno
                    if not 30<=end-start+1<=80: continue
                    if not any(isinstance(x,(ast.FunctionDef,ast.AsyncFunctionDef)) for x in n.body): continue
                    code=''.join(lines[start-1:end]); digest=sha(code.encode('utf-8'))
                    if digest in seen: continue
                    seen.add(digest)
                    # Structural count, not McCabe or Radon: each AST node of listed types counts once.
                    branches=sum(isinstance(x,(ast.If,ast.IfExp,ast.For,ast.AsyncFor,ast.While,ast.ExceptHandler,ast.BoolOp,ast.Match,ast.comprehension)) for x in ast.walk(n))
                    row=dict(project=package,version=version,repository=url,source_path=str(f),class_name=n.name,start_line=start,end_line=end,physical_lines=end-start+1,branch_nodes=branches,source_sha256=sha(raw),code_sha256=digest,record_verified=True)
                    pool.append((row,code))
            pool.sort(key=lambda t:(t[0]['branch_nodes'],t[0]['source_path'],t[0]['start_line']))
            if len(pool)<5: raise RuntimeError(f'Not enough candidates {pkg}: {len(pool)}')
            picks=[]
            for q in range(4):
                lo=q*len(pool)//4; hi=(q+1)*len(pool)//4
                i=rng.randrange(lo,hi); picks.append(i)
                row,code=pool[i]; selected.append((row,code,'definitive',q+1))
            if package in ('click','httpx','jinja2'):
                i=rng.choice([i for i in range(len(pool)) if i not in picks]); picks.append(i)
                row,code=pool[i]; selected.append((row,code,'pilot',None))
            candidates.extend(dict(row,selected=i in picks) for i,(row,_) in enumerate(pool))
            projects.append(dict(project=package,distribution=pkg,version=version,repository=url,eligible_classes=len(pool),verified_source_files=verified,license_files=[str(x.relative_to(target)) for x in licdir.iterdir()]))
        rows=[]; counts={'pilot':0,'definitive':0}
        for row,code,split,q in selected:
            counts[split]+=1; ident=('P' if split=='pilot' else 'D')+f'{counts[split]:02d}'
            dest=f'codes/{ident}.py'; (target/dest).write_bytes(code.encode('utf-8'))
            rows.append(dict(id=ident,split=split,quartile=q or '',file=dest,**row))
        assert counts=={'pilot':3,'definitive':20}
        write_csv(target/'metadata.csv',rows); write_csv(target/'candidates.csv',candidates)
        (target/'manifest.json').write_text(json.dumps(dict(seed=SEED,python=sys.version,projects=projects,counts=counts),indent=2),encoding='utf-8')
        if out.exists(): shutil.rmtree(out)
        shutil.copytree(target,out)
        print(counts, 'eligible:',len(candidates))
if __name__=='__main__': main()
