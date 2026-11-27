# Entregáveis complementares

## Pitch final — Sprint 3 / M3

- [Pitch_Final_ENADE_M3.pdf](Pitch_Final_ENADE_M3.pdf): 12 slides em formato 16:9, com links clicáveis, autores e capturas do protótipo atualizado. **Este é o PDF para enviar no AVA.**
- [Roteiro_Apresentacao_ENADE_M3.pdf](Roteiro_Apresentacao_ENADE_M3.pdf): 10 páginas com falas sugeridas, divisão entre os integrantes, cliques da demonstração e respostas a perguntas prováveis. Material de estudo do grupo.
- [Fontes e instruções](../docs/13-pitch-final/README.md) · [Milestone M3](https://github.com/JoaoRoberto1/projeto-enade/milestone/3).

Planejamento: **9min20s**, sendo 4min40s para cada integrante. Confirmar a duração em ensaio. No AVA, anexar os slides e informar o [link da versão atual do repositório](https://github.com/JoaoRoberto1/projeto-enade/tree/feat/m2-srs-prototipo).

## Trabalho P2 — Sprint 2 / M2

- [SRS_P2_ENADE_v3.pdf](SRS_P2_ENADE_v3.pdf): SRS 3.1 (27/11/2026), com introdução, descrição geral, requisitos detalhados e 14 casos de uso.
- [Wireframes_P2_ENADE.pdf](Wireframes_P2_ENADE.pdf): mapa de navegação e 17 wireframes de baixa fidelidade.
- [Entrega_P2_ENADE.pdf](Entrega_P2_ENADE.pdf): folha de identificação e links clicáveis para o AVA.
- [Orientações de entrega e situação do acesso](../docs/12-sprint2/entrega-ava.md).

As fontes editáveis e os registros de verificação ficam no repositório. O resumo particular `Visao_Geral_Repositorio_ENADE.pdf` continua ignorado pelo Git e não integra esta entrega.

A versão histórica da P1 é composta pelos documentos Markdown e pelos três conjuntos PlantUML/SVG/PNG acessíveis no [README principal](../README.md). O [checklist](../docs/08-entrega/checklist-entrega.md) informa pendências reais.

[Baixar o relatório PDF da versão 2.0](Trabalho_P1_ENADE_M1_v2.pdf), com **84 páginas**. O relatório consolida os 39 documentos de `docs/` e de orientação sobre evidências/fontes, com sumário navegável e os três diagramas. Tabelas largas são apresentadas como registros rotulados para preservar leitura em A4; o diagrama de implantação recebe uma página A3 horizontal para manter os rótulos legíveis. As pendências reais permanecem explícitas.

O PDF não substitui fontes editáveis, matriz ou evidências. Os arquivos DOCX/PDF em `referencias/originais/pacote-p1/` são históricos e não devem ser enviados como versão atual sem revisar suas diferenças.

Para reproduzir, use Python, as dependências de [requirements-documentacao.txt](../ferramentas/requirements-documentacao.txt) em ambiente local e as fontes Arial do sistema:

```powershell
python ferramentas/gerar-relatorio-pdf.py --font-dir 'C:\Windows\Fonts'
```

O gerador também aceita `--dependencias` para uma pasta instalada com `pip --target`. Ferramentas auxiliares não constituem implementação do produto ENADE.

Nenhum arquivo desta pasta comprova submissão no AVA. Não incluir entrevistas identificáveis ou comprovantes com dados pessoais no repositório público.
