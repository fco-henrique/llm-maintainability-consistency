import ast,csv,hashlib,json
from pathlib import Path
root=Path(__file__).resolve().parents[1]/'dataset'
rows=list(csv.DictReader((root/'metadata.csv').open(encoding='utf-8')))
assert len(rows)==23 and len({r['id'] for r in rows})==23 and len({r['code_sha256'] for r in rows})==23
assert sum(r['split']=='pilot' for r in rows)==3
assert sum(r['split']=='definitive' for r in rows)==20
for r in rows:
    b=(root/r['file']).read_bytes(); assert hashlib.sha256(b).hexdigest()==r['code_sha256']
    t=ast.parse(b.decode('utf-8')); assert len(t.body)==1 and isinstance(t.body[0],ast.ClassDef) and t.body[0].name==r['class_name']
    assert 30<=len(b.decode('utf-8').splitlines())==int(r['physical_lines'])<=80
for p in {r['project'] for r in rows}:
    subset=[r for r in rows if r['project']==p and r['split']=='definitive']; assert len(subset)==4 and {r['quartile'] for r in subset}=={'1','2','3','4'}
print('OK: 23 distinct classes, syntax, SHA-256, lengths, split and project balance.')
