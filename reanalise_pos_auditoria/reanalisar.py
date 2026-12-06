"""Análises exploratórias pós-auditoria; não realiza chamadas a modelos.
Uso: python reanalisar.py definitivo_resultados.zip --out resultados
Também aceita o ZIP anonimizado.
"""
import argparse, csv, json, zipfile
from pathlib import Path
from collections import Counter
import numpy as np
from scipy.stats import spearmanr

MODELS = ('gemini-4-carbon-low', 'gpt-6.2-sol')
ATTRS = ('modularidade', 'analisabilidade', 'modificabilidade')

def ordinal_alpha(x):
    # x: (..., classes, repetições). Coincidências de pares ordenados.
    counts = (x[..., None] == np.arange(1, 6)).sum(axis=-2)
    co = (np.einsum('...ci,...cj->...ij', counts, counts) - np.eye(5)*counts.sum(axis=-2)[...,None,:])/(x.shape[-1]-1)
    marg = co.sum(axis=-1)
    n = marg.sum(axis=-1)
    cum = marg.cumsum(axis=-1)-marg/2
    delta = (cum[...,None,:]-cum[...,:,None])**2
    do = (co*delta).sum(axis=(-2,-1))/n
    de = (marg[...,None,:]*marg[...,:,None]*delta).sum(axis=(-2,-1))/(n*(n-1))
    return 1-np.divide(do,de,out=np.full_like(do,np.nan),where=de>0)

def exact(x):
    r=x.shape[-1]
    return ((x[:,:,None]==x[:,None,:]).sum(axis=(1,2))-r)/(r*(r-1))

def interval(x):
    x=np.asarray(x); finite=x[np.isfinite(x)]
    return np.quantile(finite,[.025,.975]).tolist() if len(finite) else [None,None]

def write_csv(path, rows):
    with path.open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)

def main():
    p=argparse.ArgumentParser();p.add_argument('zip');p.add_argument('--out',default='resultados');p.add_argument('--seed',type=int,default=20261206);p.add_argument('--replicas',type=int,default=4000);a=p.parse_args()
    if a.replicas<1: p.error('replicas deve ser positivo')
    out=Path(a.out);out.mkdir(parents=True,exist_ok=True)
    with zipfile.ZipFile(a.zip) as z:
        names=[n for n in z.namelist() if n.replace('\\','/').split('/')[-1]=='raw.jsonl'];assert len(names)==1
        raw=[json.loads(l) for l in z.read(names[0]).splitlines() if l.strip()]
    assert len(raw)==200 and all(r['status']=='valid' and r['split']=='definitive' and not r['mock'] and r['raw']['returncode']==0 for r in raw)
    lookup={}; cache=Counter(); tools=Counter()
    for r in raw:
        ev=[json.loads(l) for l in r['raw']['stdout'].splitlines() if l.strip()]
        if r['provider']=='google':
            init=next(e['init'] for e in ev if e.get('event')=='init');text=next(e['result']['response'] for e in ev if e.get('event')=='result');tools[len(init['tools'])]+=1
        else:
            text=next(e['item']['text'] for e in ev if e.get('type')=='item.completed' and e['item']['type']=='agent_message')
        lines=text.strip().splitlines(); scores=json.loads('\n'.join(lines[1:-1]) if lines[0].strip().lower() in ('```json','```') and lines[-1].strip()=='```' else text)
        assert scores==r['scores'] and set(scores)==set(ATTRS) and all(type(v)==int and 1<=v<=5 for v in scores.values())
        k=(r['model'],r['code_id'],r['repetition']);assert k not in lookup;lookup[k]=scores
        usage=r.get('usage') or {};cache[r['provider']]+=bool(usage.get('cache_read_tokens') or usage.get('cached_input_tokens'))
    codes=sorted({r['code_id'] for r in raw});assert len(codes)==20
    arr=np.array([[[[lookup[m,c,i][t] for i in range(1,6)] for c in codes] for t in ATTRS] for m in MODELS]);assert arr.shape==(2,3,20,5)
    # Mesmas classes reamostradas em todos os atributos/configurações (bootstrap pareado).
    draws=np.random.default_rng(a.seed).integers(0,len(codes),(a.replicas,len(codes)))
    intra=[];cross=[];diff=[]
    for j,t in enumerate(ATTRS):
        x,y=arr[:,j]; z=x[:,:,None]-y[:,None,:]; cb=[];ab=[]
        for m,v in zip(MODELS,(x,y)):
            c=exact(v); ac=ordinal_alpha(v[draws]); cc=c[draws].mean(axis=1); cb.append(cc);ab.append(ac)
            lo,hi=interval(cc); alo,ahi=interval(ac)
            intra.append(dict(model=m,attribute=t,agreement=float(c.mean()),agreement_lo=lo,agreement_hi=hi,alpha=float(ordinal_alpha(v)),alpha_lo=alo,alpha_hi=ahi,alpha_defined_bootstrap=int(np.isfinite(ac).sum()),median_score=float(np.median(v))))
        elo,ehi=interval((z==0).mean(axis=(1,2))[draws].mean(axis=1)); slo,shi=interval(z.mean(axis=(1,2))[draws].mean(axis=1));
        cross.append(dict(attribute=t,gemini_higher=int((z>0).sum()),equal=int((z==0).sum()),gpt_higher=int((z<0).sum()),agreement=float((z==0).mean()),agreement_lo=elo,agreement_hi=ehi,mean_signed_difference=float(z.mean()),signed_lo=slo,signed_hi=shi,spearman_class_means=float(spearmanr(x.mean(axis=1),y.mean(axis=1)).statistic),equal_class_medians=int((np.median(x,axis=1)==np.median(y,axis=1)).sum())))
        for metric,values,point in [('agreement',cb,float(exact(x).mean()-exact(y).mean())),('alpha',ab,float(ordinal_alpha(x)-ordinal_alpha(y)))]:
            delta=values[0]-values[1];lo,hi=interval(delta);diff.append(dict(attribute=t,metric=metric,gemini_minus_gpt=point,lo=lo,hi=hi,defined_bootstrap=int(np.isfinite(delta).sum())))
    write_csv(out/'intramodelo_ic.csv',intra);write_csv(out/'intermodelo_direcao.csv',cross);write_csv(out/'diferencas_ic.csv',diff)
    metadata=dict(records=len(raw),seed=a.seed,bootstrap_replicas=a.replicas,bootstrap_unit='classe; pareado, não estratificado',exploratory_post_collection=True,classes=len(codes),constant_groups=int((arr.max(axis=-1)==arr.min(axis=-1)).sum()),cache_reads=dict(cache),google_tool_counts=dict(tools),collection_start=min(r['started_at'] for r in raw),collection_end=max(r['finished_at'] for r in raw))
    (out/'metadados.json').write_text(json.dumps(metadata,indent=2),encoding='utf-8');print(json.dumps(metadata,indent=2))
if __name__=='__main__':main()
