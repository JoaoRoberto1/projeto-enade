# Casos de uso

![Casos de uso do sistema](casos-de-uso.svg)

[Fonte PlantUML](casos-de-uso.puml) · [PNG](casos-de-uso.png) · [Instruções de renderização](../README.md)

O limite do sistema contém 14 casos de uso. Estudante, Professor e Coordenador Administrador são os três papéis concretos. O ator abstrato Usuário representa apenas o comportamento comum de autenticação e edição do próprio perfil. Cadastro é associado ao estudante ainda sem conta; as demais ações exigem sessão e autorização conforme sua especificação.

| Caso | Objetivo | Ator concreto | RF associados |
|---|---|---|---|
| UC-001 | Autenticar e encerrar sessão | Todos | RF-002 |
| UC-002 | Consultar/pesquisar questões e origem | Estudante, Professor | RF-003, RF-017, RF-018 |
| UC-003 | Responder questão individual | Estudante | RF-004 |
| UC-004 | Consultar gabarito comentado e proveniência | Estudante; Professor e Coordenador Administrador no contexto autorizado | RF-005, RF-018 |
| UC-005 | Configurar, executar, responder, encerrar e corrigir simulado | Estudante | RF-006, RF-007, RF-008, RF-020 |
| UC-006 | Consultar histórico e estatísticas pessoais | Estudante | RF-009, RF-010 |
| UC-007 | Ler e publicar discussão por questão | Estudante, Professor | RF-011 |
| UC-008 | Manter rascunho e revisar gabarito | Professor e Coordenador Administrador revisam | RF-014 |
| UC-009 | Consultar indicadores agregados autorizados | Coordenador Administrador | RF-015 |
| UC-010 | Administrar questões e versões | Coordenador Administrador | RF-013 |
| UC-015 | Acompanhar alunos e registrar feedback por simulado | Professor, Coordenador Administrador; aluno destinatário | RF-021 |
| UC-012 | Administrar contas e papéis | Coordenador Administrador | RF-016 |
| UC-013 | Cadastrar conta de estudante | Estudante | RF-001 |
| UC-014 | Editar dados permitidos do próprio perfil | Todos | RF-019 |

## Decisões de modelagem

Não se usou `include` para autenticação: uma sessão válida é pré-condição, não uma autenticação repetida obrigatoriamente dentro de cada fluxo. As etapas de simulado estão detalhadas em RF-006/007/008/020, dentro de UC-005. Não foi identificado comportamento opcional que justificasse `extend` nesta abstração.

UC-015 permite que Professor e Coordenador Administrador consultem resultados encerrados dos alunos dos cursos autorizados e registrem orientações. Ambos revisam questões em UC-008. UC-009 continua sujeito ao escopo e à supressão de grupos pequenos. A preferência de curso do perfil não altera vínculo acadêmico nem papéis. UC-011 (moderação) foi retirado, sem reutilizar seu identificador.

## Cenário principal de UC-005

Estudante autenticado configura filtros, quantidade e duração; sistema valida a disponibilidade; estudante confirma início; sistema fixa versões e prazo; respostas são confirmadas até o limite; conclusão manual confirmada ou expiração encerra a tentativa; sistema corrige uma única vez e libera resultado e gabarito. Exceções: configuração inviável, alternativa inválida, acesso de outro titular, perda de rede e envio recebido no prazo ou depois são tratados conforme RF/RN. A indisponibilidade não autoriza registrar uma resposta que não chegou.

Os fluxos de todos os casos podem ser lidos na [SRS](../../09-srs/SRS.md); as ligações atuais estão na [matriz de consistência](../../10-consistencia/revisao-p2.md).

## Revisão P2 / M2

Versão revisada em 27/11/2026. Consulte a [SRS 3.1](../../09-srs/SRS.md) para os fluxos detalhados e o [relatório de consistência](../../10-consistencia/revisao-p2.md) para a ligação com as telas. O desenho da aplicação-alvo não representa backend ou banco implementado pelo protótipo.
