"""Recalcula indicadores offline. Uso: python reproduzir.py ZIP METADATA MANIFEST --out resultados"""
import argparse, csv, json, zipfile, sqlite3, tempfile, itertools, statistics as st, hashlib, io
from collections import Counter, defaultdict
from pathlib import Path
import numpy as np
from scipy.stats import spearmanr
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ATTR=['modularidade','analisabilidade','modificabilidade']
MODELS=['gemini-4-carbon-low','gpt-6.2-sol']
LABEL=['Gemini 4 Carbon Low','GPT-6.2 Sol']
def alpha(groups):
    o=Counter()
    for g in groups:
        for a,b in itertools.permutations(g,2): o[a,b]+=1/(len(g)-1)
    n=sum(o.values()); m={a:sum(o[a,b] for b in range(1,6)) for a in range(1,6)}
    def d(a,b):
        if a==b:return 0
        a,b=sorted((a,b));return (sum(m[k] for k in range(a,b+1))-(m[a]+m[b])/2)**2
    do=sum(v*d(a,b) for (a,b),v in o.items())/n
    de=sum(m[a]*m[b]*d(a,b) for a in m for b in m)/(n*(n-1))
    return 1-do/de if de else None

def main():
    p=argparse.ArgumentParser();p.add_argument('zip');p.add_argument('metadata');p.add_argument('manifest');p.add_argument('--out',default='resultados');a=p.parse_args();out=Path(a.out);out.mkdir(parents=True,exist_ok=True)
    def write(name,rows):
        with (out/name).open('w',encoding='utf-8',newline='') as f:
            w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    with zipfile.ZipFile(a.zip) as z, tempfile.TemporaryDirectory() as tmp:
        def get(name):return z.read(next(n for n in z.namelist() if n.replace('\\','/').split('/')[-1]==name))
        raw=[json.loads(x) for x in get('raw.jsonl').splitlines()]; dbp=Path(tmp)/'runs.sqlite3';dbp.write_bytes(get('runs.sqlite3'))
        with sqlite3.connect(dbp) as db:
            assert db.execute('pragma integrity_check').fetchone()[0]=='ok'; dbrows=db.execute('select id,fingerprint,record from runs').fetchall()
        original=list(csv.DictReader(io.StringIO(get('summary.csv').decode())))
    assert {r['id']:r for r in raw}=={k:json.loads(v) for k,_,v in dbrows}; assert len(raw)==len(dbrows)==200; assert len({f for _,f,_ in dbrows})==1
    meta={r['id']:r for r in csv.DictReader(open(a.metadata,encoding='utf-8-sig')) if r['split']=='definitive'}; manifest=json.load(open(a.manifest,encoding='utf-8')); assert len(meta)==manifest['counts']['definitive']==20
    groups=defaultdict(list); sessions=set(); formats=Counter(); hashes=defaultdict(set); records=[]
    for r in raw:
        assert r['status']=='valid' and not r['mock'] and r['split']=='definitive' and r['raw']['returncode']==0
        ev=[json.loads(x) for x in r['raw']['stdout'].splitlines() if x.strip()]
        if r['provider']=='google':
            assert all(e['event'] in ('init','step_update','result') for e in ev)
            assert all(e['step_update']['step_type'] in ('user_input','agent_response','checkpoint','thinking','reasoning') and not any(k in e['step_update'] for k in ('tool_info','tool_name','subagent_info')) for e in ev if e['event']=='step_update')
            init=next(e['init'] for e in ev if e['event']=='init'); end=next(e['result'] for e in ev if e['event']=='result');assert init['permission_mode']=='strict' and init['model']==r['model'] and end['status']=='SUCCESS' and end['num_turns']==1
            text=end['response']; session=end['conversation_id']
        else:
            assert all(e['type'] in ('thread.started','turn.started','item.started','item.completed','turn.completed','item.updated') for e in ev)
            assert all(e['item']['type'] in ('agent_message','reasoning') for e in ev if 'item' in e)
            text=next(e['item']['text'] for e in ev if e['type']=='item.completed' and e['item']['type']=='agent_message');session=next(e['thread_id'] for e in ev if e['type']=='thread.started')
        assert session not in sessions;sessions.add(session); hashes[r['code_id']].add(r['prompt_sha256']); lines=text.strip().splitlines(); fenced=lines[0].lower() in ('```json','```') and lines[-1]=='```'; scores=json.loads('\n'.join(lines[1:-1]) if fenced else text);assert scores==r['scores'] and set(scores)==set(ATTR) and all(type(v)==int and 1<=v<=5 for v in scores.values());formats[r['model'],'markdown' if fenced else 'plain']+=1
        for t,v in scores.items():groups[r['model'],r['code_id'],t].append((r['repetition'],v));records.append(dict(code=r['code_id'],model=r['model'],repetition=r['repetition'],attribute=t,score=v))
    assert all(len(h)==1 for h in hashes.values()) and set(hashes)==set(meta)
    assert set(groups)==set(itertools.product(MODELS,meta,ATTR)); assert all(sorted(i for i,v in g)==list(range(1,6)) for g in groups.values())
    vals={k:[v for i,v in sorted(g)] for k,g in groups.items()}; details=[];summary=[];inter=[];freq=[]
    for m in MODELS:
        for t in ATTR:
            gs=[vals[m,c,t] for c in sorted(meta)]; sub=[]
            for c,g in zip(sorted(meta),gs):
                d=[abs(x-y) for x,y in itertools.combinations(g,2)]; row=dict(model=m,attribute=t,code=c,exact_agreement=d.count(0)/10,range=max(g)-min(g),mean_pair_distance=st.mean(d));details.append(row);sub.append(row)
            summary.append(dict(model=m,attribute=t,complete_codes=20,**{k:st.mean(r[k] for r in sub) for k in ['exact_agreement','range','mean_pair_distance']},ordinal_alpha=alpha(gs),mean_score=st.mean(sum(gs,[]))))
            for score in range(1,6):freq.append(dict(model=m,attribute=t,score=score,count=sum(gs,[]).count(score)))
    for r in original:
        s=next(s for s in summary if (s['model'],s['attribute'])==(r['model'],r['attribute']));assert all(abs(float(r[k])-s[k])<1e-10 for k in ['exact_agreement','range','mean_pair_distance','ordinal_alpha'])
    for t in ATTR:
        d=[abs(x-y) for c in meta for x,y in itertools.product(vals[MODELS[0],c,t],vals[MODELS[1],c,t])]; inter.append(dict(attribute=t,pairs=len(d),equal=d.count(0),exact_agreement=d.count(0)/len(d),mean_pair_distance=st.mean(d),max_distance=max(d)))
    cls=[]
    for c,r in sorted(meta.items()):
        row={k:r[k] for k in ['project','class_name','quartile','physical_lines','branch_nodes']}; row['code']=c
        for m in MODELS:row[m]=st.mean(d['exact_agreement'] for d in details if d['code']==c and d['model']==m)
        row['overall']=st.mean(row[m] for m in MODELS);cls.append(row)
    project=[]; quart=[]
    for key,target in [('project',project),('quartile',quart)]:
        for v in sorted({r[key] for r in cls}):
            sub=[r for r in cls if r[key]==v];target.append({key:v,'n':len(sub),**{m:st.mean(r[m] for r in sub) for m in MODELS+['overall']},'mean_lines':st.mean(int(r['physical_lines']) for r in sub),'mean_branches':st.mean(int(r['branch_nodes']) for r in sub)})
    corr=[]
    for x in ['physical_lines','branch_nodes']:
        for m in MODELS+['overall']:
            rho,pv=spearmanr([int(r[x]) for r in cls],[r[m] for r in cls]);corr.append(dict(characteristic=x,model=m,n=20,rho=rho,p_value_exploratory=pv))
    for name,rows in [('scores.csv',records),('summary.csv',summary),('per_code.csv',details),('intermodel.csv',inter),('frequency.csv',freq),('classes.csv',cls),('projects.csv',project),('quartiles.csv',quart),('spearman.csv',corr)]:write(name,rows)
    audit=dict(records=len(raw),sessions=len(sessions),fingerprint=dbrows[0][1],formats={m:{f:formats[m,f] for f in ['plain','markdown']} for m in MODELS},cli_versions={m:sorted({r['cli_version'] for r in raw if r['model']==m}) for m in MODELS},inputs_sha256={Path(f).name:hashlib.sha256(Path(f).read_bytes()).hexdigest() for f in [a.zip,a.metadata,a.manifest]},max_within_range=max(r['range'] for r in details))
    (out/'audit.json').write_text(json.dumps(audit,indent=2),encoding='utf-8')
    plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'figure.dpi':150,'pdf.fonttype':42})
    def save(fig,name):
        fig.tight_layout();fig.savefig(out/(name+'.png'),dpi=300,bbox_inches='tight');fig.savefig(out/(name+'.pdf'),bbox_inches='tight');plt.close(fig)
    x=np.arange(3); names=['Modularidade','Analisabilidade','Modificabilidade']; colors=['#326895','#bd7446','#717171']
    for metric,name,ylabel,scale in [('exact_agreement','01_concordancia_intra_inter','Concordância exata (%)',100),('ordinal_alpha','02_alfa_ordinal','Alfa ordinal',1)]:
        fig,ax=plt.subplots(figsize=(7.2,3.7)); series=[[next(s[metric] for s in summary if s['model']==m and s['attribute']==t)*scale for t in ATTR] for m in MODELS]; labels=LABEL.copy()
        if scale==100:series.append([s['exact_agreement']*100 for s in inter]);labels.append('Intermodelo')
        w=.25 if len(series)==3 else .32
        for i,ys in enumerate(series):
            bars=ax.bar(x+(i-(len(series)-1)/2)*w,ys,w,label=labels[i],color=colors[i],hatch=['','//','..'][i]);ax.bar_label(bars,fmt='%.1f' if scale==100 else '%.3f',padding=2,fontsize=8)
        ax.set(xticks=x,xticklabels=names,ylabel=ylabel,ylim=(0,scale*1.12));ax.legend(loc='upper center',bbox_to_anchor=(.5,-.16),ncol=len(series),frameon=False);save(fig,name)
    fig,ax=plt.subplots(figsize=(7,3.7));x=np.arange(1,6)
    for i,m in enumerate(MODELS):ax.bar(x+(i-.5)*.35,[sum(r['count'] for r in freq if r['model']==m and r['score']==s) for s in x],.35,label=LABEL[i],color=colors[i],hatch=['','//'][i]);
    ax.set(xticks=x,xlabel='Nota ordinal',ylabel='Frequência (300 notas por modelo)');ax.legend(frameon=False);save(fig,'03_distribuicao')
    fig,ax=plt.subplots(figsize=(8,3.3));mat=np.array([[next(d['exact_agreement'] for d in details if d['code']==c and d['model']==m and d['attribute']==t)*100 for c in sorted(meta)] for m in MODELS for t in ATTR]);im=ax.imshow(mat,vmin=40,vmax=100,cmap='Blues',aspect='auto');ax.set(xticks=range(20),xticklabels=sorted(meta),yticks=range(6),yticklabels=[f'{l.split()[0]} · {t}' for l in LABEL for t in ATTR]);ax.tick_params(axis='x',labelrotation=90);fig.colorbar(im,ax=ax,label='Concordância (%)');save(fig,'04_mapa_classes')
    fig,axes=plt.subplots(1,2,figsize=(8,3.5),sharey=True)
    for ax,k,label in zip(axes,['physical_lines','branch_nodes'],['Linhas físicas','Nós de ramificação AST']):
        ax.scatter([int(r[k]) for r in cls],[r['overall']*100 for r in cls],color=colors[0],alpha=.75); ax.set_xlabel(label);rho=next(r['rho'] for r in corr if r['characteristic']==k and r['model']=='overall');ax.set_title(f'ρ = {rho:.3f}')
    axes[0].set_ylabel('Concordância média (%)');save(fig,'05_associacao_estrutural')
    print(json.dumps(audit,indent=2));print('Correlações:',corr)
if __name__=='__main__':main()
