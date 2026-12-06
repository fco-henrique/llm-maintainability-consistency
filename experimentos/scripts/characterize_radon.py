"""Optional additional characterization; does not change sample selection."""
import csv
from pathlib import Path
from radon.complexity import cc_visit
from importlib.metadata import version
root=Path(__file__).resolve().parents[1]/'dataset'
rows=list(csv.DictReader((root/'metadata.csv').open(encoding='utf-8')))
with (root/'radon_metrics.csv').open('w',newline='',encoding='utf-8') as f:
    w=csv.writer(f); w.writerow(['id','radon_version','block_name','block_type','complexity'])
    for r in rows:
        for block in cc_visit((root/r['file']).read_text(encoding='utf-8')):
            w.writerow([r['id'],version('radon'),block.name,type(block).__name__,block.complexity])
