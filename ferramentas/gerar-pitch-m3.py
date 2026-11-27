"""Gera a fonte HTML dos slides e o roteiro PDF; dados editoriais em pitch.json."""
from pathlib import Path
import sys, json, html
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / '.git/local-preparacao/python'))
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

SOURCE = ROOT / 'docs/13-pitch-final'
DATA = json.loads((SOURCE / 'pitch.json').read_text(encoding='utf-8'))
OUT = ROOT / 'entregaveis'
OUT.mkdir(exist_ok=True)
def esc(value): return html.escape(str(value))
def clock(seconds): return f'{seconds // 60}:{seconds % 60:02d}'

slides = []
for slide in DATA['slides']:
    content = slide['html'].replace('{{repo}}', DATA['repositorio']).replace('{{site}}', DATA['prototipo'])
    head = '' if slide['layout'] in ['cover', 'closing'] else f"<header><p class='section'>{esc(slide['secao'])}</p><h1>{esc(slide['titulo'])}</h1></header>"
    slides.append(f"<section class='slide {slide['tema']} {slide['layout']}' id='slide-{slide['numero']}' aria-label='{esc(slide['titulo'])}'>{head}<div class='slide-content'>{content}</div><footer class='footer'><span><b>TRILHA ENADE</b> · Unifor · Pitch final / M3</span><span>{slide['numero']:02d} / 12</span></footer></section>" if slide['layout'] not in ['cover', 'closing'] else f"<section class='slide {slide['tema']} {slide['layout']}' id='slide-{slide['numero']}' aria-label='{esc(slide['titulo'])}'>{content}<footer class='footer'><span><b>TRILHA ENADE</b> · Unifor · Pitch final / M3</span><span>{slide['numero']:02d} / 12</span></footer></section>")
(SOURCE / 'pitch.html').write_text("<!doctype html>\n<html lang='pt-BR'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width, initial-scale=1'><title>Pitch final — Trilha ENADE</title><link rel='stylesheet' href='pitch.css'></head><body>\n" + '\n'.join(slides) + '\n</body></html>\n', encoding='utf-8')

fonts = Path('C:/Windows/Fonts')
pdfmetrics.registerFont(TTFont('Arial', str(fonts / 'arial.ttf')))
pdfmetrics.registerFont(TTFont('Arial-Bold', str(fonts / 'arialbd.ttf')))
pdfmetrics.registerFontFamily('Arial', normal='Arial', bold='Arial-Bold', italic='Arial', boldItalic='Arial-Bold')
navy, teal, gray = colors.HexColor('#112c3a'), colors.HexColor('#137f75'), colors.HexColor('#526874')
styles = getSampleStyleSheet()
for name, size, leading, color, space in [('TitleM3',27,32,navy,16),('HeadingM3',18,23,teal,11),('SubM3',12,16,teal,7),('BodyM3',11,16,navy,10),('SmallM3',9,12,gray,7)]:
    styles.add(ParagraphStyle(name,fontName='Arial-Bold' if name in ['TitleM3','HeadingM3','SubM3'] else 'Arial',fontSize=size,leading=leading,textColor=color,spaceAfter=space,alignment=TA_LEFT))
story=[]
def p(text, style='BodyM3'): story.append(Paragraph(text, styles[style]))
def heading(text): p(esc(text), 'HeadingM3')
def item(label, text): p(f'<b>{esc(label)}</b> {esc(text)}')
def link(label, url): return f'<a href="{esc(url)}" color="#137f75">{esc(label)}</a>'

p('Roteiro de apresentação', 'TitleM3')
p('Trilha ENADE · Atividade 3 · Pitch final / M3', 'SubM3')
p('<br/>'.join(esc(x) for x in DATA['autores']))
p('Planejamento de <b>9min20s</b>, dentro da faixa de 8 a 10 minutos. Cada integrante tem 4min40s. Os tempos incluem os cliques da demonstração e são estimados: confirmem no ensaio. Perguntas do professor ficam após o pitch.')
rows = [[Paragraph('<b>Slides</b>',styles['SmallM3']),Paragraph('<b>Conteúdo</b>',styles['SmallM3']),Paragraph('<b>Quem / tempo</b>',styles['SmallM3'])]]
for a,b,c in [('1–4','Abertura, problema, público e solução','João · 2min30s'),('5–6','Sprints e feedback incorporado','Vinicius · 1min30s'),('7','Demonstração do estudante','João · 1min30s'),('8–10','Professor, GitHub e qualidade','Vinicius · 3min10s'),('11–12','Benefícios e encerramento','João · 40s')]: rows.append([Paragraph(esc(x),styles['BodyM3']) for x in [a,b,c]])
t=Table(rows,colWidths=[55,272,164]);t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#e2f2eb')),('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),9),('RIGHTPADDING',(0,0),(-1,-1),9),('TOPPADDING',(0,0),(-1,-1),8),('BOTTOMPADDING',(0,0),(-1,-1),6),('LINEBELOW',(0,0),(-1,-1),0.5,colors.HexColor('#d6e4df'))]));story.append(t);story.append(Spacer(1,15))
heading('Antes de começar')
item('1.', 'Abram o PDF em tela cheia e deixem as abas do protótipo, da branch atual, das issues #19 e #22 e da milestone M3 prontas.')
item('2.', 'Usem uma janela privativa nova para a demonstração. Mantenham a mesma janela aberta ao alternar os perfis; as informações são locais ao navegador.')
item('3.', 'Façam um ensaio cronometrado. Se passar de 10 minutos, encurtem as explicações; preservem as demonstrações e a navegação pelas issues.')
p(link('Abrir protótipo',DATA['prototipo'])+' · '+link('Abrir repositório na branch atual',DATA['repositorio']))
p('Roteiro de apoio: falem com suas palavras, sem ler o PDF inteiro. O material não comprova ensaio, apresentação ou envio no AVA.', 'SmallM3')
story.append(PageBreak())
elapsed=0
for index, slide in enumerate(DATA['slides']):
    heading(f"{slide['numero']:02d}. {slide['titulo'].replace(chr(10),' ')}")
    p(f"<b>{slide['pessoa']}</b> · {slide['segundos']} segundos · trecho {clock(elapsed)}–{clock(elapsed + slide['segundos'])}", 'SubM3')
    p('<b>Fala sugerida</b><br/>'+esc(slide['fala']))
    p('<b>Na tela</b><br/>'+esc(slide['acao']))
    if slide['transicao']: p('<b>Passagem</b> '+esc(slide['transicao']), 'SmallM3')
    elapsed+=slide['segundos']
    if index % 2 == 1: story.append(PageBreak())
    else: story.append(Spacer(1,17))

p('Demonstração: caminho do aluno', 'TitleM3')
p('Slide 7 · João · 90 segundos', 'SubM3')
p('Roteiro curto com uma questão. Testado em contexto separado; executar ao vivo durante a apresentação.')
for label, text in [
('1. Entrar.', 'No protótipo público, clique no cartão de demonstração Estudante (Ana). Abra Simulados no menu.'),
('2. Configurar.', 'Curso: Análise e Desenvolvimento de Sistemas. Disciplina: Banco de Dados. Ano: 2026. Quantidade: 1. Duração: 2 minutos. Clique em Iniciar simulado.'),
('3. Responder.', 'Na questão “Integridade entre respostas e questões”, escolha “Uma chave estrangeira.” e clique em Salvar resposta.'),
('4. Encerrar.', 'Clique em Finalizar e confirme o encerramento. Abra o item de revisão para mostrar a alternativa correta e o comentário.'),
('5. Explicar.', 'O resultado esperado é 1 acerto em 1 questão: 100% neste exemplo. Não equivale à nota oficial do ENADE. O print do slide usa outro simulado fictício, com 80%.'),
('6. Passar a palavra.', 'Deixe o simulado encerrado. O professor vai consultar essa mesma tentativa. Volte ao slide 8 por alguns segundos e então retome o protótipo.')]: item(label,text)
heading('Se a demonstração travar')
p('Não gastem o tempo tentando corrigir a máquina. Mostrem os prints dos slides 7 e 8 e expliquem o fluxo. Eles são capturas reais do protótipo com dados fictícios. Com internet disponível, o simulado já preenchido da Ana também permite demonstrar a consulta e o feedback sem iniciar uma nova tentativa.')
heading('O que dizer em linguagem simples')
p('“Escolhemos o conteúdo, respondemos, encerramos e recebemos a correção. O histórico permite voltar aos resultados; o professor pode orientar o próximo estudo.”')
story.append(PageBreak())

p('Demonstração: feedback e GitHub', 'TitleM3')
p('Slides 8 e 9 · Vinicius · 90 + 60 segundos', 'SubM3')
for label, text in [
('1. Trocar de perfil.', 'Use Sair. Na mesma janela, entre como Professor (Lucas). Abra Revisão pedagógica e selecione Ana.'),
('2. Escolher a tentativa.', 'Selecione o simulado recém-encerrado, com 1 questão e 100%. Confira o resultado por disciplina antes de escrever.'),
('3. Enviar.', 'Escreva: “Ana, você aplicou corretamente a chave estrangeira. No próximo estudo, pratique preservação de versões e compare seus resultados.” Clique em Enviar feedback.'),
('4. Mostrar ao aluno.', 'Saia e entre como Estudante, na mesma janela. Abra Meu desempenho para mostrar a orientação recebida. O Coordenador Administrador tem a mesma revisão pedagógica.'),
('5. Abrir o GitHub.', 'Na branch feat/m2-srs-prototipo, mostre o índice do README e as pastas docs, prototipo, evidencias e entregaveis.'),
('6. Abrir duas issues.', 'Na #19, mostre a entrega do protótipo da M2. Na #22, mostre os ajustes do feedback na M3. Aponte o estado e o link da evidência; não leia o texto todo.'),
('7. Mostrar a M3.', 'Abra a milestone 3. A #25 acompanha ensaio, apresentação e envio. Ela permanece aberta até a execução real. Depois, retorne ao slide 10.')]: item(label,text)
p('Se usar o simulado fictício de 80% já existente, adapte o feedback ao resultado: “Ana, revise preservação de versões em Banco de Dados e responda todos os itens no próximo simulado.” Não atribua 100% a essa tentativa.', 'SmallM3')
p(link('Issue #19 · protótipo M2','https://github.com/JoaoRoberto1/projeto-enade/issues/19')+' · '+link('Issue #22 · ajustes M3','https://github.com/JoaoRoberto1/projeto-enade/issues/22')+' · '+link('Milestone M3','https://github.com/JoaoRoberto1/projeto-enade/milestone/3'))
story.append(PageBreak())

p('Perguntas para responder com segurança', 'TitleM3')
for question, answer in [
('Qual é a diferença entre SRS, UML e protótipo?', 'O SRS descreve o que o sistema deve fazer. A UML representa atores, estrutura e fluxos em diagramas. O protótipo permite navegar por essas ideias. A matriz de consistência conecta os três.'),
('O sistema já funciona como produto real?', 'Os fluxos de navegação funcionam com dados fictícios no navegador. Ainda faltam backend, contas reais e validação com usuários. O objetivo desta entrega é demonstrar os requisitos e a experiência proposta.'),
('Como o aproveitamento é calculado?', 'Acertos divididos pelo total de questões, multiplicados por 100. Uma questão em branco permanece no total. É uma medida de prática, não a nota oficial do ENADE.'),
('Quem pode acompanhar os alunos?', 'Professor e Coordenador Administrador. O professor vê cursos autorizados; no exemplo, Lucas acompanha ADS. O perfil unificado também reúne as funções de gestão.'),
('Por que ainda existem issues abertas?', 'O GitHub registra o estado real. O histórico da M1 possui pendências e revisões ainda não encerradas; entrevistas e submissões não são presumidas. Na M3, a execução do ensaio, apresentação e AVA depende do grupo.'),
('Já houve melhoria na aprendizagem?', 'Ainda não medimos esse efeito. Os benefícios são esperados. A próxima etapa é validar com usuários e definir indicadores para medir os resultados.')]: item(question,answer)
heading('O que enviar no AVA')
p('<b>1.</b> Arquivo <b>Pitch_Final_ENADE_M3.pdf</b>.<br/><b>2.</b> Link do repositório na versão atual: '+link('JoaoRoberto1/projeto-enade · feat/m2-srs-prototipo',DATA['repositorio'])+'.')
p('O roteiro é material de estudo do grupo. O link do protótipo já está no PDF e no README. Confirmem o recebimento no AVA e registrem a conclusão da issue #25 somente após cumprir as atividades.', 'SmallM3')
p('Estrutura adaptada do '+link('guia de pitch indicado pelo professor',DATA['referencia'])+'. Conteúdo baseado no SRS 3.1, nos relatórios P2, no protótipo e nas issues do próprio projeto. Preparado em '+DATA['data']+'.', 'SmallM3')

def footer(canvas, doc):
    canvas.setStrokeColor(colors.HexColor('#d6e4df'));canvas.line(52,44,A4[0]-52,44)
    canvas.setFont('Arial',8);canvas.setFillColor(gray);canvas.drawString(52,30,'Trilha ENADE · Roteiro do grupo · Pitch final / M3')
    canvas.drawRightString(A4[0]-52,30,str(doc.page))
document=SimpleDocTemplate(str(OUT/'Roteiro_Apresentacao_ENADE_M3.pdf'),pagesize=A4,rightMargin=52,leftMargin=52,topMargin=42,bottomMargin=59,title='Roteiro de apresentação — Trilha ENADE — M3',author=' e '.join(DATA['autores']))
document.build(story,onFirstPage=footer,onLaterPages=footer)
print(json.dumps({'html':'docs/13-pitch-final/pitch.html','roteiro':'entregaveis/Roteiro_Apresentacao_ENADE_M3.pdf','slides':len(DATA['slides']),'segundos':elapsed},ensure_ascii=True))
