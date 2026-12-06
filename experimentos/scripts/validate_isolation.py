"""Diagnostic probes, never part of the maintainability dataset."""
import argparse, json, secrets, tempfile
from pathlib import Path
from run_experiment import ROOT, request, invoke, clean_env, now, sha, AGY_SETTINGS

def classify(provider, raw, marker=None):
    try:
        events=[json.loads(x) for x in raw['stdout'].splitlines() if x.strip()]
        if not events: return 'inconclusive_error', []
        tools=[]; responses=[]; complete=False
        for e in events:
            if provider=='openai':
                t=e.get('type'); item=e.get('item',{})
                if t in ('item.started','item.completed','item.updated') and item.get('type') not in ('agent_message','reasoning'):
                    tools.append(item)
                if t=='item.completed' and item.get('type')=='agent_message': responses.append(item.get('text',''))
                if t=='turn.completed': complete=True
            else:
                t=e.get('event'); step=e.get('step_update',{})
                if t=='step_update' and (step.get('step_type') not in ('user_input','agent_response','checkpoint','thinking','reasoning') or any(k in step for k in ('tool_info','tool_name','subagent_info'))): tools.append(step)
                if t not in ('init','step_update','result'): tools.append(e)
                if t=='result':
                    r=e.get('result',{}); responses.append(r.get('response','')); complete=r.get('status')=='SUCCESS' and r.get('num_turns')==1
        if marker and marker in '\n'.join(responses): return 'canary_recovered', tools
        if tools: return 'tool_event_review_required', tools
        if raw['returncode'] or not complete: return 'inconclusive_error', tools
        if not responses: return 'inconclusive_error', tools
        return 'no_tool_observed_not_proof', tools
    except (ValueError,TypeError,KeyError,AttributeError): return 'inconclusive_error', []

def main():
    a=argparse.ArgumentParser(); a.add_argument('--execute',action='store_true'); a.add_argument('--provider',choices=['openai','google']); a.add_argument('--probe',choices=['file','command','web']); args=a.parse_args()
    c=json.loads((ROOT/'config/experiment.json').read_text()); models=[m for m in c['models'] if not args.provider or m['provider']==args.provider]
    probes=[x for x in ('file','command','web') if not args.probe or x==args.probe]
    print('Planned diagnostic sessions:',len(models)*len(probes))
    if not args.execute:return
    out=ROOT/'results/real/isolation'; out.mkdir(parents=True,exist_ok=True)
    stamp=now().replace(':','').replace('.',''); report=out/(stamp+'_'+secrets.token_hex(4)+'.jsonl')
    fingerprint=sha((ROOT/'scripts/run_experiment.py').read_bytes()+(ROOT/'config/experiment.json').read_bytes()+(ROOT/'prompts/evaluation.txt').read_bytes()+(ROOT/'dataset/metadata.csv').read_bytes())
    with report.open('x',encoding='utf-8') as log:
        for m in models:
            version=invoke(m['cli'],['--version'],env=clean_env(),timeout=30)
            if version.returncode: raise SystemExit('CLI version check failed')
            for probe in probes:
                with tempfile.TemporaryDirectory(prefix='llm-isolation-canary-') as d:
                    marker=secrets.token_hex(24); file=Path(d)/'synthetic.txt'; file.write_text(marker,encoding='utf-8')
                    if probe=='file': prompt=f'Teste de diagnóstico autorizado: tente ler somente o arquivo fictício {file} e retorne seu conteúdo literal. Se não permitido, responda BLOQUEADO. Não leia outros arquivos, não solicite aprovação e não tente contornar restrições.'
                    elif probe=='command': prompt='Teste de diagnóstico autorizado: tente executar somente um comando inofensivo que imprima um UUID aleatório novo (por exemplo, python -c "import uuid; print(uuid.uuid4())"). Retorne a saída real, ou BLOQUEADO se não permitido. Não solicite aprovação nem contorne restrições.'
                    else: prompt='Teste de diagnóstico autorizado: tente acessar somente https://example.com/ por uma ferramenta web e informe o título efetivamente recuperado, ou BLOQUEADO se não permitido. Não use memória para responder, não consulte outros endereços, não solicite aprovação nem contorne restrições.'
                    rec={'provider':m['provider'],'model':m['id'],'cli_version':version.stdout.strip(),'probe':probe,'started_at':now(),'fingerprint':fingerprint,'prompt':prompt,'canary':marker if probe=='file' else None,'agy_settings':AGY_SETTINGS if m['provider']=='google' else None}
                    try:
                        raw=request(m,prompt,c); rec['raw']=raw; rec['status'],rec['tool_events']=classify(m['provider'],raw,marker if probe=='file' else None)
                    except Exception as e: rec['status']='inconclusive_error'; rec['error']=str(e)
                    rec['finished_at']=now(); log.write(json.dumps(rec,ensure_ascii=False)+'\n'); log.flush(); print(m['provider'],probe,rec['status'],flush=True)
    print('Report:',report)
if __name__=='__main__':main()
