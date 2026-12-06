"""Análises complementares exploratórias, sem chamadas aos provedores.
Uso a partir da raiz: python reanalise_pos_auditoria/sensibilidade.py definitivo_resultados_anonimizados.zip experimentos/dataset/metadata.csv --out reanalise_pos_auditoria/resultados
"""
import argparse,csv,json,zipfile
from pathlib import Path
import numpy as np
from scipy.stats import spearmanr, kendalltau
from reanalisar import MODELS,ATTRS,exact,ordinal_alpha,interval,write_csv
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

def alpha_other(x,metric):
    counts=(x[...,None]==np.arange(1,6)).sum(axis=-2)
    co=(np.einsum('ci,cj->ij',counts,counts)-np.eye(5)*counts.sum(axis=0)[None,:])/(x.shape[-1]-1)
    marg=co.sum(axis=-1); n=marg.sum(); diff=np.arange(1,6)[:,None]-np.arange(1,6)[None,:]
    d=(diff!=0).astype(float) if metric=='nominal' else diff**2
    do=(co*d).sum()/n; de=(marg[:,None]*marg[None,:]*d).sum()/(n*(n-1))
    return float(1-do/de) if de else None

def main():
    p=argparse.ArgumentParser();p.add_argument('zip');p.add_argument('metadata');p.add_argument('--out',default='resultados');a=p.parse_args();out=Path(a.out);out.mkdir(parents=True,exist_ok=True)
    with zipfile.ZipFile(a.zip) as z:
        names=[n for n in z.namelist() if n.replace('\\','/').split('/')[-1]=='raw.jsonl'];assert len(names)==1
        rows=[json.loads(l) for l in z.read(names[0]).splitlines() if l.strip()]
    assert len(rows)==200 and all(r['status']=='valid' and r['split']=='definitive' and not r['mock'] for r in rows)
    lookup={(r['model'],r['code_id'],r['repetition']):r['scores'] for r in rows}; assert len(lookup)==200
    meta={r['id']:r for r in csv.DictReader(open(a.metadata,encoding='utf-8-sig')) if r['split']=='definitive'}; codes=sorted(meta); assert len(codes)==20
    x=np.array([[[[lookup[m,c,i][t] for i in range(1,6)] for c in codes] for t in ATTRS] for m in MODELS])
    assert x.shape==(2,3,20,5)
    c=np.array([[exact(v) for v in m] for m in x]); projects=sorted({r['project'] for r in meta.values()}); ids=np.array([[i for i,k in enumerate(codes) if meta[k]['project']==p] for p in projects]); assert ids.shape==(5,4)
    rng=np.random.default_rng(20261206); draws=ids[rng.integers(0,5,(4000,5))].reshape(4000,20)
    sens=[]; proj=[]
    for i,m in enumerate(MODELS):
        for j,t in enumerate(ATTRS):
            v=x[i,j];sens.append(dict(model=m,attribute=t,nominal=alpha_other(v,'nominal'),ordinal=float(ordinal_alpha(v)),interval=alpha_other(v,'interval')))
        avg=c[i].mean(axis=0);lo,hi=interval(avg[draws].mean(axis=1));proj.append(dict(model=m,agreement=float(avg.mean()),lo=lo,hi=hi,bootstrap_unit='project',replicas=4000,seed=20261206))
    write_csv(out/'sensibilidade_alfa.csv',sens);write_csv(out/'bootstrap_projeto.csv',proj)
    # Nonparametric class bootstrap for structural rank association; no iid pairs.
    rng=np.random.default_rng(20261206); draws=rng.integers(0,20,(4000,20)); overall=c.mean(axis=(0,1)); structural=[]
    for k in ['physical_lines','branch_nodes']:
        values=np.array([int(meta[z][k]) for z in codes]); sr=spearmanr(values,overall)
        bs=np.array([spearmanr(values[i],overall[i]).statistic for i in draws]);lo,hi=interval(bs)
        structural.append(dict(metric=k,rho=float(sr.statistic),p_asymptotic=float(sr.pvalue),lo=lo,hi=hi,defined_bootstrap=int(np.isfinite(bs).sum()),kendall_tau_b=float(kendalltau(values,overall).statistic)))
    write_csv(out/'estrutural_ic.csv',structural)
    delta=x[0].mean(axis=-1)-x[1].mean(axis=-1); write_csv(out/'diferencas_por_classe.csv',[dict(code=k,**{t:float(delta[j,i]) for j,t in enumerate(ATTRS)}) for i,k in enumerate(codes)])
    toolsets=[set(next(e['init']['tools'] for e in map(json.loads,r['raw']['stdout'].splitlines()) if e.get('event')=='init')) for r in rows if r['provider']=='google'];assert len(toolsets)==100 and all(t==toolsets[0] for t in toolsets)
    (out/'ferramentas_antigravity.json').write_text(json.dumps({'sessions':100,'tools':sorted(toolsets[0]),'count':len(toolsets[0])},indent=2)+'\n')
    # Supplementary signed differences; scale is descriptive, not interval quality.
    fig,ax=plt.subplots(figsize=(8,3.4),layout='constrained'); im=ax.imshow(delta,aspect='auto',cmap='RdBu',vmin=-2,vmax=2);ax.set_xticks(range(20),codes,rotation=45);ax.set_yticks(range(3),['Modularidade','Analisabilidade','Modificabilidade']);fig.colorbar(im,ax=ax,label='Diferença média (Gemini − GPT)',format=FuncFormatter(lambda v,pos:f'{v:g}'.replace('.',',')));fig.savefig(out/'diferencas_por_classe.pdf');fig.savefig(out/'diferencas_por_classe.png',dpi=300);plt.close(fig)
    # Replacement article figures; same data as original, labels in Portuguese.
    fig,ax=plt.subplots(figsize=(5.2,3.0),layout='constrained'); positions=np.arange(3); width=.24; inter=(x[0,:,:,None,:]==x[1,:,:,:,None]).mean(axis=(1,2,3));
    for n,(values,label) in enumerate([(c[0].mean(axis=1),'Gemini'),(c[1].mean(axis=1),'GPT'),(inter,'Intermodelo')]):
        bars=ax.bar(positions+(n-1)*width,values*100,width,label=label);ax.bar_label(bars,labels=[f'{v*100:.1f}'.replace('.',',') for v in values],padding=2,fontsize=8)
    ax.set_xticks(positions,['MOD','ANA','MFI']);ax.set_ylim(0,115);ax.set_ylabel('Concordância exata (%)');ax.legend(loc='upper center',ncol=3,fontsize=8);fig.savefig(out/'01_concordancia_intra_inter.pdf');fig.savefig(out/'01_concordancia_intra_inter.png',dpi=300);plt.close(fig)
    fig,ax=plt.subplots(figsize=(5.2,2.8),layout='constrained'); positions=np.arange(1,6);width=.36
    for n,label in enumerate(['Gemini','GPT']):
        v=[int((x[n]==s).sum()) for s in positions];bars=ax.bar(positions+(n-.5)*width,v,width,label=label);ax.bar_label(bars,padding=2,fontsize=8)
    ax.set_xticks(positions);ax.set_ylim(0,225);ax.set_ylabel('Frequência');ax.set_xlabel('Nota');ax.legend();fig.savefig(out/'03_distribuicao.pdf');fig.savefig(out/'03_distribuicao.png',dpi=300);plt.close(fig)
    print('Sensibilidade, ferramentas e figuras recalculadas.')
if __name__=='__main__':main()
