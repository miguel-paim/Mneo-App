# Mneo

**Tarefas, agenda e avisos em um só lugar, com cada lembrete chegando na hora certa.**

O Mneo é um sistema web de lembretes e produtividade. Ele junta o que hoje fica espalhado entre a agenda, o bloco de notas, o despertador e os grupos de mensagem: tarefas com data e hora, compromissos que se repetem, avisos que insistem até a tarefa ser feita e, com o tempo, hábitos, notas, listas compartilhadas e avisos pelo WhatsApp.

## O problema

Quem tenta se organizar costuma usar vários apps ao mesmo tempo e, mesmo assim, esquece o que importa. Os avisos chegam soltos, em excesso ou na hora errada, e acabam sendo ignorados. O Mneo parte de uma ideia simples: **menos notificações, mais pontuais**. O usuário vê primeiro o que está para vencer e recebe avisos que respeitam a rotina dele.

## Funcionalidades

**Núcleo (primeira versão):**

- **Contas de usuário** com e-mail e senha, e fuso horário próprio.
- **Tarefas** com subtarefas, prioridades e listas.
- **Agenda e recorrência:** data e hora, repetições flexíveis (diária, semanal, mensal, "toda 2ª terça"), soneca e visão em calendário.
- **Avisos** por notificação no navegador e no celular (app instalável) e por e-mail, com antecedência configurável por categoria.

**Planejadas para depois do núcleo:** bloco de notas, checklists reutilizáveis, planejamento semanal em tabela, criação de tarefas em linguagem natural ("pagar luz todo dia 10 às 9h"), modo insistente, resumo da manhã, avisos pelo WhatsApp, modo "Não Posso Esquecer" com confirmação por foto, captura rápida por voz, hábitos e Pomodoro, listas compartilhadas e "Cobrar Alguém" para equipes. A ordem e o estado de cada uma estão no backlog do planejamento.

## Stack

| Peça | Para que serve |
| :--- | :------------- |
| **Python 3.12 e Django 5.2 LTS** | O núcleo do sistema: modelos de dados, regras de negócio, autenticação, painel administrativo e as páginas renderizadas no servidor |
| **uv** | Gerencia as dependências Python com um arquivo de bloqueio, para que todos os ambientes instalem exatamente as mesmas versões |
| **MariaDB 11.8** | Banco de dados relacional compatível com MySQL, com tarefas, ocorrências, avisos e usuários |
| **Tailwind CSS v4** | Estilos a partir dos tokens do sistema de design, compilados com o CLI standalone, sem Node.js |
| **JavaScript ES6+** | Melhora as páginas onde precisa: calendário, ações rápidas, inscrição nas notificações e o *service worker* do app instalável |
| **Web Push e e-mail** | Os canais de aviso da primeira versão |
| **Alwaysdata** | Hospedagem da aplicação e do banco, com uma tarefa agendada que dispara os avisos |
| **GitHub Actions** | Publica automaticamente cada nova versão da `main` no Alwaysdata |

## Arquitetura

É um **monólito Django no padrão MVT** (Model, View, Template): o servidor renderiza as páginas, e o JavaScript só complementa. Cada área do negócio é uma app Django independente (contas, tarefas, agenda, avisos), e as regras de negócio ficam em serviços, fora das views, o que facilita testar a parte mais delicada: recorrências, soneca e fusos horários.

Os avisos não dependem de o app estar aberto. Uma tarefa agendada no servidor roda a cada minuto, procura os avisos vencidos e os envia pelo canal escolhido. O envio é idempotente, para que uma execução repetida nunca mande o mesmo aviso duas vezes. Todas as datas são salvas em UTC e exibidas no fuso horário de cada usuário.

O app é um **PWA**: pode ser instalado na tela inicial do celular e receber notificações como um app nativo. O sistema de tradução do Django é usado desde o início, porque o produto será traduzido para espanhol e inglês.

## Estrutura do repositório

```text
Mneo-App/            (repositório)
├── AGENTS.md            Regras para os agentes de IA que trabalham no projeto
├── DESIGN.md            Sistema de design: cores, tipografia, componentes e voz
├── LICENSE              Licença proprietária
├── config/              Configuração do Django (settings por ambiente, URLs)
├── apps/                Uma app Django por área do negócio
├── templates/           Templates compartilhados
├── static/              CSS (fonte e compilado), JavaScript, fontes e ícones
├── locale/              Traduções
├── _planejamento/       Produto, backlog, decisões, épicas, iterações e especificações
└── .claude/             Permissões e regras do Claude Code
```

## Como rodar

São necessários Python 3.12, uv, um servidor MariaDB 11.8 e o CLI standalone do Tailwind CSS v4. Os comandos de instalação, execução e testes estão em `AGENTS.md`.

## Deploy

A branch `main` é a versão publicada. A cada atualização dela, um workflow do GitHub Actions entra no servidor do Alwaysdata por SSH, baixa o código, instala as dependências, aplica as migrações, reúne os arquivos estáticos e reinicia o site. O CSS já chega compilado pelo repositório, então o servidor não precisa do Tailwind. Uma tarefa agendada do Alwaysdata dispara os avisos a cada minuto. Segredos e chaves ficam em variáveis de ambiente do servidor e nos Secrets do GitHub, nunca no repositório.

## Metodologia

O projeto segue **Spec-Driven Development**, com práticas do Scrum sem cerimônias:

- Um **backlog priorizado** reúne tudo o que está comprometido.
- O trabalho é dividido em **épicas** e **iterações** curtas, cada uma com um único objetivo e critérios de aceitação verificáveis.
- Cada funcionalidade com regras de negócio tem uma **especificação** aprovada antes de ser implementada.
- As decisões técnicas relevantes ficam registradas como **RDA** (Registro de Decisão Arquitetural).
- Cada iteração termina com um **diário** com as medições reais e uma revisão, e cada épica é **auditada** antes de ser fechada.
- Agentes de IA implementam as iterações dentro dos limites de `AGENTS.md`. **Os commits, merges e deploys são feitos só pelo desenvolvedor**, com uma branch por iteração.

Tudo isso vive em `_planejamento/`.

## Autoria e licença

Projeto próprio de **Miguel Paim** · [github.com/miguel-paim](https://github.com/miguel-paim).

Licença proprietária: todos os direitos reservados a Miguel Paim. O código pode ser lido no repositório, mas não pode ser copiado, modificado, distribuído nem usado sem autorização por escrito. O texto completo está em `LICENSE`.
