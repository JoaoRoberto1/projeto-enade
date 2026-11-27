# Pitch final — Atividade 3 / M3

**João Roberto de Oliveira Felix e Vinicius Lisboa de Albuquerque** · Trilha ENADE / Sistema de Apoio ao ENADE · Unifor.

O pitch reúne o que o projeto propõe, o que existe no repositório e o que pode ser demonstrado no protótipo. Preparado em **27/11/2026**, com tempo planejado de **9min20s**, incluindo demonstrações e GitHub. O tempo depende de ensaio pelo grupo.

## Materiais prontos

| Material | Uso |
|---|---|
| [Slides em PDF](../../entregaveis/Pitch_Final_ENADE_M3.pdf) | Apresentar em tela cheia e anexar no AVA. 12 páginas, 16:9. |
| [Roteiro em PDF](../../entregaveis/Roteiro_Apresentacao_ENADE_M3.pdf) | Estudar as falas, ensaiar os cliques e preparar respostas. 10 páginas. |
| [Protótipo público](https://trilha-enade-p2-joao-vinicius.aloftwalrus8.chatgpt.site) | Demonstrar estudante, professor e feedback individual. |
| [Repositório na versão atual](https://github.com/JoaoRoberto1/projeto-enade/tree/feat/m2-srs-prototipo) | Abrir o README, documentos e issues durante a apresentação. |

**Entrega no AVA:** `Pitch_Final_ENADE_M3.pdf` e o link da versão atual do repositório. O roteiro serve para preparação do grupo; não substitui os slides. A atividade exige concluir o projeto até **29/11/2026**. O enunciado recebido não informa um horário específico para o envio desta atividade.

## Estrutura e divisão

| Slides | Assunto | Responsável | Tempo |
|---|---|---|---|
| 1–4 | Abertura, problema, público, solução e funcionalidades | João | 2min30s |
| 5–6 | Evolução M1/M2/M3 e feedback incorporado | Vinicius | 1min30s |
| 7 | Demonstração do estudante | João | 1min30s |
| 8–10 | Professor, GitHub/issues e qualidade | Vinicius | 3min10s |
| 11–12 | Benefícios, próximos passos e encerramento | João | 40s |

Total: **9min20s**. Cada integrante: **4min40s**. O roteiro traz a fala sugerida de cada slide, a ação na tela e a passagem de palavra. Os tempos não são resultados de ensaio humano.

## Preparação da demonstração

Abrir uma janela privativa nova e manter a mesma janela ao trocar os perfis. Os dados são fictícios e ficam no navegador. Separar as abas do PDF, protótipo, repositório, [issue #19 da M2](https://github.com/JoaoRoberto1/projeto-enade/issues/19), [issue #22 da M3](https://github.com/JoaoRoberto1/projeto-enade/issues/22) e [milestone M3](https://github.com/JoaoRoberto1/projeto-enade/milestone/3).

1. Como Estudante, iniciar uma questão de **ADS / Banco de Dados / 2026**, com duração de 2 minutos. Marcar **Uma chave estrangeira**, salvar e finalizar. Mostrar resultado e comentário.
2. Como Professor, abrir Revisão pedagógica, selecionar Ana e o simulado recém-encerrado. Enviar uma orientação coerente com o resultado.
3. Voltar como Estudante e mostrar a orientação em Meu desempenho.
4. Abrir o GitHub, explicar a organização do README e consultar as duas issues e a milestone.

O roteiro detalha o texto do feedback e os cliques. Os prints dos slides 7 e 8 mostram **outro simulado fictício, com 80%**, e servem como apoio se não houver internet. A demonstração ao vivo de uma única questão tem resultado esperado de 100%; nenhuma das duas medidas é a nota oficial do ENADE.

Capturas adicionais: [lista de alunos](assets/professor-alunos.png) e [orientação recebida](assets/aluno-orientacao.png). Elas foram obtidas em uma sessão isolada, sem alterar os dados do navegador dos integrantes.

## Fontes e reprodução

- [pitch.json](pitch.json): conteúdo dos 12 slides, falas, responsáveis, tempos e links.
- [pitch.css](pitch.css): identidade visual e paginação 16:9.
- [pitch.html](pitch.html): fonte HTML gerada; abrir em navegador ou imprimir sem cabeçalho/rodapé.
- [assets/](assets/): capturas reais do protótipo, com dados fictícios.
- [gerar-pitch-m3.py](../../ferramentas/gerar-pitch-m3.py): gera HTML e roteiro PDF.
- [renderizar-pitch-m3.mjs](../../ferramentas/renderizar-pitch-m3.mjs): confere limites do layout e imprime o PDF de slides.
- [verificar-demo-pitch-m3.mjs](../../ferramentas/verificar-demo-pitch-m3.mjs): percorre a demonstração no endereço público, em sessão isolada.
- [verificar-pitch-m3.py](../../ferramentas/verificar-pitch-m3.py): confere conteúdo, PDFs, links e relatórios.

Requisitos: Python com `reportlab` e `pypdf`; Node.js com `playwright`; Chrome instalado; fontes Arial. Pode-se usar as dependências de [requirements-documentacao.txt](../../ferramentas/requirements-documentacao.txt). Para uma instalação isolada no Windows:

```powershell
python -m pip install --target .ferramentas/python reportlab pypdf
npm install --prefix .ferramentas/p2 playwright
$env:PYTHONPATH = '.ferramentas/python'
$env:PLAYWRIGHT_MODULE = '.ferramentas/p2/node_modules/playwright'
python ferramentas/gerar-pitch-m3.py
node ferramentas/renderizar-pitch-m3.mjs
node ferramentas/verificar-demo-pitch-m3.mjs
python ferramentas/verificar-pitch-m3.py
```

Se necessário, informar o executável do Chrome em `CHROME_PATH`. A fonte HTML deve ser regenerada após editar o JSON. A pasta `.ferramentas/` é ignorada. A reprodução usa ferramentas locais; não publica mudanças no protótipo.

## Origem do conteúdo e limites

A estrutura segue o [guia indicado pelo professor](https://github.com/marcelobezerra-dotcom/requisitos-projeto-feira-livre-2026-01/blob/main/PITCH_TEMPLATE_GUIA.md), com adaptação de conteúdo e visual para este projeto. Fontes factuais: [SRS 3.1](../09-srs/SRS.md), [consistência](../10-consistencia/revisao-p2.md), [guia do protótipo](../11-prototipos/README.md), [evidências P2](../../evidencias/p2/README.md) e [estado das issues M3](../../evidencias/github/estado-m3.json).

Os benefícios são esperados. O protótipo não comprova melhoria de aprendizagem, entrevistas, implantação em produção ou aprovação pedagógica. A autenticação é simulada e o armazenamento é local. As pendências históricas da M1 não foram encerradas automaticamente.

O enunciado lista valor total de 1,0 ponto e quatro critérios de 0,5; mantemos os critérios sem recalcular a nota. Se necessário, o grupo pode confirmar a regra de pontuação com o professor.
