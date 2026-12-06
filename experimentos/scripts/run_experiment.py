import argparse,csv,hashlib,json,os,random,sqlite3,time,subprocess,shutil,tempfile
from pathlib import Path
from datetime import datetime,timezone
ROOT=Path(__file__).resolve().parents[1]
ATTR=('modularidade','analisabilidade','modificabilidade')
def sha(b): return hashlib.sha256(b).hexdigest()
def now(): return datetime.now(timezone.utc).isoformat()
def normalize_response(text):
    """Strip only a single complete Markdown JSON fence; never repair JSON."""
    text=text.strip()
    lines=text.splitlines()
    if len(lines)>=3 and lines[0].strip().lower() in ('```json','```') and lines[-1].strip()=='```':
        return '\n'.join(lines[1:-1]).strip(), 'markdown_fenced'
    return text, 'plain'

def parse(s):
    s,_=normalize_response(s)
    def unique(pairs):
        d={}
        for k,v in pairs:
            if k in d: raise ValueError('duplicate key')
            d[k]=v
        return d
    d=json.loads(s,object_pairs_hook=unique)
    if not isinstance(d,dict) or set(d)!=set(ATTR) or any(type(v)!=int or not 1<=v<=5 for v in d.values()): raise ValueError('invalid scores')
    return d

def cli_command(name):
    path=shutil.which(name)
    if not path: raise RuntimeError(f'{name} not installed or not in PATH')
    return path

def npm_command(name, path):
    package={'codex':'@openai/codex','gemini':'@google/gemini-cli'}[name]
    root=Path(path).parent/'node_modules'/package
    manifest=root/'package.json'
    if not manifest.is_file():
        raise RuntimeError(f'Npm package manifest not found: {manifest}')
    data=json.loads(manifest.read_text(encoding='utf-8-sig'))
    bins=data.get('bin')
    target=bins if isinstance(bins,str) else (bins or {}).get(name)
    if not isinstance(target,str): raise RuntimeError(f'No {name} bin in {manifest}')
    entry=(root/target).resolve()
    if not entry.is_relative_to(root.resolve()) or not entry.is_file():
        raise RuntimeError(f'Invalid npm entrypoint: {entry}')
    node=shutil.which('node')
    if not node: raise RuntimeError('node not found')
    return [node,str(entry)]

def invoke(name,args,**kwargs):
    path=cli_command(name)
    cmd=[path]
    if os.name=='nt' and Path(path).suffix.lower() in ('.cmd','.bat','.ps1'):
        cmd=npm_command(name,path)
    return subprocess.run([*cmd,*args],encoding='utf-8',errors='replace',capture_output=True,**kwargs)

def clean_env():
    env=os.environ.copy()
    for k in ('OPENAI_API_KEY','CODEX_API_KEY','GEMINI_API_KEY','GOOGLE_API_KEY','GOOGLE_GENAI_USE_VERTEXAI','GOOGLE_GENAI_USE_GCA'):
        env.pop(k,None)
    return env

AGY_SETTINGS={"agentMode":"", "toolPermission":"strict", "allowNonWorkspaceAccess":False, "permissions":{"deny":["command(*)","read_file(*)","write_file(*)","read_url(*)","execute_url(*)","mcp(*)"],"allow":[]}}

def request(m,p,c):
    with tempfile.TemporaryDirectory(prefix='llm-study-') as d:
        if m['provider']=='openai':
            args=['--ask-for-approval','never','exec','--json','--ephemeral','--skip-git-repo-check','--sandbox','read-only','--model',m['id'],'-c','model_reasoning_effort="low"','-c','web_search="disabled"','-c','mcp_servers={}','-']
        else:
            args=['--model',m['id'],'--output-format','stream-json','--disable-slash-commands','--sandbox','--settings',json.dumps(AGY_SETTINGS,separators=(',',':')),'--print-timeout',str(max(1,c['timeout_seconds']-10))+'s','--print',p]
            p='' # agy receives the prompt as an argument, not stdin
        result=invoke(m['cli'],args,input=p,cwd=d,env=clean_env(),timeout=c['timeout_seconds'])
        return {'stdout':result.stdout,'stderr':result.stderr,'returncode':result.returncode}

def extract(m,raw):
    if raw['returncode']!=0: raise RuntimeError('CLI exited unsuccessfully')
    events=[json.loads(line) for line in raw['stdout'].splitlines() if line.strip()]
    if m['provider']=='openai':
        items=[e['item'] for e in events if e.get('type') in ('item.started','item.completed') and 'item' in e]
        if any(i.get('type') not in ('agent_message','reasoning') for i in items): raise ValueError('unexpected tool or item')
        if any(e.get('type') in ('turn.failed','error') for e in events): raise RuntimeError('failed turn')
        turns=[e for e in events if e.get('type')=='turn.completed']
        msgs=[e['item']['text'] for e in events if e.get('type')=='item.completed' and e['item'].get('type')=='agent_message']
        if len(turns)!=1 or len(msgs)!=1: raise ValueError('expected one completed turn and answer')
        return msgs[0],turns[0].get('usage'),None
    # Antigravity NDJSON protocol; reject unknown events/steps rather than assume no tools.
    if any(e.get('event') not in ('init','step_update','result') for e in events):
        raise ValueError('unexpected Antigravity event')
    for e in events:
        if e.get('event')=='step_update':
            step=e['step_update']
            if step.get('step_type') not in ('user_input','agent_response','checkpoint','thinking','reasoning') or any(k in step for k in ('tool_info','tool_name','subagent_info')):
                raise ValueError('unexpected step or tool use')
    init=[e['init'] for e in events if e.get('event')=='init']
    end=[e['result'] for e in events if e.get('event')=='result']
    if len(init)!=1 or len(end)!=1 or events[0].get('event')!='init' or events[-1].get('event')!='result':
        raise ValueError('incomplete Antigravity session')
    result=end[0]
    if result.get('status')!='SUCCESS' or result.get('num_turns')!=1:
        raise ValueError('expected one successful turn')
    model=init[0].get('model')
    if model is not None and model!=m['id']: raise ValueError('unexpected session model')
    if init[0].get('permission_mode')!='strict': raise ValueError('Antigravity strict permission mode not confirmed')
    return result['response'],result.get('usage'),model

def mock_response(m):
    text=json.dumps(dict.fromkeys(ATTR,3))
    if m['provider']=='openai': events=[{'type':'item.completed','item':{'type':'agent_message','text':text}},{'type':'turn.completed','usage':{}}]
    else: events=[{'event':'init','init':{'model':m['id'],'permission_mode':'strict'}},{'event':'step_update','step_update':{'step_type':'agent_response','text_delta':text}},{'event':'result','result':{'status':'SUCCESS','num_turns':1,'response':text,'usage':{}}}]
    return {'stdout':'\n'.join(map(json.dumps,events)),'stderr':'','returncode':0}

def evaluate_response(rec,m):
    text,usage,model=extract(m,rec['raw'])
    rec['usage']=usage; rec['returned_model']=model
    _,rec['response_format']=normalize_response(text)
    rec['scores']=parse(text)
    rec['status']='valid'
    rec.pop('error',None)


def migrate_pilot(out,jobs,fingerprint,previous_fingerprint):
    """Offline migration: verify identity, preserve raw data, archive old database."""
    path=out/'runs.sqlite3'
    if not path.is_file(): raise SystemExit('Existing pilot database not found')
    expected={f"{r['id']}:{m['provider']}:{m['id']}:{i}":(r,m,i,p) for r,m,i,p in jobs}
    db=sqlite3.connect(path)
    try:
        rows=db.execute('SELECT id,fingerprint,record FROM runs').fetchall()
        if not rows: raise SystemExit('No records to migrate')
        if any(fp!=previous_fingerprint for _,fp,_ in rows):
            raise SystemExit('Previous fingerprint mismatch; no records changed')
        updates=[]; recovered=0
        for key,fp,record in rows:
            rec=json.loads(record)
            if key not in expected: raise SystemExit('Unknown job: '+key)
            r,m,i,p=expected[key]
            identity={'id':key,'code_id':r['id'],'provider':m['provider'],'model':m['id'],'repetition':i,'split':'pilot','mock':False,'prompt_sha256':sha(p.encode())}
            if any(rec.get(k)!=v for k,v in identity.items()): raise SystemExit('Job identity mismatch: '+key)
            original_status=rec['status']; original_error=rec.get('error')
            if original_status in ('valid','invalid') and 'raw' in rec:
                candidate=dict(rec)
                try:
                    evaluate_response(candidate,m)
                except (ValueError,TypeError,KeyError,IndexError,RuntimeError):
                    if original_status=='valid': raise SystemExit('Previously valid record failed revalidation: '+key)
                else:
                    if original_status=='valid' and candidate['scores']!=rec.get('scores'):
                        raise SystemExit('Previously valid scores changed: '+key)
                    if original_status=='invalid' and candidate['response_format']!='markdown_fenced':
                        raise SystemExit('Unexpected recovery outside Markdown normalization: '+key)
                    rec=candidate
                    recovered+=int(original_status=='invalid')
            rec['migration']={'previous_fingerprint':fp,'previous_status':original_status,'previous_error':original_error,'migrated_at':now(),'reason':'markdown_fence_normalization'}
            updates.append((fingerprint,json.dumps(rec,ensure_ascii=False),key))
        backup=out/('runs.pre_normalization.'+datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')+'.sqlite3')
        with sqlite3.connect(backup) as dest: db.backup(dest)
        with db:
            db.executemany('UPDATE runs SET fingerprint=?,record=? WHERE id=?',updates)
        print('Migrated:',len(updates),'Recovered:',recovered,'Backup:',backup)
    finally: db.close()


def main():
    a=argparse.ArgumentParser(); a.add_argument('--split',choices=['pilot','definitive'],required=True); a.add_argument('--execute',action='store_true'); a.add_argument('--mock',action='store_true'); a.add_argument('--limit',type=int); a.add_argument('--provider',choices=['openai','google']); a.add_argument('--approve-definitive',action='store_true'); a.add_argument('--migrate-pilot',action='store_true'); a.add_argument('--previous-script',type=Path); args=a.parse_args()
    if args.migrate_pilot and (args.split!='pilot' or args.execute or args.mock or args.provider or args.limit or not args.previous_script): a.error('migration requires --split pilot --migrate-pilot --previous-script PATH, without execution or filters')
    if args.previous_script and not args.migrate_pilot: a.error('--previous-script requires --migrate-pilot')
    if args.execute and args.mock: a.error('choose mock OR execute')
    if args.limit is not None and args.limit<1: a.error('positive limit required')
    if args.execute and args.split=='definitive' and not args.approve_definitive: a.error('pilot must be reviewed; pass --approve-definitive')
    cb=(ROOT/'config/experiment.json').read_bytes(); c=json.loads(cb); pb=(ROOT/'prompts/evaluation.txt').read_bytes(); template=pb.decode(); mb=(ROOT/'dataset/metadata.csv').read_bytes(); rows=list(csv.DictReader(mb.decode().splitlines())); jobs=[]
    for r in rows:
        if r['split']!=args.split: continue
        b=(ROOT/'dataset'/r['file']).read_bytes()
        if sha(b)!=r['code_sha256']: raise SystemExit('dataset hash mismatch')
        p=template.replace('{{CODIGO}}',b.decode());
        for m in c['models']:
            for i in range(1,c['repetitions'][args.split]+1): jobs.append((r,m,i,p))
    random.Random(c['seed']).shuffle(jobs)
    fingerprint=sha(cb+pb+mb+Path(__file__).read_bytes()); print('Planned:',len(jobs),'Fingerprint:',fingerprint)
    if args.migrate_pilot:
        old_fp=sha(cb+pb+mb+args.previous_script.read_bytes())
        migrate_pilot(ROOT/'results'/'real'/'pilot',jobs,fingerprint,old_fp)
        return
    if not (args.execute or args.mock): return
    versions={}
    if args.execute:
        for m in c['models']:
            if args.provider and m['provider']!=args.provider: continue
            v=invoke(m['cli'],['--version'],env=clean_env(),timeout=30)
            if v.returncode: raise SystemExit('CLI version check failed')
            versions[m['provider']]=v.stdout.strip()
    if args.provider: jobs=[j for j in jobs if j[1]['provider']==args.provider]
    out=ROOT/'results'/('mock' if args.mock else 'real')/args.split; out.mkdir(parents=True,exist_ok=True)
    db=sqlite3.connect(out/'runs.sqlite3'); db.execute('CREATE TABLE IF NOT EXISTS runs (id TEXT PRIMARY KEY, fingerprint TEXT, record TEXT)'); db.commit()
    if any(x[0]!=fingerprint for x in db.execute('SELECT DISTINCT fingerprint FROM runs')): raise SystemExit('Configuration changed; archive existing results first')
    for (record,) in db.execute('SELECT record FROM runs'):
        previous=json.loads(record)
        provider=previous['provider']
        if provider in versions and previous.get('cli_version')!=versions[provider]:
            raise SystemExit('CLI version changed; archive results first')
    count=0
    for r,m,i,p in jobs:
        key=f"{r['id']}:{m['provider']}:{m['id']}:{i}"
        rec={'id':key,'code_id':r['id'],'provider':m['provider'],'model':m['id'],'repetition':i,'split':args.split,'mock':args.mock,'prompt_sha256':sha(p.encode()),'started_at':now(),'status':'pending','transport':'cli','cli_version':versions.get(m['provider'])}
        # Reserve before network call: interrupted or failed attempts are never retried automatically.
        try:
            db.execute('INSERT INTO runs VALUES (?,?,?)',(key,fingerprint,json.dumps(rec))); db.commit()
        except sqlite3.IntegrityError: continue
        start=time.monotonic()
        try:
            raw=mock_response(m) if args.mock else request(m,p,c)
            rec['raw']=raw
            try:
                evaluate_response(rec,m)
            except (ValueError,TypeError,KeyError,IndexError) as e:
                rec['status']='invalid'; rec['error']=str(e)
        except Exception as e:
            rec['status']='cli_error'; rec['error']=str(e)
        rec['elapsed_seconds']=round(time.monotonic()-start,3); rec['finished_at']=now(); db.execute('UPDATE runs SET record=? WHERE id=?',(json.dumps(rec,ensure_ascii=False),key)); db.commit(); count+=1; print(key,rec['status'],flush=True)
        if rec['status']!='valid': break
        if args.limit and count>=args.limit: break
    db.close()
if __name__=='__main__': main()
