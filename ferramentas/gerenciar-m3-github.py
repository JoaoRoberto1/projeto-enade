"""Registra a M3 com estados reais e credenciais Git somente em memória."""
from pathlib import Path
import argparse,json,os,subprocess,urllib.request,urllib.error

ROOT=Path(__file__).resolve().parents[1]
REPO='JoaoRoberto1/projeto-enade';BASE='/repos/'+REPO;BRANCH='feat/m2-srs-prototipo'
parser=argparse.ArgumentParser();parser.add_argument('--preparar',action='store_true');parser.add_argument('--encerrar-tecnicas',action='store_true');parser.add_argument('--commit');args=parser.parse_args()
env=dict(os.environ,GIT_TERMINAL_PROMPT='0',GCM_INTERACTIVE='never')
r=subprocess.run(['git','credential','fill'],input='protocol=https\nhost=github.com\npath='+REPO+'.git\n\n',capture_output=True,text=True,env=env,cwd=ROOT,timeout=30,check=True)
cred=dict(line.split('=',1) for line in r.stdout.splitlines() if '=' in line)
if not cred.get('password'):raise SystemExit('Credencial Git indisponível.')
headers={'Authorization':'Bearer '+cred['password'],'User-Agent':'ENADE-M3-pitch','Accept':'application/vnd.github+json'}
dest=ROOT/'evidencias/github/estado-m3.json'
record=json.loads(dest.read_text(encoding='utf-8')) if dest.exists() else {'data_contexto':'2026-11-27','repositorio':REPO,'branch':BRANCH,'operacoes':[]}
fresh_issues={}
def save():dest.parent.mkdir(parents=True,exist_ok=True);dest.write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def api(path,method='GET',body=None):
 req=urllib.request.Request('https://api.github.com'+path,data=json.dumps(body,ensure_ascii=False).encode('utf-8') if body is not None else None,headers={**headers,'Content-Type':'application/json'},method=method)
 try:
  with urllib.request.urlopen(req,timeout=40) as response:
   data=json.load(response)
   if method in ['POST','PATCH'] and path.startswith(BASE+'/issues') and isinstance(data,dict) and 'number' in data:fresh_issues[data['number']]=data
   record['operacoes'].append({'metodo':method,'endpoint':path,'http':response.status,'data_servidor':response.headers.get('Date')});save();return data
 except urllib.error.HTTPError as e:raise RuntimeError(f'GitHub {method}: HTTP {e.code}') from None
def pages(path):
 out=[]
 for page in range(1,101):
  batch=api(path+('&' if '?' in path else '?')+f'per_page=100&page={page}');out+=batch
  if len(batch)<100:return out
 raise RuntimeError('Paginação excedida.')
milestones=pages(BASE+'/milestones?state=all');issues=pages(BASE+'/issues?state=all')
matches=[m for m in milestones if m['title']=='M3' or m['title'].startswith('M3 —')]
if len(matches)>1:raise SystemExit('Mais de uma M3 encontrada.')
milestone=matches[0] if matches else None
tasks=[]
for p in sorted((ROOT/'docs/13-pitch-final/issues').glob('M3-*.md')):
 body=p.read_text(encoding='utf-8');tasks.append({'id':p.stem,'title':body.splitlines()[0].removeprefix('# '),'body':body})
if args.preparar:
 if not milestone:milestone=api(BASE+'/milestones','POST',{'title':'M3 — Sprint 3: Ajustes e Pitch Final','description':'Sprint acadêmica de 23/11 a 29/11/2026. Ajustes do protótipo, slides, roteiro e verificação. Ensaio, apresentação e envio no AVA dependem da execução real pelos integrantes.','due_on':'2026-11-30T02:59:59Z'})
 for task in tasks:
  if any(i['title']==task['title'] for i in issues if 'pull_request' not in i):continue
  issues.append(api(BASE+'/issues','POST',{'title':task['title'],'body':task['body'],'milestone':milestone['number'],'labels':['documentation']}))
if not milestone:raise SystemExit('M3 ainda não registrada; executar --preparar.')
if args.encerrar_tecnicas:
 if not args.commit:raise SystemExit('É necessário informar o commit completo publicado.')
 branch=api(BASE+'/branches/'+BRANCH.replace('/','%2F'))
 if branch['commit']['sha']!=args.commit:raise SystemExit('O commit deve ser o HEAD remoto da branch.')
 report=json.loads((ROOT/'evidencias/p3/verificacao-pitch.json').read_text(encoding='utf-8'))
 if report.get('resultado')!='PASS':raise SystemExit('Conferência do pitch ainda não aprovada.')
 for task in tasks:
  if task['id']=='M3-04':continue
  matches=[i for i in issues if i['title']==task['title'] and 'pull_request' not in i]
  if len(matches)!=1:raise SystemExit('Issue ausente ou ambígua: '+task['id'])
  issue=matches[0]
  if issue['state']=='closed':continue
  body=task['body']+'\n\n## Evidência da conclusão\n\nPacote publicado no [commit '+args.commit[:7]+'](https://github.com/'+REPO+'/commit/'+args.commit+'). [Slides em PDF](https://github.com/'+REPO+'/blob/'+BRANCH+'/entregaveis/Pitch_Final_ENADE_M3.pdf) · [Verificação técnica](https://github.com/'+REPO+'/blob/'+BRANCH+'/evidencias/p3/verificacao-pitch.json).\n\nEnsaio, apresentação e envio permanecem na M3-04.\n'
  updated=api(BASE+'/issues/'+str(issue['number']),'PATCH',{'body':body,'state':'closed','state_reason':'completed'})
  if updated['state']!='closed':raise SystemExit('GitHub não confirmou o encerramento da issue '+str(issue['number']))
 record['commit_entrega']=args.commit
all_issues=pages(BASE+'/issues?state=all')
# Uma listagem pode demorar a refletir mutações recém-confirmadas pela API.
all_issues=list({**{i['number']:i for i in all_issues},**fresh_issues}.values())
record['milestone']={k:milestone.get(k) for k in ['number','title','html_url','state','due_on','created_at']}
record['issues']=[{k:i.get(k) for k in ['number','title','html_url','state','created_at','closed_at']} for i in all_issues if 'pull_request' not in i and i.get('milestone',{} ) and i['milestone']['number']==milestone['number']]
record['sprints']=[]
for number in [1,2,milestone['number']]:
 items=[i for i in all_issues if 'pull_request' not in i and i.get('milestone') and i['milestone']['number']==number]
 record['sprints'].append({'milestone':number,'issues':[{'number':i['number'],'title':i['title'],'state':i['state'],'html_url':i['html_url']} for i in items],'abertas':sum(i['state']=='open' for i in items),'fechadas':sum(i['state']=='closed' for i in items)})
record['observacao']='Contagens calculadas pelos estados individuais das issues. Datas registram operações reais. M3-04 permanece aberta até execução real; histórico M1/M2 preservado.'
save();print(json.dumps({'milestone':milestone['html_url'],'issues':record['issues']},ensure_ascii=True))
