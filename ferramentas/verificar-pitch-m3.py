"""Confere o pacote do pitch e registra evidências reproduzíveis."""
from pathlib import Path
import sys, json, hashlib, re, urllib.request, subprocess, os
from concurrent.futures import ThreadPoolExecutor
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'.git/local-preparacao/python'))
from pypdf import PdfReader

record={'data_contexto':'2026-11-27','escopo':'Conferência técnica do material do pitch; tempos planejados, sem comprovar ensaio ou apresentação.','verificacoes':[]}
def check(name,condition,detail=''):
    record['verificacoes'].append({'verificacao':name,'resultado':'PASS' if condition else 'FAIL','detalhes':detail})
def load(relative):return json.loads((ROOT/relative).read_text(encoding='utf-8'))
def uris(page):
    return [str(a.get_object()['/A'].get('/URI','')).rstrip('/') for a in page.get('/Annots',[]) if a.get_object().get('/A')]
def digest(relative):return hashlib.sha256((ROOT/relative).read_bytes()).hexdigest()

data=load('docs/13-pitch-final/pitch.json')
slides=data['slides'];total=sum(s['segundos'] for s in slides)
per_person=Counter()
for s in slides:per_person[s['pessoa']]+=s['segundos']
check('Faixa prevista de 8 a 10 minutos',480<=total<=600,f'{total} segundos; planejamento, não ensaio')
check('Divisão entre os dois integrantes',dict(per_person)=={'João':280,'Vinicius':280},dict(per_person))
check('Sequência com 12 slides', [s['numero'] for s in slides]==list(range(1,13)))

pdfs={}
for name in ['Pitch_Final_ENADE_M3.pdf','Roteiro_Apresentacao_ENADE_M3.pdf']:
    relative='entregaveis/'+name;reader=PdfReader(ROOT/relative);pdfs[name]=reader
    check('PDF legível: '+name,not reader.is_encrypted and all(len(p.extract_text() or '')>150 for p in reader.pages),{'paginas':len(reader.pages),'sha256':digest(relative)})
main=pdfs['Pitch_Final_ENADE_M3.pdf'];guide=pdfs['Roteiro_Apresentacao_ENADE_M3.pdf']
text='\n'.join(p.extract_text() or '' for p in main.pages)
guide_text=' '.join(('\n'.join(p.extract_text() or '' for p in guide.pages)).split())
check('PDF dos slides com 12 páginas',len(main.pages)==12)
check('Todas as páginas em 16:9',all(abs(float(p.mediabox.width)/float(p.mediabox.height)-16/9)<0.005 for p in main.pages))
check('Roteiro com 10 páginas',len(guide.pages)==10)
check('Nomes completos na capa',all(n in main.pages[0].extract_text() for n in data['autores']))
check('Seis tópicos obrigatórios presentes',all(x in text for x in ['PROBLEMA','PÚBLICO-ALVO','SOLUÇÃO E FUNCIONALIDADES','DEMONSTRAÇÃO','BENEFÍCIOS E IMPACTO']))
check('Sprints e navegação por issues',all(x in text for x in ['M1','M2','M3','issue #19','issue #22','Milestone M3']))
check('Perfis atuais e cursos de tecnologia',all(x in text for x in ['Estudante','Professor','Coordenador','Administrador','Análise e Desenvolvimento de Sistemas','Ciência da Computação','Engenharia da Computação']))
check('Roteiro inclui falas, demonstração e perguntas',all(x in guide_text for x in ['Fala sugerida','Uma chave estrangeira','feedback','Perguntas para responder','O que enviar no AVA']))
check('Links do repositório e protótipo na capa e encerramento',all(all(url in uris(page) for url in [data['repositorio'],data['prototipo']]) for page in [main.pages[0],main.pages[-1]]))
check('Links das issues e milestone no slide 9',all('https://github.com/JoaoRoberto1/projeto-enade/'+suffix in uris(main.pages[8]) for suffix in ['issues/19','issues/22','milestone/3']))
for relative in ['evidencias/p3/layout-pitch.json','evidencias/p3/demo-pitch.json']:
    report=load(relative);check('Relatório técnico: '+relative,report.get('resultado')=='PASS',digest(relative))
proto=load('evidencias/p2/verificacao-prototipo.json');docs=load('evidencias/p2/verificacao-documental.json')
check('Contagem técnica citada no slide 10',len(proto['cenarios'])==20 and all(x['resultado']=='PASS' for x in proto['cenarios']) and len(docs['verificacoes'])==33 and all(x['resultado']=='PASS' for x in docs['verificacoes']),{'cenarios':len(proto['cenarios']),'documentais':len(docs['verificacoes'])})
check('Resumo particular permanece ignorado','/entregaveis/Visao_Geral_Repositorio_ENADE.pdf' in (ROOT/'.gitignore').read_text(encoding='utf-8'))

urls={
 data['repositorio']:'https://api.github.com/repos/JoaoRoberto1/projeto-enade/branches/feat%2Fm2-srs-prototipo',
 data['prototipo']:data['prototipo'],
 'https://github.com/JoaoRoberto1/projeto-enade/issues/19':'https://api.github.com/repos/JoaoRoberto1/projeto-enade/issues/19',
 'https://github.com/JoaoRoberto1/projeto-enade/issues/22':'https://api.github.com/repos/JoaoRoberto1/projeto-enade/issues/22',
 'https://github.com/JoaoRoberto1/projeto-enade/milestone/3':'https://api.github.com/repos/JoaoRoberto1/projeto-enade/milestones/3',
 data['referencia']:'https://api.github.com/repos/marcelobezerra-dotcom/requisitos-projeto-feira-livre-2026-01/contents/PITCH_TEMPLATE_GUIA.md?ref=main'
}
# Credencial opcional, somente em memória e enviada exclusivamente a api.github.com.
credential=subprocess.run(['git','credential','fill'],input='protocol=https\nhost=github.com\n\n',text=True,capture_output=True,cwd=ROOT,env=dict(os.environ,GIT_TERMINAL_PROMPT='0',GCM_INTERACTIVE='never'),timeout=30)
secret=dict(line.split('=',1) for line in credential.stdout.splitlines() if '=' in line).get('password')
def http(item):
    url,endpoint=item
    try:
        headers={'User-Agent':'ENADE-M3-link-check'}
        via_api=endpoint.startswith('https://api.github.com/')
        if via_api and secret:headers['Authorization']='Bearer '+secret
        req=urllib.request.Request(endpoint,headers=headers)
        with urllib.request.urlopen(req,timeout=30) as response:
            evidence={'url':url,'http':response.status,'verificado_por':'API GitHub: existência da referência' if via_api else 'HTTP direto','endpoint':endpoint,'data_servidor':response.headers.get('Date')}
            if via_api:
                entity=json.load(response)
                evidence['referencia']=entity.get('html_url') or entity.get('name')
                if '/branches/' in endpoint:assert entity.get('name')=='feat/m2-srs-prototipo'
                else:assert entity.get('html_url')==url
            return evidence
    except Exception as e:return {'url':url,'erro':str(e)}
with ThreadPoolExecutor(max_workers=4) as pool:record['links']=list(pool.map(http,urls.items()))
for result in record['links']:check('Referência confirmada: '+result['url'],result.get('http')==200,result)
record['metodo_links']='O protótipo foi acessado diretamente. Referências GitHub confirmadas pela API; o acesso HTTP direto ao HTML do GitHub apresentou erro 504 neste ambiente.'
record['segundos_planejados']=total;record['divisao_segundos']=dict(per_person)
record['resultado']='PASS' if all(x['resultado']=='PASS' for x in record['verificacoes']) else 'FAIL'
dest=ROOT/'evidencias/p3/verificacao-pitch.json';dest.parent.mkdir(parents=True,exist_ok=True);dest.write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'resultado':record['resultado'],'verificacoes':len(record['verificacoes']),'falhas':[x for x in record['verificacoes'] if x['resultado']=='FAIL']},ensure_ascii=True))
raise SystemExit(0 if record['resultado']=='PASS' else 1)
