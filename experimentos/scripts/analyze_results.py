import argparse,csv,itertools,json,sqlite3,statistics
from collections import defaultdict,Counter
from pathlib import Path
from run_experiment import ATTR,ROOT

def ordinal_alpha(groups):
    # Krippendorff coincidence matrix, ordered categories with pooled marginal frequencies.
    o=defaultdict(float)
    for g in groups:
        if len(g)<2: continue
        for i,j in itertools.permutations(range(len(g)),2): o[g[i],g[j]]+=1/(len(g)-1)
    n=sum(o.values()); marg={a:sum(o[a,b] for b in range(1,6)) for a in range(1,6)}
    if n<=1:return None
    def dist(a,b):
        if a==b:return 0
        a,b=sorted((a,b));return (sum(marg[k] for k in range(a,b+1))-(marg[a]+marg[b])/2)**2
    observed=sum(v*dist(a,b) for (a,b),v in o.items())/n
    expected=sum(marg[a]*marg[b]*dist(a,b) for a in marg for b in marg)/(n*(n-1))
    return 1-observed/expected if expected else None

def main():
    p=argparse.ArgumentParser();p.add_argument('--split',choices=['pilot','definitive'],required=True);p.add_argument('--mock',action='store_true');a=p.parse_args(); out=ROOT/'results'/('mock' if a.mock else 'real')/a.split
    db=sqlite3.connect(out/'runs.sqlite3'); rows=[json.loads(x[0]) for x in db.execute('SELECT record FROM runs ORDER BY id')]; db.close()
    groups=defaultdict(list); status=Counter((r['model'],r['status']) for r in rows); raw=[]
    for r in rows:
        raw.append(r)
        if r['status']=='valid':
            for attr in ATTR:groups[r['model'],attr,r['code_id']].append(r['scores'][attr])
    expected=json.loads((ROOT/'config/experiment.json').read_text())['repetitions'][a.split]; details=[]; summary=[]
    for model,attr in sorted({(k[0],k[1]) for k in groups}):
        complete=[]; stats=[]
        for (m,t,code),g in sorted(groups.items()):
            if (m,t)!=(model,attr) or len(g)!=expected:continue
            pairs=list(itertools.combinations(g,2)); d=[abs(x-y) for x,y in pairs]; vals=[sum(x==0 for x in d)/len(d),max(g)-min(g),statistics.mean(d)];stats.append(vals);complete.append(g);details.append([model,attr,code,*vals])
        if complete: summary.append([model,attr,len(complete),*[statistics.mean(s[j] for s in stats) for j in range(3)],ordinal_alpha(complete)])
    for name,head,data in [('per_code.csv',['model','attribute','code','exact_agreement','range','mean_pair_distance'],details),('summary.csv',['model','attribute','complete_codes','exact_agreement','range','mean_pair_distance','ordinal_alpha'],summary),('status.csv',['model','status','count'],[[m,s,n] for (m,s),n in status.items()])]:
        with (out/name).open('w',newline='') as f:w=csv.writer(f);w.writerow(head);w.writerows(data)
    (out/'raw.jsonl').write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in raw));print('Records:',len(rows),'Mock:',a.mock,'Complete groups:',len(details))
if __name__=='__main__':main()
