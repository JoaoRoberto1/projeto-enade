# Modelagem UML — P2 e revisão pós-feedback

Cinco modelos conceituais acompanham a SRS atual. A base da P1 continha três modelos; a P2 acrescentou estados e sequência. A revisão de 27/11/2026 atualiza os atores e o acompanhamento pedagógico. A arquitetura de produção permanece proposta; o protótipo é uma demonstração estática.

| Modelo | Explicação e rastreabilidade | Fonte | SVG | PNG |
|---|---|---|---|---|
| Casos de uso | [README](casos-de-uso/README.md) | [PlantUML](casos-de-uso/casos-de-uso.puml) | [SVG](casos-de-uso/casos-de-uso.svg) | [PNG](casos-de-uso/casos-de-uso.png) |
| Componentes | [README](componentes/README.md) | [PlantUML](componentes/componentes.puml) | [SVG](componentes/componentes.svg) | [PNG](componentes/componentes.png) |
| Implantação | [README](implantacao/README.md) | [PlantUML](implantacao/implantacao.puml) | [SVG](implantacao/implantacao.svg) | [PNG](implantacao/implantacao.png) |

## Reprodução local

Foi utilizado Java 8 já disponível e PlantUML **1.2026.9, variante Java 8**, obtido da distribuição oficial e mantido apenas como ferramenta local. O JAR padrão dessa versão requer Java mais recente; use a variante compatível com o ambiente. O layout Smetana é incluído no JAR e dispensa instalação global de Graphviz. Nenhum conteúdo foi enviado a servidor externo de renderização.

Para reproduzir, obtenha o JAR em [PlantUML](https://plantuml.com/download) e passe seu caminho ao script. Na raiz do repositório, em PowerShell:

```powershell
./ferramentas/renderizar-diagramas.ps1 -PlantUmlJar 'C:\caminho\plantuml.jar'
```

O script verifica a sintaxe e gera SVG/PNG. Os binários da ferramenta não são versionados. A renderização valida sintaxe; a consistência conceitual depende também de revisão dos RF/RN e das explicações dos modelos.

## Evolução P2 / M2 — 19/11/2026

A SRS 3.0 detalha os mesmos 14 casos de uso e preserva os quatro papéis concretos. Os modelos de casos de uso, componentes e implantação foram atualizados. A implantação distingue a aplicação-alvo da demonstração estática em navegador.

- [Estados da tentativa](estados-simulado/README.md): respostas, confirmação, expiração e encerramento.
- [Sequência de RF-020](sequencia-resposta/README.md): autorização, recebimento antes do prazo e gravação consistente requerida.
- [SRS](../09-srs/SRS.md) e [revisão de consistência](../10-consistencia/revisao-p2.md).

São cinco diagramas na P2. A base histórica de três diagramas da P1 pode ser consultada no commit e810ffd. O protótipo não demonstra garantias de servidor, rede ou banco de dados.

## Revisão 3.1 — 27/11/2026

Casos de uso agora mostram três papéis, incluindo **Coordenador Administrador**, e UC-015 para acompanhamento e feedback. UC-011 foi retirado. Componentes incluem acompanhamento pedagógico e retiram moderação. O registro da evolução inicial acima é histórico.
