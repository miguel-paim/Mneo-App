# Registro de pendências

**Backlog e fonte única de verdade do trabalho pendente.** Se este arquivo divergir de qualquer outro documento de planejamento sobre o estado do trabalho, prevalece ele.

- **Última atualização:** 2026-12-13
- **Iteração ativa:** 01-04, em andamento (branch `iteracao/01-04-deploy-alwaysdata`); aguarda as tarefas do desenvolvedor no Alwaysdata e no GitHub
- **Próximo marco:** Épica 01 · Fundação concluída, com o app respondendo em produção no Alwaysdata
- **Entrega comprometida:** nenhuma data definida
- **Fluxo de branches vigente:** uma branch por iteração (`iteracao/XX-YY-descricao-curta`), com merge em `main` feito pelo desenvolvedor

> Cada campo do cabeçalho ocupa uma única linha. O detalhe vai nos diários e no histórico, não aqui.

---

## 1. Estado das épicas e iterações

Só as épicas abertas. Ao fechar uma épica, as linhas dela vão para `registro-arquivo.md` e a épica fica resumida na seção 2.

| Iteração | Nome | Épica | Estado | Depende de | Diários |
| :------- | :--- | :---- | :----- | :--------- | :------ |
| 01-01 | Projeto Django com uv e settings por ambiente | 01 | Concluída | — | [diario-01-01](../10_epicas/epica-01-fundacao/diarios/diario-01-01.md) |
| 01-02 | MariaDB local e modelo de usuário próprio | 01 | Concluída | 01-01 | [diario-01-02](../10_epicas/epica-01-fundacao/diarios/diario-01-02.md) |
| 01-03 | Template base, Tailwind v4 e tradução | 01 | Concluída | 01-01 | [diario-01-03](../10_epicas/epica-01-fundacao/diarios/diario-01-03.md) |
| 01-04 | Primeiro deploy no Alwaysdata | 01 | Em andamento | 01-02, 01-03 | [diario-01-04](../10_epicas/epica-01-fundacao/diarios/diario-01-04.md) |

As iterações das épicas 02 a 06 estão nomeadas na definição de cada épica e serão geradas ao fechar a épica anterior.

## 2. Épicas fechadas

Uma linha por épica fechada, com link para o diário de fechamento.

| Épica | Nome | Fechada | Diário de fechamento |
| :---- | :--- | :------ | :------------------- |
| — | — | — | — |

## 3. Backlog

O que está comprometido e falta construir, por ordem de prioridade. Um item atribuído a uma iteração mostra o número dela; ao fechar a iteração, a linha dela e as deste backlog são atualizadas. Os concluídos ficam no fim até a épica ser fechada e então vão para `registro-arquivo.md`.

| Prioridade | Item | Tipo | Especificação | Iteração | Depende de | Estado |
| :--------- | :--- | :--- | :------------ | :------- | :--------- | :----- |
| Alta | Projeto Django com uv, settings por ambiente e rota de verificação de saúde | Técnico | — | 01-01 | — | Concluída |
| Alta | Conexão com MariaDB 11.8 local e modelo de usuário próprio com e-mail | Técnico | — | 01-02 | Projeto Django | Concluída |
| Alta | Template base, compilação do Tailwind v4 e tradução preparada | Técnico | — | 01-03 | Projeto Django | Concluída |
| Alta | Primeiro deploy no Alwaysdata pelo GitHub Actions, com a rota de saúde respondendo | Técnico | — | 01-04 | MariaDB, template base | Em andamento |
| Alta | Tokens do sistema de design, layout base responsivo, logo e favicon | Técnico | — | Épica 02 | — | Pendente |
| Alta | Cadastro, confirmação de e-mail, login, logout e recuperação de senha | Funcionalidade | [spec-contas-de-usuario](../20_especificacoes/spec-contas-de-usuario.md) | Épica 02 | Modelo de usuário, provedor de e-mail | Pendente |
| Alta | Perfil com nome e fuso horário | Funcionalidade | [spec-contas-de-usuario](../20_especificacoes/spec-contas-de-usuario.md) | Épica 02 | Login | Pendente |
| Alta | Tarefas: criar, editar, concluir e excluir | Funcionalidade | — | Épica 03 | Contas | Pendente |
| Alta | Listas de tarefas | Funcionalidade | — | Épica 03 | Tarefas | Pendente |
| Alta | Subtarefas | Funcionalidade | — | Épica 03 | Tarefas | Pendente |
| Alta | Prioridades e visões Hoje, Próximas e Atrasadas | Funcionalidade | — | Épica 03 | Tarefas | Pendente |
| Alta | Data e hora de vencimento no fuso do usuário | Funcionalidade | — | Épica 04 | Tarefas, perfil | Pendente |
| Alta | Recorrência flexível (diária, semanal, mensal, "toda 2ª terça", "todo dia 10") | Funcionalidade | — | Épica 04 | Data e hora | Pendente |
| Alta | Soneca e adiamento | Funcionalidade | — | Épica 04 | Data e hora | Pendente |
| Alta | Visão em calendário (mês e semana) | Funcionalidade | — | Épica 04 | Recorrência | Pendente |
| Alta | Comando `enviar_avisos` idempotente e tarefa agendada | Técnico | — | Épica 05 | Data e hora | Pendente |
| Alta | Aviso por e-mail | Funcionalidade | — | Épica 05 | Comando de avisos | Pendente |
| Alta | PWA instalável (manifesto, *service worker* e ícones do app em 192, 512 e *maskable*) | Funcionalidade | — | Épica 05 | Layout base | Pendente |
| Alta | Aviso por Web Push | Funcionalidade | — | Épica 05 | PWA, comando de avisos | Pendente |
| Alta | Antecedência automática por categoria | Funcionalidade | — | Épica 05 | Comando de avisos, listas | Pendente |
| Alta | Segurança de produção (cabeçalhos, cookies, limites de tentativa de login) | Técnico | — | Épica 06 | Contas | Pendente |
| Alta | LGPD: política de privacidade, termos, exportação e exclusão da conta | Funcionalidade | — | Épica 06 | Contas, textos legais | Pendente |
| Alta | Auditoria final e lançamento do MVP | Técnico | — | Épica 06 | Épicas 01 a 05 | Pendente |
| Média | Checklists e modelos reutilizáveis (resetar e duplicar) | Funcionalidade | — | — | MVP | Pendente |
| Média | Modo insistente (repetir o aviso até concluir) | Funcionalidade | — | — | Avisos | Pendente |
| Média | Resumo da manhã (uma notificação diária consolidada) | Funcionalidade | — | — | Avisos | Pendente |
| Média | Bloco de notas (tags, busca, fixar, checklist na nota, converter em lembrete) | Funcionalidade | — | — | MVP | Pendente |
| Média | Criação por linguagem natural ("pagar luz todo dia 10 às 9h") | Funcionalidade | — | — | Recorrência | Pendente |
| Média | Planejamento semanal em tabela com modelos | Funcionalidade | — | — | Tarefas, data e hora | Pendente |
| Média | Avisos pelo WhatsApp | Funcionalidade | — | — | Avisos, decisão de provedor | Pendente |
| Baixa | Domínio próprio no lugar do subdomínio do Alwaysdata, com SPF e DKIM para os e-mails | Técnico | — | — | Deploy no Alwaysdata | Pendente |
| Média | Tradução para espanhol e inglês | Funcionalidade | — | — | Tradução preparada | Pendente |
| Baixa | Anexos de foto e áudio em notas e tarefas | Funcionalidade | — | — | Bloco de notas, decisão de armazenamento | Pendente |
| Baixa | Modo "Não Posso Esquecer" com confirmação por foto | Funcionalidade | — | — | Anexos de foto, modo insistente | Pendente |
| Baixa | Captura rápida por voz (botão flutuante, atalho `/gravar-agora/`, só no app) | Funcionalidade | — | — | Anexos de áudio | Pendente |
| Baixa | Hábitos recorrentes | Funcionalidade | — | — | Recorrência | Pendente |
| Baixa | Temporizador Pomodoro | Funcionalidade | — | — | Tarefas | Pendente |
| Baixa | Listas compartilhadas (casal, família, equipe) | Funcionalidade | — | — | Listas, avisos | Pendente |
| Baixa | "Cobrar Alguém": tarefas atribuídas a outra pessoa | Funcionalidade | — | — | Listas compartilhadas | Pendente |
| Baixa | Investigar: lembretes por localização (a web não tem geolocalização em segundo plano) | Técnico | — | — | — | Pendente |
| Baixa | Investigar: widgets e atalhos do sistema para o PWA | Técnico | — | — | PWA | Pendente |

## 4. Dados pendentes do negócio

Enquanto faltarem, usa-se `PENDENTE_NEGOCIO` onde for preciso.

| Dado | Achado | Necessário para | Estado |
| :--- | :----- | :-------------- | :----- |

## 5. Decisões a tomar

Decisões do desenvolvedor que bloqueiam ou condicionam trabalho. Enquanto faltarem, usa-se `PENDENTE_DESENVOLVEDOR`.

| Tema | RDA ou achado | Necessário para | Responsável |
| :--- | :------------ | :-------------- | :---------- |

## 6. Propostas fora do escopo

Ideias encontradas durante o trabalho que não fazem parte do que foi comprometido, incluindo documentos novos que um agente ache necessários (nunca são criados sem aprovação). Se uma for aprovada, ela vai para o backlog com uma linha de histórico.

| Proposta | Origem | Data |
| :------- | :----- | :--- |
| Login com Google | Entrevista inicial (descartado no MVP, RDA-006) | 2026-12-09 |
| Sincronização com Google Agenda e Outlook | `produto.md`, «O que não é» | 2026-12-09 |

## 7. Histórico

Uma linha por mudança, com o link do diário que traz o detalhe. Nada é apagado: se uma mudança perder efeito, adiciona-se uma linha que diz isso. Quando o histórico passar de 50 linhas, as mais antigas vão para `registro-arquivo.md`.

| Data | Mudança |
| :--- | :------ |
| 2026-12-10 | Criação da documentação do projeto: nível complexo, 6 épicas no MVP e 4 iterações detalhadas na Épica 01. |
| 2026-12-10 | Domínio decidido: `mneo-app.alwaysdata.net`; domínio próprio entra no backlog. Atualização no RDA-004. |
| 2026-12-10 | Banco decidido: MariaDB 11.8 em todos os ambientes (o Alwaysdata público oferece MariaDB, não MySQL). Novo RDA-010; iteração 01-02 renomeada para `iteracao-01-02-mariadb-usuario.md`. |
| 2026-12-10 | Deploy decidido: GitHub Actions por SSH e `app.css` minificado versionado. Novo RDA-011; iterações 01-03 e 01-04 ajustadas. |
| 2026-12-10 | Provedor de e-mail decidido: SMTP do Alwaysdata. Novo RDA-012; especificação de contas e Épica 02 atualizadas. |
| 2026-12-10 | Confirmação de e-mail obrigatória antes do primeiro uso. Especificação de contas atualizada (regras 7 e 8, CA-10) e atualização no RDA-006. |
| 2026-12-10 | `DESIGN.md`: cores de superfície, divisória, borda e *hover* aprovadas após prévia visual, com contrastes medidos. |
| 2026-12-10 | `DESIGN.md`: pesos das fontes, escala tipográfica, espaçamento, contêiner, raios e sombras aprovados. |
| 2026-12-10 | `DESIGN.md`: ícones (Lucide, SVGs copiados) e movimento mínimo aprovados. |
| 2026-12-10 | `DESIGN.md`: navegação (barra inferior no celular, lateral no desktop), botão de criar e toasts aprovados. |
| 2026-12-10 | Nome do produto definido: Mneo (o repositório continua `soon-app`). Documentos renomeados e conceito do `DESIGN.md` reescrito. |
| 2026-12-10 | Responsividade em três faixas (celular, tablet com barra inferior, PC com barra lateral) no `DESIGN.md`; verificação nas três larguras na definição de concluído. |
| 2026-12-10 | Logo aprovado (proposta C, marcador de página) após prévia; geometria e ícones do app registrados no `DESIGN.md`. |
| 2026-12-10 | Remetente dos e-mails decidido: `Mneo <nao-responda@mneo-app.alwaysdata.net>`. Atualização no RDA-012; o e-mail de contato segue pendente. |
| 2026-12-10 | Licença proprietária decidida (RDA-013). Repositório renomeado para `miguel-paim/Mneo-App` (atualização no RDA-004). |
| 2026-12-10 | Recorrência com `python-dateutil` decidida (RDA-014). |
| 2026-12-10 | Web Push com `pywebpush` decidido (atualização no RDA-007). |
| 2026-12-10 | E-mail de contato definido: `suporte@mneo-app.alwaysdata.net` (atualização no RDA-012). |
| 2026-12-11 | Indicador de adoção definido: usuários ativos por semana, medidos no banco, sem meta por enquanto. |
| 2026-12-11 | MVP sem data fixa: sai quando as épicas 01 a 06 forem concluídas. |
| 2026-12-11 | Textos legais: rascunho redigido pelo agente na Iteração 06-02 e aprovado pelo desenvolvedor antes de publicar. |
| 2026-12-11 | Iteração 01-01 executada e em revisão: projeto Django 5.2 com uv, settings por ambiente, `/saude/`, `LICENSE` e ruff. Proposta P-001 para o `AGENTS.md`. [diario-01-01](../10_epicas/epica-01-fundacao/diarios/diario-01-01.md) |
| 2026-12-11 | Iteração 01-01 aprovada pelo desenvolvedor (5 testes OK no PC dele) e integrada na `main` pelo pull request #1: Concluída. |
| 2026-12-11 | Iteração 01-02 executada e em revisão: conexão com MariaDB, app `contas` com `Usuario` (login por e-mail) e primeira migração. [diario-01-02](../10_epicas/epica-01-fundacao/diarios/diario-01-02.md) |
| 2026-12-11 | Iteração 01-02 aprovada pelo desenvolvedor (17 testes OK no MariaDB 11.8.10 dele) e integrada na `main` pelo pull request #2: Concluída. |
| 2026-12-12 | Iteração 01-03 executada e em revisão: template base, CSS do Tailwind v4 com os tokens do `DESIGN.md`, fontes auto-hospedadas, página inicial e catálogo de traduções. [diario-01-03](../10_epicas/epica-01-fundacao/diarios/diario-01-03.md) |
| 2026-12-13 | Iteração 01-03 aprovada pelo desenvolvedor (22 testes OK, `app.css` idêntico ao do standalone dele) e integrada na `main` pelo pull request #3: Concluída. |
| 2026-12-13 | Iteração 01-04 em andamento: código, workflow e roteiro prontos; faltam as tarefas do desenvolvedor no Alwaysdata e no GitHub e o primeiro deploy. Estáticos servidos por mapeamento no painel (decisão do desenvolvedor). [diario-01-04](../10_epicas/epica-01-fundacao/diarios/diario-01-04.md) |
